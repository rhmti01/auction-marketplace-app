from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone

from Apps.auctions.models import Auction, Bid
from Apps.catalog.models import Category, Product
from Apps.orders.models import Order


class DomainModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.seller = User.objects.create_user(username="seller", email="seller@example.com")
        cls.buyer = User.objects.create_user(username="buyer", email="buyer@example.com")
        cls.category = Category.objects.create(name="Books", slug="books")

    def product(self, title, sale_type=Product.SaleType.DIRECT, price=Decimal("0.01")):
        return Product.objects.create(
            seller=self.seller, category=self.category, title=title,
            description="Description", price=price, sale_type=sale_type,
        )

    def auction(self, product):
        start = timezone.now()
        return Auction.objects.create(product=product, start_at=start, end_at=start + timedelta(days=1))

    def test_app_labels_and_user_email_uniqueness(self):
        self.assertEqual(Product._meta.label, "catalog.Product")
        self.assertEqual(Auction._meta.label, "auctions.Auction")
        self.assertEqual(Bid._meta.label, "auctions.Bid")
        with self.assertRaises(IntegrityError), transaction.atomic():
            get_user_model().objects.create_user(username="other", email="buyer@example.com")

    def test_category_slug_and_product_price_are_enforced(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Category.objects.create(name="Another", slug="books")
        product = self.product("Minimum price")
        product.full_clean()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.product("Zero price", price=Decimal("0"))
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.product("Invalid sale type", sale_type="INVALID")

    def test_auction_dates_and_bid_amount_are_enforced(self):
        product = self.product("Auction", Product.SaleType.AUCTION)
        now = timezone.now()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Auction.objects.create(product=product, start_at=now, end_at=now)
        auction = self.auction(product)
        bid = Bid(auction=auction, bidder=self.buyer, amount=Decimal("0.01"))
        bid.full_clean()
        bid.save()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Bid.objects.create(auction=auction, bidder=self.buyer, amount=Decimal("0"))
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.auction(product)

    def test_direct_and_auction_orders_and_uniqueness(self):
        direct = self.product("Direct")
        order = Order.objects.create(
            product=direct, buyer=self.buyer, order_type=Order.OrderType.DIRECT,
            amount=Decimal("0.01"),
        )
        order.full_clean()
        self.assertEqual(order.status, Order.Status.REGISTERED)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=direct, buyer=self.buyer, order_type=Order.OrderType.DIRECT, amount=1)

        auction_product = self.product("Auction", Product.SaleType.AUCTION)
        auction = self.auction(auction_product)
        bid = Bid.objects.create(auction=auction, bidder=self.buyer, amount=Decimal("1.00"))
        auction_order = Order.objects.create(
            product=auction_product, buyer=self.buyer, order_type=Order.OrderType.AUCTION,
            amount=bid.amount, winning_bid=bid,
        )
        self.assertEqual(auction_order.winning_bid, bid)
        other = self.product("Other auction", Product.SaleType.AUCTION)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=other, buyer=self.buyer, order_type=Order.OrderType.AUCTION, amount=1, winning_bid=bid)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=other, buyer=self.buyer, order_type=Order.OrderType.DIRECT, amount=0)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=other, buyer=self.buyer, order_type="INVALID", amount=1)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=other, buyer=self.buyer, order_type=Order.OrderType.DIRECT, status="CANCELLED", amount=1)
        unassigned_bid = Bid.objects.create(auction=auction, bidder=self.buyer, amount=2)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(product=other, buyer=self.buyer, order_type=Order.OrderType.DIRECT, amount=1, winning_bid=unassigned_bid)
