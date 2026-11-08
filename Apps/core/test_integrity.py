from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib import admin
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import RequestFactory, TestCase
from django.utils import timezone

from Apps.auctions.admin import BidAdmin
from Apps.auctions.models import Auction, Bid
from Apps.catalog.models import Product
from Apps.orders.admin import OrderAdmin
from Apps.orders.models import Order


class IntegrityTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user = get_user_model()
        cls.seller = user.objects.create_user(username="seller", email="seller@example.com")
        cls.buyer = user.objects.create_user(username="buyer", email="buyer@example.com")
        cls.other = user.objects.create_user(username="other", email="other@example.com")
        cls.direct = Product.objects.create(seller=cls.seller, title="Direct", description="x", price=10)
        cls.product = Product.objects.create(seller=cls.seller, title="Auction", description="x", price=10, sale_type="AUCTION")
        now = timezone.now()
        cls.auction = Auction.objects.create(product=cls.product, start_at=now, end_at=now + timedelta(days=1))
        cls.bid = Bid.objects.create(auction=cls.auction, bidder=cls.buyer, amount=Decimal("12.00"))

    def test_auction_requires_auction_product_in_model_validation(self):
        auction = Auction(product=self.direct, start_at=timezone.now(), end_at=timezone.now() + timedelta(days=1))
        with self.assertRaises(ValidationError):
            auction.full_clean()

    def test_order_type_bid_constraint_enforced_by_database(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=self.product, buyer=self.buyer, order_type="AUCTION", amount=12)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=self.direct, buyer=self.buyer, order_type="DIRECT", amount=10, winning_bid=self.bid)

    def test_order_validation_checks_bid_product_buyer_and_amount(self):
        order = Order(product=self.direct, buyer=self.other, order_type="AUCTION", amount=11, winning_bid=self.bid)
        with self.assertRaises(ValidationError) as error:
            order.full_clean()
        self.assertTrue({"order_type", "winning_bid", "buyer", "amount"}.issubset(error.exception.message_dict))

    def test_product_and_auction_changes_after_bid_are_rejected(self):
        self.product.price = 20
        self.product.sale_type = "DIRECT"
        with self.assertRaises(ValidationError) as error:
            self.product.full_clean()
        self.assertTrue({"price", "sale_type"}.issubset(error.exception.message_dict))
        self.auction.end_at += timedelta(days=1)
        with self.assertRaises(ValidationError):
            self.auction.full_clean()

    def test_historical_records_are_protected_from_deletion(self):
        order = Order.objects.create(product=self.product, buyer=self.buyer, order_type="AUCTION", amount=12, winning_bid=self.bid)
        for obj in (self.seller, self.buyer, self.product, self.auction, self.bid):
            with self.subTest(model=type(obj).__name__), self.assertRaises(ProtectedError), transaction.atomic():
                obj.delete()
        self.assertTrue(Order.objects.filter(pk=order.pk).exists())

    def test_admin_disallows_mutating_bid_and_order(self):
        request = RequestFactory().get("/")
        request.user = self.seller
        for model, admin_class in ((Bid, BidAdmin), (Order, OrderAdmin)):
            model_admin = admin_class(model, admin.site)
            self.assertFalse(model_admin.has_add_permission(request))
            self.assertFalse(model_admin.has_change_permission(request))
            self.assertFalse(model_admin.has_delete_permission(request))
