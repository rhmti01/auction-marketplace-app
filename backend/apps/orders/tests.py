from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError, connection, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.auctions.models import Auction, Bid
from apps.catalog.models import Product
from apps.orders.models import Order
from apps.orders.services import OrderDomainError, create_direct_purchase_order

User = get_user_model()


class OrderModelConstraintTests(TestCase):
    """Database constraint and validation tests for ``orders.Order``."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            username="order_seller",
            email="order_seller@example.com",
            password="StrongPassword123!",
        )
        cls.buyer = User.objects.create_user(
            username="order_buyer",
            email="order_buyer@example.com",
            password="StrongPassword123!",
        )
        cls.other_buyer = User.objects.create_user(
            username="order_other_buyer",
            email="order_other_buyer@example.com",
            password="StrongPassword123!",
        )

    def _create_direct_product(self, title="Direct Product", price=Decimal("100.00")):
        return Product.objects.create(
            seller=self.seller,
            title=title,
            description="Direct sale item.",
            price=price,
            sale_type=Product.SaleType.DIRECT,
        )

    def test_repeat_purchase_reports_sold_to_both_buyers(self):
        product = self._create_direct_product()
        create_direct_purchase_order(product_id=product.pk, buyer=self.buyer)
        for buyer in (self.buyer, self.other_buyer):
            with self.subTest(buyer=buyer.username):
                with self.assertRaisesMessage(OrderDomainError, "این کالا فروخته شده است"):
                    create_direct_purchase_order(product_id=product.pk, buyer=buyer)
                self.client.force_login(buyer)
                response = self.client.get(reverse("orders:direct_purchase", args=[product.pk]))
                self.assertIn("این کالا فروخته شده است.", [str(message) for message in get_messages(response.wsgi_request)])
        self.assertEqual(Order.objects.filter(product=product).count(), 1)

    def _create_auction_with_bid(
        self,
        title="Auction Product",
        base_price=Decimal("100.00"),
        bid_amount=Decimal("150.00"),
        bidder=None,
    ):
        product = Product.objects.create(
            seller=self.seller,
            title=title,
            description="Auction sale item.",
            price=base_price,
            sale_type=Product.SaleType.AUCTION,
        )
        start_at = timezone.now() - timedelta(hours=2)
        end_at = start_at + timedelta(hours=24)
        auction = Auction.objects.create(
            product=product,
            start_at=start_at,
            end_at=end_at,
        )
        bid = Bid.objects.create(
            auction=auction,
            bidder=bidder or self.buyer,
            amount=bid_amount,
        )
        return product, auction, bid

    def test_valid_direct_order_creation_and_multiple_null_winning_bids(self):
        first_product = self._create_direct_product(
            title="Desk Lamp",
            price=Decimal("45.50"),
        )
        first_order = Order(
            buyer=self.buyer,
            product=first_product,
            order_type=Order.OrderType.DIRECT,
            amount=first_product.price,
        )
        first_order.full_clean()
        first_order.save()

        second_product = self._create_direct_product(
            title="Mechanical Keyboard",
            price=Decimal("0.01"),
        )
        second_order = Order.objects.create(
            buyer=self.other_buyer,
            product=second_product,
            order_type=Order.OrderType.DIRECT,
            amount=second_product.price,
        )
        second_order.full_clean()

        self.assertEqual(first_order.status, Order.Status.REGISTERED)
        self.assertIsNone(first_order.winning_bid)
        self.assertIsNone(second_order.winning_bid)
        self.assertIsNotNone(first_order.created_at)
        self.assertEqual(first_product.order, first_order)
        self.assertIn(first_order, self.buyer.orders.all())
        self.assertEqual(
            str(first_order),
            f"سفارش #{first_order.id} - {first_product.title} ({self.buyer.username})",
        )

    def test_valid_auction_order_with_winning_bid(self):
        auction_product, _, winning_bid = self._create_auction_with_bid(
            title="Signed Book",
            bid_amount=Decimal("320.00"),
            bidder=self.buyer,
        )
        auction_order = Order(
            buyer=self.buyer,
            product=auction_product,
            order_type=Order.OrderType.AUCTION,
            amount=winning_bid.amount,
            winning_bid=winning_bid,
        )
        auction_order.full_clean()
        auction_order.save()

        self.assertEqual(auction_order.status, Order.Status.REGISTERED)
        self.assertEqual(auction_order.winning_bid, winning_bid)
        self.assertEqual(winning_bid.resulting_order, auction_order)
        self.assertEqual(auction_product.order, auction_order)

    def test_positive_order_amount_enforced(self):
        for invalid_amount in (Decimal("0.00"), Decimal("-0.01"), Decimal("-50.00")):
            with self.subTest(invalid_amount=invalid_amount):
                product = self._create_direct_product(
                    title=f"Bad Amount {invalid_amount}",
                    price=Decimal("10.00"),
                )
                candidate = Order(
                    buyer=self.buyer,
                    product=product,
                    order_type=Order.OrderType.DIRECT,
                    amount=invalid_amount,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("amount", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    Order.objects.create(
                        buyer=self.buyer,
                        product=product,
                        order_type=Order.OrderType.DIRECT,
                        amount=invalid_amount,
                    )

        valid_product = self._create_direct_product(title="Update Amount Product")
        order = Order.objects.create(
            buyer=self.buyer,
            product=valid_product,
            order_type=Order.OrderType.DIRECT,
            amount=valid_product.price,
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.filter(pk=order.pk).update(amount=Decimal("0.00"))

    def test_valid_order_type_and_status_enforced(self):
        for invalid_type in ("INVALID", "CASH", ""):
            with self.subTest(invalid_order_type=invalid_type):
                product = self._create_direct_product(title=f"Type {invalid_type}")
                candidate = Order(
                    buyer=self.buyer,
                    product=product,
                    order_type=invalid_type,
                    amount=product.price,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("order_type", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    Order.objects.create(
                        buyer=self.buyer,
                        product=product,
                        order_type=invalid_type,
                        amount=product.price,
                    )

        for invalid_status in ("PENDING", "COMPLETED", "CANCELLED", ""):
            with self.subTest(invalid_status=invalid_status):
                product = self._create_direct_product(title=f"Status {invalid_status}")
                candidate = Order(
                    buyer=self.buyer,
                    product=product,
                    order_type=Order.OrderType.DIRECT,
                    status=invalid_status,
                    amount=product.price,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("status", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    Order.objects.create(
                        buyer=self.buyer,
                        product=product,
                        order_type=Order.OrderType.DIRECT,
                        status=invalid_status,
                        amount=product.price,
                    )

    def test_direct_order_requires_null_winning_bid(self):
        direct_product = self._create_direct_product(title="Direct With Bid Rejected")
        _, _, bid = self._create_auction_with_bid(title="Source Bid Auction")

        candidate = Order(
            buyer=self.buyer,
            product=direct_product,
            order_type=Order.OrderType.DIRECT,
            amount=direct_product.price,
            winning_bid=bid,
        )
        with self.assertRaises(ValidationError) as ctx:
            candidate.full_clean()
        self.assertIn("winning_bid", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.buyer,
                product=direct_product,
                order_type=Order.OrderType.DIRECT,
                amount=direct_product.price,
                winning_bid=bid,
            )

        valid_direct = Order.objects.create(
            buyer=self.buyer,
            product=direct_product,
            order_type=Order.OrderType.DIRECT,
            amount=direct_product.price,
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.filter(pk=valid_direct.pk).update(winning_bid=bid)

    def test_auction_order_requires_non_null_winning_bid(self):
        auction_product, _, bid = self._create_auction_with_bid(
            title="Auction Without Bid Rejected",
        )

        candidate = Order(
            buyer=self.buyer,
            product=auction_product,
            order_type=Order.OrderType.AUCTION,
            amount=bid.amount,
            winning_bid=None,
        )
        with self.assertRaises(ValidationError) as ctx:
            candidate.full_clean()
        self.assertIn("winning_bid", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.buyer,
                product=auction_product,
                order_type=Order.OrderType.AUCTION,
                amount=bid.amount,
                winning_bid=None,
            )

        valid_auction_order = Order.objects.create(
            buyer=self.buyer,
            product=auction_product,
            order_type=Order.OrderType.AUCTION,
            amount=bid.amount,
            winning_bid=bid,
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.filter(pk=valid_auction_order.pk).update(winning_bid=None)

    def test_unique_product_per_order_enforced(self):
        direct_product = self._create_direct_product(title="Unique Direct Product")
        Order.objects.create(
            buyer=self.buyer,
            product=direct_product,
            order_type=Order.OrderType.DIRECT,
            amount=direct_product.price,
        )

        duplicate_direct = Order(
            buyer=self.other_buyer,
            product=direct_product,
            order_type=Order.OrderType.DIRECT,
            amount=direct_product.price,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_direct.full_clean()
        self.assertIn("product", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.other_buyer,
                product=direct_product,
                order_type=Order.OrderType.DIRECT,
                amount=direct_product.price,
            )

        auction_product, auction, first_bid = self._create_auction_with_bid(
            title="Unique Auction Product",
            bid_amount=Decimal("200.00"),
            bidder=self.buyer,
        )
        second_bid = Bid.objects.create(
            auction=auction,
            bidder=self.other_buyer,
            amount=Decimal("250.00"),
        )
        Order.objects.create(
            buyer=self.buyer,
            product=auction_product,
            order_type=Order.OrderType.AUCTION,
            amount=first_bid.amount,
            winning_bid=first_bid,
        )

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.other_buyer,
                product=auction_product,
                order_type=Order.OrderType.AUCTION,
                amount=second_bid.amount,
                winning_bid=second_bid,
            )

    def test_unique_winning_bid_across_orders_enforced(self):
        first_product, _, winning_bid = self._create_auction_with_bid(
            title="First Auction Item",
            bid_amount=Decimal("180.00"),
            bidder=self.buyer,
        )
        second_product, _, _ = self._create_auction_with_bid(
            title="Second Auction Item",
            bid_amount=Decimal("220.00"),
            bidder=self.other_buyer,
        )

        Order.objects.create(
            buyer=self.buyer,
            product=first_product,
            order_type=Order.OrderType.AUCTION,
            amount=winning_bid.amount,
            winning_bid=winning_bid,
        )

        duplicate_bid_order = Order(
            buyer=self.buyer,
            product=second_product,
            order_type=Order.OrderType.AUCTION,
            amount=winning_bid.amount,
            winning_bid=winning_bid,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_bid_order.full_clean()
        self.assertIn("winning_bid", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.buyer,
                product=second_product,
                order_type=Order.OrderType.AUCTION,
                amount=winning_bid.amount,
                winning_bid=winning_bid,
            )

    def test_required_fields_protection_and_semantic_validation(self):
        for field_name in ("buyer", "product", "order_type", "status", "amount"):
            with self.subTest(null_field=field_name):
                product = self._create_direct_product(title=f"Null {field_name}")
                data = {
                    "buyer": self.buyer,
                    "product": product,
                    "order_type": Order.OrderType.DIRECT,
                    "status": Order.Status.REGISTERED,
                    "amount": product.price,
                }
                data[field_name] = None
                with self.assertRaises(IntegrityError), transaction.atomic():
                    Order.objects.create(**data)

        auction_product, auction, winning_bid = self._create_auction_with_bid(
            title="Protected Order Product",
            bid_amount=Decimal("300.00"),
            bidder=self.buyer,
        )
        unused_bid = Bid.objects.create(
            auction=auction,
            bidder=self.other_buyer,
            amount=Decimal("350.00"),
        )
        order = Order.objects.create(
            buyer=self.buyer,
            product=auction_product,
            order_type=Order.OrderType.AUCTION,
            amount=winning_bid.amount,
            winning_bid=winning_bid,
        )

        for protected_obj in (self.buyer, auction_product, winning_bid):
            with self.subTest(protected=type(protected_obj).__name__):
                with self.assertRaises(ProtectedError), transaction.atomic():
                    protected_obj.delete()
        self.assertTrue(Order.objects.filter(pk=order.pk).exists())

        # Cross-model validation checks mismatched buyer, product, and amount.
        other_product = self._create_direct_product(
            title="Self Purchase Direct",
            price=Decimal("75.00"),
        )
        mismatched = Order(
            buyer=self.seller,
            product=other_product,
            order_type=Order.OrderType.AUCTION,
            amount=Decimal("99.00"),
            winning_bid=unused_bid,
        )
        with self.assertRaises(ValidationError) as ctx:
            mismatched.full_clean()
        self.assertTrue(
            {"order_type", "buyer", "winning_bid", "amount"}.issubset(
                ctx.exception.message_dict
            )
        )

    def test_deferred_foreign_keys_reject_missing_buyer_product_and_winning_bid(self):
        temp_buyer = User.objects.create_user(
            username="temp_deleted_buyer",
            email="temp_deleted_buyer@example.com",
            password="StrongPassword123!",
        )
        missing_buyer_id = temp_buyer.pk
        temp_buyer.delete()

        temp_product = self._create_direct_product(title="Temp Deleted Order Product")
        missing_product_id = temp_product.pk
        temp_product.delete()

        auction_product, _, temp_bid = self._create_auction_with_bid(
            title="Temp Bid Order Product",
        )
        missing_bid_id = temp_bid.pk
        temp_bid.delete()

        direct_product = self._create_direct_product(title="Valid Direct For FK")

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer_id=missing_buyer_id,
                product=direct_product,
                order_type=Order.OrderType.DIRECT,
                amount=direct_product.price,
            )
            connection.check_constraints()

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.buyer,
                product_id=missing_product_id,
                order_type=Order.OrderType.DIRECT,
                amount=Decimal("50.00"),
            )
            connection.check_constraints()

        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.create(
                buyer=self.buyer,
                product=auction_product,
                order_type=Order.OrderType.AUCTION,
                amount=Decimal("150.00"),
                winning_bid_id=missing_bid_id,
            )
            connection.check_constraints()
