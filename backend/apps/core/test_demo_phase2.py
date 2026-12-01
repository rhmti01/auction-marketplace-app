from datetime import date, timedelta
from decimal import Decimal
from io import StringIO
import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.auctions.models import Auction, Bid
from apps.auctions.services import AuctionDomainError, finalize_auction, get_auction_state, place_bid
from apps.catalog.models import Category, Product
from apps.core.jalali import (
    format_jalali_date,
    format_jalali_datetime,
    gregorian_to_jalali,
    jalali_to_gregorian,
    parse_jalali_datetime,
)
from apps.orders.models import Order

User = get_user_model()


class JalaliHelperTests(TestCase):
    def test_known_gregorian_jalali_conversions_and_round_trip(self):
        self.assertEqual(gregorian_to_jalali(2025, 3, 20), (1403, 12, 30))
        self.assertEqual(gregorian_to_jalali(2025, 3, 21), (1404, 1, 1))
        self.assertEqual(gregorian_to_jalali(2026, 3, 21), (1405, 1, 1))
        self.assertEqual(gregorian_to_jalali(2026, 12, 1), (1405, 9, 10))
        self.assertEqual(jalali_to_gregorian(1405, 9, 10), (2026, 12, 1))
        self.assertEqual(format_jalali_date(date(2026, 12, 1)), "1405/09/10")

    def test_parse_jalali_datetime_with_persian_digits_and_invalid_input(self):
        dt = parse_jalali_datetime("۱۴۰۵/۰۹/۱۰ ۱۴:۳۰")
        self.assertEqual(format_jalali_datetime(dt), "1405/09/10 14:30")
        self.assertEqual(parse_jalali_datetime("1405/09/10 14:30"), dt)
        with self.assertRaises(ValueError):
            parse_jalali_datetime("1405/09/10 24:60")
        with self.assertRaises(ValueError):
            parse_jalali_datetime("1404/12/30 12:00")  # 1404 is not a Jalali leap year
        with self.assertRaises(ValueError):
            parse_jalali_datetime("invalid")


class AccountsDemoFlowTests(TestCase):
    def test_register_normalizes_email_and_blank_phone_and_logs_in_with_email(self):
        resp1 = self.client.post(
            reverse("accounts:register"),
            {
                "username": "u1",
                "email": "  Alice@Example.COM ",
                "first_name": "آلیس",
                "last_name": "تست",
                "phone_number": "",
                "password1": "StrongDemoPass123!",
                "password2": "StrongDemoPass123!",
            },
        )
        self.assertRedirects(resp1, reverse("accounts:login"))

        resp2 = self.client.post(
            reverse("accounts:register"),
            {
                "username": "u2",
                "email": "bob@example.com",
                "phone_number": "   ",
                "password1": "StrongDemoPass123!",
                "password2": "StrongDemoPass123!",
            },
        )
        self.assertRedirects(resp2, reverse("accounts:login"))
        self.assertIsNone(User.objects.get(username="u1").phone_number)
        self.assertIsNone(User.objects.get(username="u2").phone_number)

        login_resp = self.client.post(
            reverse("accounts:login"),
            {"email": "ALICE@example.com", "password": "StrongDemoPass123!"},
        )
        self.assertRedirects(login_resp, reverse("catalog:product_list"))

        profile_resp = self.client.get(reverse("accounts:profile"))
        self.assertEqual(profile_resp.status_code, 200)
        self.assertContains(profile_resp, "alice@example.com")

        get_logout = self.client.get(reverse("accounts:logout"))
        self.assertEqual(get_logout.status_code, 405)

        post_logout = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(post_logout, reverse("catalog:product_list"))


class CatalogOrdersAuctionsDemoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            username="seller_demo",
            email="seller@demo.test",
            password="StrongDemoPass123!",
        )
        cls.buyer = User.objects.create_user(
            username="buyer_demo",
            email="buyer@demo.test",
            password="StrongDemoPass123!",
        )
        cls.other = User.objects.create_user(
            username="other_demo",
            email="other@demo.test",
            password="StrongDemoPass123!",
        )
        cls.cat_tech = Category.objects.create(name="فناوری", slug="tech")
        cls.cat_art = Category.objects.create(name="هنر", slug="art")

    def test_create_direct_and_auction_product_search_and_edit_locks(self):
        self.client.force_login(self.seller)

        now = timezone.now()
        start_str = format_jalali_datetime(now - timedelta(minutes=5))
        end_str = format_jalali_datetime(now + timedelta(days=2))

        direct_resp = self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "موس گیمینگ",
                "category": self.cat_tech.pk,
                "sale_type": Product.SaleType.DIRECT,
                "price": "1500000",
                "description": "موس دقیق",
            },
        )
        direct_product = Product.objects.get(title="موس گیمینگ")
        self.assertRedirects(direct_resp, reverse("catalog:product_detail", args=[direct_product.pk]))

        auction_resp = self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "تابلو خطاطی",
                "category": self.cat_art.pk,
                "sale_type": Product.SaleType.AUCTION,
                "price": "2000000",
                "description": "اثر هنری",
                "start_at_jalali": start_str,
                "end_at_jalali": end_str,
            },
        )
        auction_product = Product.objects.get(title="تابلو خطاطی")
        self.assertRedirects(auction_resp, reverse("catalog:product_detail", args=[auction_product.pk]))
        self.assertTrue(hasattr(auction_product, "auction"))

        # Search + category filter together
        search_resp = self.client.get(
            reverse("catalog:product_list"),
            {"q": "تابلو", "category": self.cat_art.pk},
        )
        self.assertContains(search_resp, "تابلو خطاطی")
        self.assertNotContains(search_resp, "موس گیمینگ")

        # Non-owner edit forbidden
        self.client.force_login(self.buyer)
        forbidden_edit = self.client.get(reverse("catalog:product_edit", args=[direct_product.pk]))
        self.assertEqual(forbidden_edit.status_code, 403)

    def test_direct_purchase_flow_and_order_privacy(self):
        direct_product = Product.objects.create(
            seller=self.seller,
            category=self.cat_tech,
            title="کیبورد مکانیکی",
            description="سالم",
            price=Decimal("3000000.00"),
            sale_type=Product.SaleType.DIRECT,
        )
        # Seller cannot buy own product
        self.client.force_login(self.seller)
        self_buy = self.client.post(reverse("orders:direct_purchase", args=[direct_product.pk]), {"confirm": "on"})
        self.assertRedirects(self_buy, reverse("catalog:product_detail", args=[direct_product.pk]))
        self.assertFalse(Order.objects.filter(product=direct_product).exists())

        # Buyer purchases successfully at server price
        self.client.force_login(self.buyer)
        confirm_page = self.client.get(reverse("orders:direct_purchase", args=[direct_product.pk]))
        self.assertEqual(confirm_page.status_code, 200)
        buy_resp = self.client.post(reverse("orders:direct_purchase", args=[direct_product.pk]), {"confirm": "on"})
        order = Order.objects.get(product=direct_product)
        self.assertRedirects(buy_resp, reverse("orders:order_detail", args=[order.pk]))
        self.assertEqual(order.amount, Decimal("3000000.00"))
        self.assertEqual(order.buyer, self.buyer)
        direct_product.refresh_from_db()
        self.assertFalse(direct_product.is_available)

        # Second buyer cannot buy again
        self.client.force_login(self.other)
        second_buy = self.client.post(reverse("orders:direct_purchase", args=[direct_product.pk]), {"confirm": "on"})
        self.assertRedirects(second_buy, reverse("catalog:product_detail", args=[direct_product.pk]))
        self.assertEqual(Order.objects.filter(product=direct_product).count(), 1)

        # Third party cannot view order detail
        forbidden_order = self.client.get(reverse("orders:order_detail", args=[order.pk]))
        self.assertEqual(forbidden_order.status_code, 403)

    def test_bidding_and_idempotent_finalization_with_and_without_winner(self):
        now = timezone.now()
        win_prod = Product.objects.create(
            seller=self.seller,
            title="گیتار کلاسیک",
            description="سالم",
            price=Decimal("5000000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction = Auction.objects.create(
            product=win_prod,
            start_at=now - timedelta(hours=1),
            end_at=now + timedelta(hours=2),
        )

        # Seller cannot bid
        with self.assertRaises(AuctionDomainError):
            place_bid(auction_id=auction.pk, bidder=self.seller, amount=Decimal("5000000.00"))

        # First bid == base price accepted
        self.client.force_login(self.buyer)
        bid_resp = self.client.post(
            reverse("auctions:place_bid", args=[auction.pk]),
            {"amount": "5000000"},
        )
        self.assertRedirects(bid_resp, reverse("catalog:product_detail", args=[win_prod.pk]))
        self.assertEqual(auction.bids.count(), 1)

        # Equal highest bid rejected
        with self.assertRaises(AuctionDomainError):
            place_bid(auction_id=auction.pk, bidder=self.other, amount=Decimal("5000000.00"))

        # Higher bid accepted
        place_bid(auction_id=auction.pk, bidder=self.other, amount=Decimal("6200000.00"))

        # Privacy check on auction_bids: seller sees usernames, other sees masked bidder for buyer
        self.client.force_login(self.seller)
        seller_bids_page = self.client.get(reverse("auctions:auction_bids", args=[auction.pk]))
        self.assertContains(seller_bids_page, "buyer_demo")
        self.assertContains(seller_bids_page, "other_demo")

        self.client.force_login(self.buyer)
        buyer_bids_page = self.client.get(reverse("auctions:auction_bids", args=[auction.pk]))
        self.assertContains(buyer_bids_page, "buyer_demo")
        self.assertNotContains(buyer_bids_page, "other_demo")

        # Simulate due auction and finalize twice (idempotent)
        Auction.objects.filter(pk=auction.pk).update(end_at=now - timedelta(minutes=1))
        _, order1 = finalize_auction(auction_id=auction.pk)
        _, order2 = finalize_auction(auction_id=auction.pk)
        self.assertIsNotNone(order1)
        self.assertEqual(order1.pk, order2.pk)
        self.assertEqual(order1.buyer, self.other)
        self.assertEqual(order1.amount, Decimal("6200000.00"))
        win_prod.refresh_from_db()
        self.assertFalse(win_prod.is_available)

        # Auction with 0 bids ends FINISHED_NO_WINNER with 0 orders
        empty_prod = Product.objects.create(
            seller=self.seller,
            title="لنز دوربین",
            description="سالم",
            price=Decimal("1000000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        empty_auction = Auction.objects.create(
            product=empty_prod,
            start_at=now - timedelta(days=2),
            end_at=now - timedelta(minutes=5),
        )
        finalized_empty, empty_order = finalize_auction(auction_id=empty_auction.pk)
        self.assertIsNone(empty_order)
        self.assertEqual(get_auction_state(finalized_empty).code, "FINISHED_NO_WINNER")
        self.assertFalse(Order.objects.filter(product=empty_prod).exists())

    def test_seed_demo_data_command_is_idempotent(self):
        media_root = tempfile.mkdtemp(prefix="demo-phase2-seed-")
        try:
            with override_settings(MEDIA_ROOT=media_root):
                out = StringIO()
                call_command("seed_demo_data", stdout=out)
                first_counts = (
                    User.objects.count(),
                    Category.objects.count(),
                    Product.objects.count(),
                    Auction.objects.count(),
                    Bid.objects.count(),
                    Order.objects.count(),
                )
                call_command("seed_demo_data", stdout=out)
                second_counts = (
                    User.objects.count(),
                    Category.objects.count(),
                    Product.objects.count(),
                    Auction.objects.count(),
                    Bid.objects.count(),
                    Order.objects.count(),
                )
                self.assertEqual(first_counts, second_counts)
                self.assertGreaterEqual(Product.objects.count(), 9)
        finally:
            shutil.rmtree(media_root, ignore_errors=True)
