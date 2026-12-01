import json
import os
import shutil
import tempfile
import threading
import unittest
from datetime import timedelta
from decimal import Decimal
from io import BytesIO, StringIO
from unittest.mock import patch

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import connection, connections
from django.test import RequestFactory, TestCase, TransactionTestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.auctions.admin import AuctionAdmin
from apps.auctions.models import Auction, Bid
from apps.auctions.services import (
    AuctionDomainError,
    finalize_auction,
    get_auction_state,
    place_bid,
)
from apps.catalog.models import Category, Product
from apps.core.jalali import format_jalali_datetime
from apps.orders.models import Order
from apps.orders.services import OrderDomainError, create_direct_purchase_order

User = get_user_model()


class DemoFlowTestBase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            username="fix_seller",
            email="fix_seller@example.com",
            password="StrongDemoPass123!",
        )
        cls.buyer = User.objects.create_user(
            username="fix_buyer",
            email="fix_buyer@example.com",
            password="StrongDemoPass123!",
        )
        cls.other = User.objects.create_user(
            username="fix_other",
            email="fix_other@example.com",
            password="StrongDemoPass123!",
        )
        cls.category = Category.objects.create(name="فناوری", slug="fix-tech")

    def _product_form_data(self, product, **overrides):
        data = {
            "title": product.title,
            "category": product.category_id or "",
            "sale_type": product.sale_type,
            "price": str(product.price),
            "description": product.description,
        }
        start = timezone.now() + timedelta(hours=1)
        end = timezone.now() + timedelta(days=2)
        if product.sale_type == Product.SaleType.AUCTION and hasattr(product, "auction"):
            start = product.auction.start_at
            end = product.auction.end_at
        data["start_at_jalali"] = format_jalali_datetime(start)
        data["end_at_jalali"] = format_jalali_datetime(end)
        data.update(overrides)
        return data


class DirectToAuctionConversionTests(DemoFlowTestBase):
    def _direct_product(self):
        return Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای مستقیم قابل تبدیل",
            description="توضیح",
            price=Decimal("1000000.00"),
            sale_type=Product.SaleType.DIRECT,
        )

    def test_owner_can_convert_direct_product_to_auction(self):
        product = self._direct_product()
        self.client.force_login(self.seller)
        data = self._product_form_data(
            product,
            sale_type=Product.SaleType.AUCTION,
            start_at_jalali=format_jalali_datetime(timezone.now() + timedelta(minutes=10)),
            end_at_jalali=format_jalali_datetime(timezone.now() + timedelta(days=1)),
        )
        response = self.client.post(reverse("catalog:product_edit", args=[product.pk]), data)
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))

        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.AUCTION)
        self.assertTrue(hasattr(product, "auction"))
        self.assertIsNotNone(product.auction.start_at)
        self.assertIsNotNone(product.auction.end_at)
        self.assertFalse(Order.objects.filter(product=product).exists())

    def test_invalid_times_do_not_change_product_or_create_auction(self):
        product = self._direct_product()
        self.client.force_login(self.seller)
        data = self._product_form_data(
            product,
            sale_type=Product.SaleType.AUCTION,
            start_at_jalali=format_jalali_datetime(timezone.now() + timedelta(days=2)),
            end_at_jalali=format_jalali_datetime(timezone.now() + timedelta(days=1)),
        )
        response = self.client.post(reverse("catalog:product_edit", args=[product.pk]), data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "بعد از زمان شروع")

        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.DIRECT)
        self.assertFalse(Auction.objects.filter(product=product).exists())

    def test_sold_direct_product_cannot_become_auction(self):
        product = self._direct_product()
        create_direct_purchase_order(product_id=product.pk, buyer=self.buyer)
        self.client.force_login(self.seller)
        data = self._product_form_data(
            product,
            sale_type=Product.SaleType.AUCTION,
            start_at_jalali=format_jalali_datetime(timezone.now() + timedelta(minutes=10)),
            end_at_jalali=format_jalali_datetime(timezone.now() + timedelta(days=1)),
        )
        response = self.client.post(reverse("catalog:product_edit", args=[product.pk]), data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "نوع فروش قابل تغییر نیست")

        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.DIRECT)
        self.assertFalse(Auction.objects.filter(product=product).exists())

    def test_non_owner_cannot_convert(self):
        product = self._direct_product()
        self.client.force_login(self.other)
        response = self.client.get(reverse("catalog:product_edit", args=[product.pk]))
        self.assertEqual(response.status_code, 403)

    def test_failure_while_saving_auction_rolls_back_product_change(self):
        product = self._direct_product()
        self.client.force_login(self.seller)
        data = self._product_form_data(
            product,
            sale_type=Product.SaleType.AUCTION,
            start_at_jalali=format_jalali_datetime(timezone.now() + timedelta(minutes=10)),
            end_at_jalali=format_jalali_datetime(timezone.now() + timedelta(days=1)),
        )
        with patch(
            "apps.catalog.views.Auction.save",
            side_effect=ValidationError("خطای شبیه‌سازی‌شده در ذخیره مزایده"),
        ):
            response = self.client.post(reverse("catalog:product_edit", args=[product.pk]), data)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ذخیره تغییرات انجام نشد")
        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.DIRECT)
        self.assertFalse(Auction.objects.filter(product=product).exists())


class AuctionEditTimePrecisionTests(DemoFlowTestBase):
    def _auction_product(self, *, with_bid: bool):
        now = timezone.now()
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای مزایده‌ای",
            description="توضیح",
            price=Decimal("5000000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction = Auction.objects.create(
            product=product,
            start_at=now - timedelta(hours=1),
            end_at=now + timedelta(days=1),
        )
        if with_bid:
            place_bid(auction_id=auction.pk, bidder=self.buyer, amount=Decimal("5000000.00"))
        return product, auction, now

    def test_editing_title_preserves_seconds_and_microseconds(self):
        product, auction, _ = self._auction_product(with_bid=True)
        original_start = auction.start_at
        original_end = auction.end_at
        self.assertNotEqual(original_start.microsecond, 0)
        self.assertNotEqual(original_end.microsecond, 0)

        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_edit", args=[product.pk]),
            self._product_form_data(
                product,
                title="عنوان ویرایش‌شده بدون تغییر زمان",
            ),
        )
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))

        product.refresh_from_db()
        auction.refresh_from_db()
        self.assertEqual(product.title, "عنوان ویرایش‌شده بدون تغییر زمان")
        self.assertEqual(auction.start_at, original_start)
        self.assertEqual(auction.end_at, original_end)
        self.assertEqual(auction.start_at.microsecond, original_start.microsecond)
        self.assertEqual(auction.end_at.microsecond, original_end.microsecond)

    def test_alternate_formatting_of_unchanged_time_preserves_stored_instant(self):
        product, auction, _ = self._auction_product(with_bid=True)
        original_start = auction.start_at
        original_end = auction.end_at
        persian_digits = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
        start_alt = format_jalali_datetime(original_start).replace("/", "-").translate(persian_digits)
        end_alt = format_jalali_datetime(original_end).replace("/", "-").translate(persian_digits)

        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_edit", args=[product.pk]),
            self._product_form_data(
                product,
                title="ویرایش با قالب تاریخ متفاوت",
                start_at_jalali=start_alt,
                end_at_jalali=end_alt,
            ),
        )
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))

        auction.refresh_from_db()
        self.assertEqual(auction.start_at, original_start)
        self.assertEqual(auction.end_at, original_end)
        self.assertEqual(auction.start_at.microsecond, original_start.microsecond)
        self.assertEqual(auction.end_at.microsecond, original_end.microsecond)

    def test_real_time_change_after_bid_is_rejected(self):
        product, auction, _ = self._auction_product(with_bid=True)
        original_start = auction.start_at
        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_edit", args=[product.pk]),
            self._product_form_data(
                product,
                start_at_jalali=format_jalali_datetime(original_start + timedelta(minutes=30)),
            ),
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "پس از ثبت پیشنهاد یا نهایی‌سازی")

        auction.refresh_from_db()
        self.assertEqual(auction.start_at, original_start)

    def test_time_change_before_any_bid_is_allowed(self):
        product, auction, _ = self._auction_product(with_bid=False)
        new_start = (auction.start_at + timedelta(minutes=45)).replace(
            second=0, microsecond=0
        )
        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_edit", args=[product.pk]),
            self._product_form_data(
                product,
                start_at_jalali=format_jalali_datetime(new_start),
            ),
        )
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))
        auction.refresh_from_db()
        self.assertEqual(auction.start_at, new_start)


class SearchValidationTests(DemoFlowTestBase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.art = Category.objects.create(name="هنر", slug="fix-art")
        cls.laptop = Product.objects.create(
            seller=cls.seller,
            category=cls.category,
            title="لپ‌تاپ تست",
            description="x",
            price=Decimal("100.00"),
        )
        cls.painting = Product.objects.create(
            seller=cls.seller,
            category=cls.art,
            title="تابلو تست",
            description="x",
            price=Decimal("200.00"),
        )

    def test_title_only_search(self):
        response = self.client.get(reverse("catalog:product_list"), {"q": "لپ‌تاپ"})
        self.assertContains(response, "لپ‌تاپ تست")
        self.assertNotContains(response, "تابلو تست")

    def test_category_only_filter(self):
        response = self.client.get(
            reverse("catalog:product_list"), {"category": self.art.pk}
        )
        self.assertContains(response, "تابلو تست")
        self.assertNotContains(response, "لپ‌تاپ تست")

    def test_valid_title_and_category_combination(self):
        response = self.client.get(
            reverse("catalog:product_list"),
            {"q": "تابلو", "category": self.art.pk},
        )
        self.assertContains(response, "تابلو تست")
        self.assertNotContains(response, "لپ‌تاپ تست")

    def test_empty_result(self):
        response = self.client.get(
            reverse("catalog:product_list"), {"q": "مقدار-ناموجود-xyz"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "هیچ کالایی")

    def test_invalid_category_shows_error_and_does_not_show_unrelated_products(self):
        response = self.client.get(
            reverse("catalog:product_list"), {"q": "لپ‌تاپ", "category": "999999"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "دسته‌بندی انتخاب‌شده معتبر نیست")
        self.assertContains(response, "999999")
        self.assertNotContains(response, "لپ‌تاپ تست")
        self.assertNotContains(response, "تابلو تست")
        # The valid part of the submitted query is preserved in the bound form.
        self.assertContains(response, 'value="لپ‌تاپ"')


class AdminAuctionGuardTests(DemoFlowTestBase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(
            username="fix_admin",
            email="fix_admin@example.com",
            password="StrongDemoPass123!",
        )
        self.client.force_login(self.admin_user)

    def _admin_product_payload(self, **overrides):
        payload = {
            "seller": self.seller.pk,
            "category": self.category.pk,
            "title": "کالای ادمین",
            "description": "توضیح",
            "price": "1000000.00",
            "sale_type": Product.SaleType.DIRECT,
            "is_available": "on",
        }
        payload.update(overrides)
        return payload

    def test_admin_cannot_create_incomplete_auction_product(self):
        response = self.client.post(
            reverse("admin:catalog_product_add"),
            self._admin_product_payload(
                title="مزایده ناقص ادمین",
                sale_type=Product.SaleType.AUCTION,
            ),
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ثبت کالای مزایده‌ای از فرم عمومی ادمین مجاز نیست")
        self.assertFalse(Product.objects.filter(title="مزایده ناقص ادمین").exists())

    def test_admin_cannot_flip_direct_product_to_auction(self):
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای مستقیم ادمین",
            description="x",
            price=Decimal("10.00"),
        )
        response = self.client.post(
            reverse("admin:catalog_product_change", args=[product.pk]),
            self._admin_product_payload(
                title=product.title,
                sale_type=Product.SaleType.AUCTION,
            ),
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "رکورد مزایده برای آن وجود ندارد")
        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.DIRECT)
        self.assertFalse(Auction.objects.filter(product=product).exists())

    def test_admin_cannot_flip_auction_product_to_direct(self):
        now = timezone.now()
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای مزایده ادمین",
            description="x",
            price=Decimal("10.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        Auction.objects.create(
            product=product,
            start_at=now,
            end_at=now + timedelta(days=1),
        )
        response = self.client.post(
            reverse("admin:catalog_product_change", args=[product.pk]),
            self._admin_product_payload(
                title=product.title,
                sale_type=Product.SaleType.DIRECT,
            ),
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "تغییر نوع آن به فروش مستقیم مجاز نیست")
        product.refresh_from_db()
        self.assertEqual(product.sale_type, Product.SaleType.AUCTION)
        self.assertTrue(Auction.objects.filter(product=product).exists())

    def test_admin_cannot_delete_auction_row(self):
        request = RequestFactory().get("/")
        request.user = self.admin_user
        model_admin = AuctionAdmin(Auction, admin.site)
        self.assertFalse(model_admin.has_delete_permission(request))

    def test_seller_auction_creation_path_still_works(self):
        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "مزایده سالم فروشنده",
                "category": self.category.pk,
                "sale_type": Product.SaleType.AUCTION,
                "price": "2000000.00",
                "description": "توضیح",
                "start_at_jalali": format_jalali_datetime(
                    timezone.now() + timedelta(minutes=10)
                ),
                "end_at_jalali": format_jalali_datetime(
                    timezone.now() + timedelta(days=1)
                ),
            },
        )
        product = Product.objects.get(title="مزایده سالم فروشنده")
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))
        self.assertTrue(hasattr(product, "auction"))


class AccessControlAndBidRuleTests(DemoFlowTestBase):
    def test_guest_is_redirected_from_protected_pages(self):
        protected_urls = [
            reverse("accounts:profile"),
            reverse("catalog:product_create"),
            reverse("catalog:my_products"),
            reverse("auctions:my_auctions"),
            reverse("orders:my_purchases"),
            reverse("orders:my_sales"),
        ]
        for url in protected_urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)
                self.assertTrue(response.url.startswith(reverse("accounts:login")))

    def test_bid_before_start_and_below_base_are_rejected(self):
        now = timezone.now()
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای قواعد پیشنهاد",
            description="x",
            price=Decimal("1000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction = Auction.objects.create(
            product=product,
            start_at=now + timedelta(hours=1),
            end_at=now + timedelta(hours=2),
        )
        with self.assertRaises(AuctionDomainError):
            place_bid(auction_id=auction.pk, bidder=self.buyer, amount=Decimal("1000.00"))

        Auction.objects.filter(pk=auction.pk).update(
            start_at=now - timedelta(hours=1), end_at=now + timedelta(hours=1)
        )
        with self.assertRaises(AuctionDomainError):
            place_bid(auction_id=auction.pk, bidder=self.buyer, amount=Decimal("999.99"))

        self.assertEqual(auction.bids.count(), 0)

    def test_bid_after_finalization_is_rejected(self):
        now = timezone.now()
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="کالای نهایی‌شده",
            description="x",
            price=Decimal("1000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction = Auction.objects.create(
            product=product,
            start_at=now - timedelta(days=1),
            end_at=now + timedelta(hours=1),
        )
        place_bid(auction_id=auction.pk, bidder=self.buyer, amount=Decimal("1000.00"))
        Auction.objects.filter(pk=auction.pk).update(end_at=now - timedelta(minutes=1))
        finalize_auction(auction_id=auction.pk)

        with self.assertRaises(AuctionDomainError):
            place_bid(auction_id=auction.pk, bidder=self.other, amount=Decimal("1500.00"))
        self.assertEqual(auction.bids.count(), 1)


class FinalizationFlowTests(DemoFlowTestBase):
    def _auction_with_bid(self, *, end_offset_minutes=-1, with_bid=True):
        now = timezone.now()
        product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            title="مزایده نهایی‌سازی",
            description="x",
            price=Decimal("3000000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        # Bids are only allowed while the auction is active, so open it first
        # and move the deadline afterwards to model "time has passed".
        auction = Auction.objects.create(
            product=product,
            start_at=now - timedelta(days=1),
            end_at=now + timedelta(days=1),
        )
        if with_bid:
            place_bid(auction_id=auction.pk, bidder=self.buyer, amount=Decimal("3000000.00"))
        Auction.objects.filter(pk=auction.pk).update(
            end_at=now + timedelta(minutes=end_offset_minutes)
        )
        auction.refresh_from_db()
        return product, auction

    def test_seller_finalizes_with_winner_and_result_is_visible(self):
        product, auction = self._auction_with_bid()
        self.client.force_login(self.seller)
        response = self.client.post(reverse("auctions:finalize", args=[auction.pk]))
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))

        order = Order.objects.get(product=product)
        self.assertEqual(order.buyer, self.buyer)
        self.assertEqual(order.amount, Decimal("3000000.00"))
        self.assertEqual(order.order_type, Order.OrderType.AUCTION)
        product.refresh_from_db()
        self.assertFalse(product.is_available)

        detail = self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        self.assertContains(detail, "برنده مشخص شد")
        self.assertContains(detail, "3,000,000")

        # Idempotent: a second request must not create another order.
        self.client.post(reverse("auctions:finalize", args=[auction.pk]))
        self.assertEqual(Order.objects.filter(product=product).count(), 1)

    def test_buyer_can_see_final_result(self):
        product, auction = self._auction_with_bid()
        finalize_auction(auction_id=auction.pk)
        self.client.force_login(self.buyer)
        detail = self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        self.assertContains(detail, "برنده مشخص شد")
        self.assertContains(detail, "fix_buyer")

    def test_opening_result_page_does_not_finalize_due_auction(self):
        product, auction = self._auction_with_bid()
        # Anonymous GETs are read-only: no order and no finalized_at mutation.
        detail = self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        self.assertContains(detail, "هنوز نهایی نشده است")
        auction.refresh_from_db()
        self.assertIsNone(auction.finalized_at)
        self.assertFalse(Order.objects.filter(product=product).exists())

        bids_page = self.client.get(reverse("auctions:auction_bids", args=[auction.pk]))
        self.assertContains(bids_page, "هنوز نهایی نشده است")
        auction.refresh_from_db()
        self.assertIsNone(auction.finalized_at)
        self.assertFalse(Order.objects.filter(product=product).exists())

    def test_opening_result_page_without_bids_does_not_finalize(self):
        product, auction = self._auction_with_bid(with_bid=False)
        self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        auction.refresh_from_db()
        self.assertIsNone(auction.finalized_at)
        self.assertFalse(Order.objects.filter(product=product).exists())

    def test_scheduled_command_finalizes_due_auctions(self):
        product, auction = self._auction_with_bid()
        call_command("finalize_due_auctions", stdout=StringIO())
        auction.refresh_from_db()
        self.assertIsNotNone(auction.finalized_at)
        self.assertEqual(Order.objects.filter(product=product).count(), 1)

    def test_non_seller_non_staff_cannot_finalize(self):
        product, auction = self._auction_with_bid()
        self.client.force_login(self.other)
        response = self.client.post(reverse("auctions:finalize", args=[auction.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Order.objects.filter(product=product).exists())

    def test_finalize_before_end_is_rejected(self):
        product, auction = self._auction_with_bid(end_offset_minutes=30)
        self.client.force_login(self.seller)
        response = self.client.post(reverse("auctions:finalize", args=[auction.pk]))
        self.assertRedirects(
            response,
            reverse("catalog:product_detail", args=[product.pk]),
            fetch_redirect_response=False,
        )
        self.assertFalse(Order.objects.filter(product=product).exists())
        detail = self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        self.assertContains(detail, "هنوز به زمان پایان نرسیده")

    def test_no_bid_finishes_without_winner_or_order(self):
        product, auction = self._auction_with_bid(with_bid=False)
        self.client.force_login(self.seller)
        self.client.post(reverse("auctions:finalize", args=[auction.pk]))
        auction.refresh_from_db()
        self.assertIsNotNone(auction.finalized_at)
        self.assertEqual(get_auction_state(auction).code, "FINISHED_NO_WINNER")
        self.assertFalse(Order.objects.filter(product=product).exists())

    def test_bid_after_end_is_rejected(self):
        product, auction = self._auction_with_bid(with_bid=False)
        before = auction.bids.count()
        with self.assertRaises(AuctionDomainError):
            place_bid(
                auction_id=auction.pk,
                bidder=self.buyer,
                amount=Decimal("3000000.00"),
            )
        self.assertEqual(auction.bids.count(), before)

    def test_finalize_endpoint_requires_post(self):
        _, auction = self._auction_with_bid()
        self.client.force_login(self.seller)
        response = self.client.get(reverse("auctions:finalize", args=[auction.pk]))
        self.assertEqual(response.status_code, 405)


@unittest.skipUnless(connection.vendor == "postgresql", "PostgreSQL-specific concurrency test")
class AuctionConcurrencyTests(TransactionTestCase):
    reset_sequences = True

    def setUp(self):
        self.seller = User.objects.create_user(
            username="con_seller", email="con_seller@example.com"
        )
        self.buyer1 = User.objects.create_user(
            username="con_buyer1", email="con_buyer1@example.com"
        )
        self.buyer2 = User.objects.create_user(
            username="con_buyer2", email="con_buyer2@example.com"
        )
        now = timezone.now()
        self.product = Product.objects.create(
            seller=self.seller,
            title="کالای هم‌زمانی",
            description="x",
            price=Decimal("1000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        self.auction = Auction.objects.create(
            product=self.product,
            start_at=now - timedelta(days=1),
            end_at=now - timedelta(minutes=1),
        )
        self.bid = Bid.objects.create(
            auction=self.auction, bidder=self.buyer1, amount=Decimal("1000.00")
        )

    def _run_workers(self, worker):
        errors = []
        results = []
        barrier = threading.Barrier(2)

        def wrapped():
            try:
                barrier.wait(timeout=10)
                results.append(worker())
            except Exception as exc:  # pragma: no cover - diagnostic path
                errors.append(exc)
            finally:
                connections.close_all()

        threads = [threading.Thread(target=wrapped) for _ in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=20)
        return results, errors

    def test_concurrent_finalization_creates_exactly_one_order(self):
        results, errors = self._run_workers(
            lambda: finalize_auction(auction_id=self.auction.pk)[1].pk
        )
        self.assertEqual(errors, [])
        self.assertEqual(len(results), 2)
        self.assertEqual(len(set(results)), 1)
        self.assertEqual(Order.objects.filter(product=self.product).count(), 1)

    def test_concurrent_equal_bids_accept_only_one(self):
        self.auction.end_at = timezone.now() + timedelta(hours=1)
        self.auction.save(update_fields=["end_at"])
        self.bid.delete()

        def place(bidder):
            return place_bid(
                auction_id=self.auction.pk,
                bidder=bidder,
                amount=Decimal("1000.00"),
            )

        errors = []
        successes = []
        barrier = threading.Barrier(2)

        def worker(bidder):
            try:
                barrier.wait(timeout=10)
                successes.append(place(bidder).pk)
            except AuctionDomainError as exc:
                errors.append(exc)
            finally:
                connections.close_all()

        threads = [
            threading.Thread(target=worker, args=(self.buyer1,)),
            threading.Thread(target=worker, args=(self.buyer2,)),
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=20)

        self.assertEqual(len(successes), 1)
        self.assertEqual(len(errors), 1)
        self.assertEqual(Bid.objects.filter(auction=self.auction).count(), 1)


@unittest.skipUnless(connection.vendor == "postgresql", "PostgreSQL-specific concurrency test")
class DirectPurchaseConcurrencyTests(TransactionTestCase):
    reset_sequences = True

    def setUp(self):
        self.seller = User.objects.create_user(
            username="purchase_seller", email="purchase_seller@example.com"
        )
        self.buyer1 = User.objects.create_user(
            username="purchase_buyer1", email="purchase_buyer1@example.com"
        )
        self.buyer2 = User.objects.create_user(
            username="purchase_buyer2", email="purchase_buyer2@example.com"
        )
        self.product = Product.objects.create(
            seller=self.seller,
            title="کالای خرید هم‌زمان",
            description="x",
            price=Decimal("2500.00"),
            sale_type=Product.SaleType.DIRECT,
        )

    def test_concurrent_direct_purchase_creates_exactly_one_order(self):
        barrier = threading.Barrier(2)
        successes = []
        errors = []

        def worker(buyer):
            try:
                barrier.wait(timeout=10)
                order = create_direct_purchase_order(
                    product_id=self.product.pk, buyer=buyer
                )
                successes.append(order.pk)
            except OrderDomainError as exc:
                errors.append(exc)
            finally:
                connections.close_all()

        threads = [
            threading.Thread(target=worker, args=(self.buyer1,)),
            threading.Thread(target=worker, args=(self.buyer2,)),
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=20)

        self.assertEqual(len(successes), 1)
        self.assertEqual(len(errors), 1)
        self.assertEqual(Order.objects.filter(product=self.product).count(), 1)
        self.product.refresh_from_db()
        self.assertFalse(self.product.is_available)


class SeedDemoDataSafetyTests(TestCase):
    def setUp(self):
        self.media_root = tempfile.mkdtemp(prefix="demo-seed-test-")
        self.media_override = override_settings(MEDIA_ROOT=self.media_root)
        self.media_override.enable()

    def tearDown(self):
        self.media_override.disable()
        shutil.rmtree(self.media_root, ignore_errors=True)

    def _manifest_path(self):
        return os.path.join(self.media_root, "demo", "seed_manifest.json")

    def _counts(self):
        return (
            User.objects.count(),
            Category.objects.count(),
            Product.objects.count(),
            Auction.objects.count(),
            Bid.objects.count(),
            Order.objects.count(),
        )

    def test_seed_is_idempotent_and_manifest_is_written(self):
        call_command("seed_demo_data", stdout=StringIO())
        first_counts = self._counts()
        first_ids = set(Product.objects.values_list("pk", flat=True))
        self.assertTrue(os.path.exists(self._manifest_path()))

        call_command("seed_demo_data", stdout=StringIO())
        self.assertEqual(first_counts, self._counts())
        self.assertEqual(first_ids, set(Product.objects.values_list("pk", flat=True)))

        manifest = json.loads(open(self._manifest_path(), encoding="utf-8").read())
        self.assertEqual(manifest["version"], 2)
        self.assertEqual(manifest["database"]["name"], connection.settings_dict["NAME"])
        self.assertEqual(len(manifest["products"]), 9)

    def test_reset_recreates_only_demo_data_and_preserves_unrelated_rows(self):
        real_user = User.objects.create_user(
            username="real_user", email="real@example.com", password="StrongDemoPass123!"
        )
        real_product = Product.objects.create(
            seller=real_user,
            title="کالای واقعی کاربر",
            description="x",
            price=Decimal("50.00"),
        )

        call_command("seed_demo_data", stdout=StringIO())
        old_demo_ids = set(
            Product.objects.filter(seller__username="seller_ali").values_list("pk", flat=True)
        )
        old_ended_auction = Auction.objects.get(product__title="تابلو نقاشی رنگ روغن")
        old_end_at = old_ended_auction.end_at

        call_command("seed_demo_data", "--reset-demo", stdout=StringIO())

        self.assertTrue(Product.objects.filter(pk=real_product.pk).exists())
        self.assertTrue(User.objects.filter(pk=real_user.pk).exists())
        new_demo_ids = set(
            Product.objects.filter(seller__username="seller_ali").values_list("pk", flat=True)
        )
        self.assertTrue(new_demo_ids)
        self.assertTrue(old_demo_ids.isdisjoint(new_demo_ids))
        new_ended_auction = Auction.objects.get(product__title="تابلو نقاشی رنگ روغن")
        self.assertGreater(new_ended_auction.end_at, old_end_at)

    def test_reset_refuses_when_demo_product_has_untracked_order(self):
        call_command("seed_demo_data", stdout=StringIO())
        product = Product.objects.get(title="لپ‌تاپ مهندسی کارکرده تمیز")
        real_buyer = User.objects.create_user(
            username="real_buyer", email="real_buyer@example.com"
        )
        order = create_direct_purchase_order(product_id=product.pk, buyer=real_buyer)

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", "--reset-demo", stdout=StringIO())

        self.assertTrue(Order.objects.filter(pk=order.pk).exists())
        self.assertTrue(Product.objects.filter(pk=product.pk).exists())

    def test_normal_run_after_purchase_does_not_silently_reset_sold_item(self):
        call_command("seed_demo_data", stdout=StringIO())
        product = Product.objects.get(title="لپ‌تاپ مهندسی کارکرده تمیز")
        real_buyer = User.objects.create_user(
            username="normal_buyer", email="normal_buyer@example.com"
        )
        order = create_direct_purchase_order(product_id=product.pk, buyer=real_buyer)
        counts_after_purchase = self._counts()

        call_command("seed_demo_data", stdout=StringIO())

        self.assertEqual(counts_after_purchase, self._counts())
        self.assertTrue(Order.objects.filter(pk=order.pk).exists())
        product.refresh_from_db()
        self.assertFalse(product.is_available)

    def test_reset_refuses_when_demo_product_has_untracked_auction(self):
        call_command("seed_demo_data", stdout=StringIO())
        product = Product.objects.get(title="لپ‌تاپ مهندسی کارکرده تمیز")
        now = timezone.now()
        extra_auction = Auction.objects.create(
            product=product,
            start_at=now,
            end_at=now + timedelta(days=1),
        )

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", "--reset-demo", stdout=StringIO())

        self.assertTrue(Product.objects.filter(pk=product.pk).exists())
        self.assertTrue(Auction.objects.filter(pk=extra_auction.pk).exists())

    def test_reset_refuses_manifest_from_another_database(self):
        call_command("seed_demo_data", stdout=StringIO())
        counts_before = self._counts()
        manifest = json.loads(open(self._manifest_path(), encoding="utf-8").read())
        manifest["database"] = {
            "vendor": manifest["database"]["vendor"],
            "name": "another_isolated_database",
        }
        with open(self._manifest_path(), "w", encoding="utf-8") as handle:
            json.dump(manifest, handle, ensure_ascii=False)

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", "--reset-demo", stdout=StringIO())

        self.assertEqual(counts_before, self._counts())
        self.assertTrue(
            Product.objects.filter(title="لپ‌تاپ مهندسی کارکرده تمیز").exists()
        )

    def test_normal_run_refuses_manifest_from_another_database(self):
        call_command("seed_demo_data", stdout=StringIO())
        counts_before = self._counts()
        manifest = json.loads(open(self._manifest_path(), encoding="utf-8").read())
        manifest["database"]["name"] = "another_isolated_database"
        with open(self._manifest_path(), "w", encoding="utf-8") as handle:
            json.dump(manifest, handle, ensure_ascii=False)

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", stdout=StringIO())

        self.assertEqual(counts_before, self._counts())

    def test_corrupt_manifest_is_refused_for_seed_and_reset(self):
        os.makedirs(os.path.dirname(self._manifest_path()), exist_ok=True)
        with open(self._manifest_path(), "w", encoding="utf-8") as handle:
            handle.write("{not valid json")

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", stdout=StringIO())
        with self.assertRaises(CommandError):
            call_command("seed_demo_data", "--reset-demo", stdout=StringIO())

        self.assertFalse(Product.objects.exists())

    def test_seed_refuses_existing_demo_username_with_another_email(self):
        User.objects.create_user(
            username="seller_ali",
            email="real-person@example.com",
            password="StrongDemoPass123!",
        )

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", stdout=StringIO())

        self.assertFalse(Product.objects.exists())

    def test_seed_refuses_existing_demo_category_with_another_name(self):
        Category.objects.create(slug="electronics", name="دسته واقعی و نامرتبط")

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", stdout=StringIO())

        self.assertFalse(Product.objects.exists())
        self.assertEqual(Category.objects.get(slug="electronics").name, "دسته واقعی و نامرتبط")

    def test_seed_refuses_existing_demo_title_with_another_sale_type(self):
        seller = User.objects.create_user(
            username="seller_ali",
            email="ali@demo.local",
            password="StrongDemoPass123!",
        )
        Product.objects.create(
            seller=seller,
            title="لپ‌تاپ مهندسی کارکرده تمیز",
            description="نوع متفاوت",
            price=Decimal("24500000.00"),
            sale_type=Product.SaleType.AUCTION,
        )

        with self.assertRaises(CommandError):
            call_command("seed_demo_data", stdout=StringIO())

        self.assertEqual(Product.objects.count(), 1)

    def test_normal_rerun_does_not_refresh_ended_auction(self):
        call_command("seed_demo_data", stdout=StringIO())
        ended = Auction.objects.get(product__title="تابلو نقاشی رنگ روغن")
        original_end_at = ended.end_at
        self.assertIsNone(ended.finalized_at)

        call_command("seed_demo_data", stdout=StringIO())

        ended.refresh_from_db()
        self.assertEqual(ended.end_at, original_end_at)
        self.assertIsNone(ended.finalized_at)

    def test_reset_without_manifest_is_refused(self):
        with self.assertRaises(CommandError):
            call_command("seed_demo_data", "--reset-demo", stdout=StringIO())
        self.assertEqual(Product.objects.count(), 0)

    def test_password_option_is_used_for_new_demo_accounts(self):
        call_command(
            "seed_demo_data",
            password="AnotherDemoPass123!",
            stdout=StringIO(),
        )
        seller = User.objects.get(username="seller_ali")
        self.assertTrue(seller.check_password("AnotherDemoPass123!"))


class ImageUploadTests(TestCase):
    def setUp(self):
        self.media_root = tempfile.mkdtemp(prefix="demo-image-test-")
        self.media_override = override_settings(MEDIA_ROOT=self.media_root)
        self.media_override.enable()
        self.seller = User.objects.create_user(
            username="image_seller",
            email="image_seller@example.com",
            password="StrongDemoPass123!",
        )

    def tearDown(self):
        self.media_override.disable()
        shutil.rmtree(self.media_root, ignore_errors=True)

    def test_product_image_upload_and_display(self):
        buffer = BytesIO()
        Image.new("RGB", (4, 4), color="red").save(buffer, format="PNG")
        upload = SimpleUploadedFile(
            "demo-test.png", buffer.getvalue(), content_type="image/png"
        )
        self.client.force_login(self.seller)
        response = self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "کالای دارای تصویر",
                "category": "",
                "sale_type": Product.SaleType.DIRECT,
                "price": "123000.00",
                "description": "تصویر تست",
                "image": upload,
            },
        )
        product = Product.objects.get(title="کالای دارای تصویر")
        self.assertRedirects(response, reverse("catalog:product_detail", args=[product.pk]))
        self.assertTrue(product.image)
        self.assertTrue(os.path.exists(product.image.path))

        detail = self.client.get(reverse("catalog:product_detail", args=[product.pk]))
        self.assertContains(detail, product.image.url)


class FullDemoScenarioTests(TestCase):
    def test_register_sell_buy_auction_bid_finalize_and_view_result(self):
        # Seller registration
        self.client.post(
            reverse("accounts:register"),
            {
                "username": "scenario_seller",
                "email": "scenario_seller@example.com",
                "first_name": "فروشنده",
                "last_name": "سناریو",
                "phone_number": "",
                "password1": "StrongDemoPass123!",
                "password2": "StrongDemoPass123!",
            },
        )
        # Buyer registration
        self.client.post(
            reverse("accounts:register"),
            {
                "username": "scenario_buyer",
                "email": "scenario_buyer@example.com",
                "first_name": "خریدار",
                "last_name": "سناریو",
                "phone_number": "",
                "password1": "StrongDemoPass123!",
                "password2": "StrongDemoPass123!",
            },
        )
        seller = User.objects.get(username="scenario_seller")
        buyer = User.objects.get(username="scenario_buyer")

        # Seller creates a direct product
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_seller@example.com", "password": "StrongDemoPass123!"},
        )
        self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "کالای مستقیم سناریو",
                "category": "",
                "sale_type": Product.SaleType.DIRECT,
                "price": "750000.00",
                "description": "توضیح",
            },
        )
        direct_product = Product.objects.get(title="کالای مستقیم سناریو")

        # Buyer buys it
        self.client.post(reverse("accounts:logout"))
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_buyer@example.com", "password": "StrongDemoPass123!"},
        )
        buy_response = self.client.post(
            reverse("orders:direct_purchase", args=[direct_product.pk]),
            {"confirm": "on"},
        )
        direct_order = Order.objects.get(product=direct_product)
        self.assertRedirects(
            buy_response, reverse("orders:order_detail", args=[direct_order.pk])
        )

        # Seller creates an auction
        self.client.post(reverse("accounts:logout"))
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_seller@example.com", "password": "StrongDemoPass123!"},
        )
        self.client.post(
            reverse("catalog:product_create"),
            {
                "title": "کالای مزایده سناریو",
                "category": "",
                "sale_type": Product.SaleType.AUCTION,
                "price": "900000.00",
                "description": "توضیح",
                "start_at_jalali": format_jalali_datetime(
                    timezone.now() - timedelta(minutes=5)
                ),
                "end_at_jalali": format_jalali_datetime(
                    timezone.now() + timedelta(days=1)
                ),
            },
        )
        auction_product = Product.objects.get(title="کالای مزایده سناریو")
        auction = auction_product.auction

        # Buyer bids
        self.client.post(reverse("accounts:logout"))
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_buyer@example.com", "password": "StrongDemoPass123!"},
        )
        self.client.post(
            reverse("auctions:place_bid", args=[auction.pk]),
            {"amount": "900000.00"},
        )
        self.assertEqual(auction.bids.count(), 1)

        # Auction reaches its end; seller finalizes through the visible endpoint.
        Auction.objects.filter(pk=auction.pk).update(
            end_at=timezone.now() - timedelta(minutes=1)
        )
        self.client.post(reverse("accounts:logout"))
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_seller@example.com", "password": "StrongDemoPass123!"},
        )
        finalize_response = self.client.post(
            reverse("auctions:finalize", args=[auction.pk])
        )
        self.assertRedirects(
            finalize_response,
            reverse("catalog:product_detail", args=[auction_product.pk]),
        )
        auction_order = Order.objects.get(product=auction_product)
        self.assertEqual(auction_order.buyer, buyer)
        self.assertEqual(auction_order.amount, Decimal("900000.00"))

        detail = self.client.get(
            reverse("catalog:product_detail", args=[auction_product.pk])
        )
        self.assertContains(detail, "برنده مشخص شد")
        self.assertContains(detail, "scenario_buyer")

        # Buyer sees the result and the order.
        self.client.post(reverse("accounts:logout"))
        self.client.post(
            reverse("accounts:login"),
            {"email": "scenario_buyer@example.com", "password": "StrongDemoPass123!"},
        )
        buyer_detail = self.client.get(
            reverse("catalog:product_detail", args=[auction_product.pk])
        )
        self.assertContains(buyer_detail, "برنده مشخص شد")
        purchases = self.client.get(reverse("orders:my_purchases"))
        self.assertContains(purchases, "کالای مزایده سناریو")
        self.assertContains(purchases, "کالای مستقیم سناریو")

