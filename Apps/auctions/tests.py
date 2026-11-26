from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, connection, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.utils import timezone

from Apps.auctions.models import Auction, Bid
from Apps.catalog.models import Product

User = get_user_model()


class AuctionAndBidConstraintTests(TestCase):
    """Database constraint and relationship tests for ``Auction`` and ``Bid``."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            username="auction_seller",
            email="auction_seller@example.com",
            password="StrongPassword123!",
        )
        cls.bidder = User.objects.create_user(
            username="auction_bidder",
            email="auction_bidder@example.com",
            password="StrongPassword123!",
        )
        cls.second_bidder = User.objects.create_user(
            username="auction_bidder_two",
            email="auction_bidder_two@example.com",
            password="StrongPassword123!",
        )

    def _create_product(self, title="Auction Item", sale_type=Product.SaleType.AUCTION):
        return Product.objects.create(
            seller=self.seller,
            title=title,
            description="Auction item description.",
            price=Decimal("100.00"),
            sale_type=sale_type,
        )

    def _create_auction(self, product=None, offset_hours=1, duration_hours=24):
        target_product = product or self._create_product()
        start_at = timezone.now() + timedelta(hours=offset_hours)
        end_at = start_at + timedelta(hours=duration_hours)
        return Auction.objects.create(
            product=target_product,
            start_at=start_at,
            end_at=end_at,
        )

    def test_valid_auction_and_bid_creation(self):
        product = self._create_product(title="Collectible Coin")
        start_at = timezone.now()
        end_at = start_at + timedelta(days=2)

        auction = Auction(
            product=product,
            start_at=start_at,
            end_at=end_at,
        )
        auction.full_clean()
        auction.save()

        self.assertIsNone(auction.finalized_at)
        self.assertEqual(str(auction), f"مزایده برای: {product.title}")
        self.assertEqual(product.auction, auction)

        first_bid = Bid(
            auction=auction,
            bidder=self.bidder,
            amount=Decimal("0.01"),
        )
        first_bid.full_clean()
        first_bid.save()

        second_bid = Bid.objects.create(
            auction=auction,
            bidder=self.bidder,
            amount=Decimal("250.50"),
        )
        third_bid = Bid.objects.create(
            auction=auction,
            bidder=self.second_bidder,
            amount=Decimal("300.00"),
        )

        self.assertIsNotNone(first_bid.created_at)
        self.assertEqual(
            str(second_bid),
            f"{self.bidder.username} - {second_bid.amount} ({product.title})",
        )
        self.assertCountEqual(
            auction.bids.all(),
            [first_bid, second_bid, third_bid],
        )
        self.assertCountEqual(self.bidder.bids.all(), [first_bid, second_bid])

    def test_start_at_must_be_earlier_than_end_at(self):
        now = timezone.now()
        invalid_windows = [
            ("equal_times", now, now),
            ("start_after_end", now + timedelta(hours=2), now),
        ]

        for label, start_at, end_at in invalid_windows:
            with self.subTest(case=label):
                product = self._create_product(title=f"Bad Window {label}")
                candidate = Auction(
                    product=product,
                    start_at=start_at,
                    end_at=end_at,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("end_at", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    Auction.objects.create(
                        product=product,
                        start_at=start_at,
                        end_at=end_at,
                    )

        auction = self._create_auction()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Auction.objects.filter(pk=auction.pk).update(end_at=auction.start_at)

    def test_one_auction_per_product_enforced(self):
        product = self._create_product(title="Single Auction Product")
        self._create_auction(product=product)

        start_at = timezone.now() + timedelta(days=3)
        end_at = start_at + timedelta(days=1)

        duplicate_auction = Auction(
            product=product,
            start_at=start_at,
            end_at=end_at,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_auction.full_clean()
        self.assertIn("product", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Auction.objects.create(
                product=product,
                start_at=start_at,
                end_at=end_at,
            )

    def test_positive_bid_amount_enforced(self):
        auction = self._create_auction()
        for invalid_amount in (Decimal("0.00"), Decimal("-0.01"), Decimal("-100.00")):
            with self.subTest(invalid_amount=invalid_amount):
                candidate = Bid(
                    auction=auction,
                    bidder=self.bidder,
                    amount=invalid_amount,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("amount", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    Bid.objects.create(
                        auction=auction,
                        bidder=self.bidder,
                        amount=invalid_amount,
                    )

        valid_bid = Bid.objects.create(
            auction=auction,
            bidder=self.bidder,
            amount=Decimal("150.00"),
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            Bid.objects.filter(pk=valid_bid.pk).update(amount=Decimal("0.00"))

    def test_required_fields_on_auction_and_bid_enforced(self):
        product = self._create_product(title="Required Field Auction")
        now = timezone.now()

        for field_name in ("product", "start_at", "end_at"):
            with self.subTest(model="Auction", null_field=field_name):
                data = {
                    "product": product,
                    "start_at": now,
                    "end_at": now + timedelta(hours=1),
                }
                data[field_name] = None
                with self.assertRaises(IntegrityError), transaction.atomic():
                    Auction.objects.create(**data)

        auction = self._create_auction(product=product)
        for field_name in ("auction", "bidder", "amount"):
            with self.subTest(model="Bid", null_field=field_name):
                data = {
                    "auction": auction,
                    "bidder": self.bidder,
                    "amount": Decimal("120.00"),
                }
                data[field_name] = None
                with self.assertRaises(IntegrityError), transaction.atomic():
                    Bid.objects.create(**data)

    def test_auction_and_bidder_relationships_and_validation(self):
        # Model validation rejects creating an auction for a DIRECT product.
        direct_product = self._create_product(
            title="Direct Product",
            sale_type=Product.SaleType.DIRECT,
        )
        now = timezone.now()
        invalid_auction = Auction(
            product=direct_product,
            start_at=now,
            end_at=now + timedelta(hours=6),
        )
        with self.assertRaises(ValidationError) as ctx:
            invalid_auction.full_clean()
        self.assertIn("product", ctx.exception.message_dict)

        # Product deletion cascades to Auction when there are no bids.
        unbid_product = self._create_product(title="Unbid Product")
        unbid_auction = self._create_auction(product=unbid_product)
        unbid_auction_id = unbid_auction.pk
        unbid_product.delete()
        self.assertFalse(Auction.objects.filter(pk=unbid_auction_id).exists())

        # Once a Bid exists, deleting Auction, Product, or Bidder is blocked by PROTECT.
        bid_product = self._create_product(title="Bid Protected Product")
        bid_auction = self._create_auction(product=bid_product)
        bid = Bid.objects.create(
            auction=bid_auction,
            bidder=self.bidder,
            amount=Decimal("200.00"),
        )
        for protected_obj in (bid_auction, bid_product, self.bidder):
            with self.subTest(protected=type(protected_obj).__name__):
                with self.assertRaises(ProtectedError), transaction.atomic():
                    protected_obj.delete()
        self.assertTrue(Bid.objects.filter(pk=bid.pk).exists())

        # Auction schedule and product are locked once bids exist.
        bid_auction.end_at += timedelta(hours=2)
        with self.assertRaises(ValidationError) as ctx:
            bid_auction.full_clean()
        self.assertIn("end_at", ctx.exception.message_dict)

    def test_deferred_foreign_keys_reject_missing_product_auction_and_bidder(self):
        temp_product = self._create_product(title="Temp Deleted Product")
        missing_product_id = temp_product.pk
        temp_product.delete()

        auction_for_temp = self._create_auction()
        missing_auction_id = auction_for_temp.pk
        auction_for_temp.delete()

        temp_bidder = User.objects.create_user(
            username="temp_deleted_bidder",
            email="temp_deleted_bidder@example.com",
            password="StrongPassword123!",
        )
        missing_bidder_id = temp_bidder.pk
        temp_bidder.delete()

        now = timezone.now()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Auction.objects.create(
                product_id=missing_product_id,
                start_at=now,
                end_at=now + timedelta(hours=4),
            )
            connection.check_constraints()

        valid_auction = self._create_auction()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Bid.objects.create(
                auction_id=missing_auction_id,
                bidder=self.bidder,
                amount=Decimal("110.00"),
            )
            connection.check_constraints()

        with self.assertRaises(IntegrityError), transaction.atomic():
            Bid.objects.create(
                auction=valid_auction,
                bidder_id=missing_bidder_id,
                amount=Decimal("110.00"),
            )
            connection.check_constraints()
