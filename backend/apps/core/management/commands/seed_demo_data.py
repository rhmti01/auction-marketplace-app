from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from apps.auctions.models import Auction, Bid
from apps.auctions.services import finalize_auction, place_bid
from apps.catalog.models import Category, Product
from apps.orders.services import create_direct_purchase_order


class Command(BaseCommand):
    help = "ایجاد داده‌های تستی استاندارد برای دمو فاز دوم (به‌صورت idempotent)"

    def _get_or_create_user(self, *, username: str, email: str, first_name: str, last_name: str, phone_number: str | None):
        User = get_user_model()
        user = User.objects.filter(username=username).first()
        if user is None:
            user = User.objects.create_user(
                username=username,
                email=email,
                password="DemoPassword123!",
                first_name=first_name,
                last_name=last_name,
                phone_number=phone_number,
            )
        return user

    def _get_or_create_product(self, *, seller, title: str, **defaults):
        product = Product.objects.filter(seller=seller, title=title).first()
        if product is None:
            product = Product(seller=seller, title=title, **defaults)
            product.full_clean()
            product.save()
            return product, True
        return product, False

    @transaction.atomic
    def handle(self, *args, **options):
        now = timezone.now()

        seller = self._get_or_create_user(
            username="seller_ali",
            email="ali@demo.local",
            first_name="علی",
            last_name="فروشنده",
            phone_number="09121110001",
        )
        buyer_sara = self._get_or_create_user(
            username="buyer_sara",
            email="sara@demo.local",
            first_name="سارا",
            last_name="خریدار",
            phone_number="09121110002",
        )
        buyer_reza = self._get_or_create_user(
            username="buyer_reza",
            email="reza@demo.local",
            first_name="رضا",
            last_name="پیشنهاددهنده",
            phone_number=None,
        )

        categories = {}
        for name, slug in (
            ("لوازم الکترونیکی", "electronics"),
            ("کتاب و هنر", "books-art"),
            ("کلکسیونی", "collectibles"),
        ):
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={"name": name})
            categories[slug] = cat

        # 1. DIRECT available
        self._get_or_create_product(
            seller=seller,
            title="لپ‌تاپ مهندسی کارکرده تمیز",
            category=categories["electronics"],
            description="لپ‌تاپ مناسب برنامه‌نویسی با رم ۱۶ گیگابایت و حافظه SSD.",
            price=Decimal("24500000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )

        # 2. DIRECT without category or image
        self._get_or_create_product(
            seller=seller,
            title="میز تحریر چوبی ساده",
            category=None,
            description="کالای نمونه بدون دسته‌بندی و تصویر جهت تست فیلدهای اختیاری.",
            price=Decimal("3200000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )

        # 3. DIRECT sold (has Order)
        sold_direct, created_sold = self._get_or_create_product(
            seller=seller,
            title="هدفون بی‌سیم حرفه‌ای",
            category=categories["electronics"],
            description="هدفون استودیویی فروخته‌شده در دمو خرید مستقیم.",
            price=Decimal("4800000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        if created_sold:
            create_direct_purchase_order(product_id=sold_direct.pk, buyer=buyer_sara)

        # 4. AUCTION NOT_STARTED
        not_started, created_ns = self._get_or_create_product(
            seller=seller,
            title="دوربین عکاسی آنالوگ کلاسیک",
            category=categories["collectibles"],
            description="مزایده شروع‌نشده برای تست محدودیت پیش از آغاز بازه.",
            price=Decimal("5500000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ns:
            Auction.objects.create(
                product=not_started,
                start_at=now + timedelta(days=1),
                end_at=now + timedelta(days=4),
            )

        # 5. AUCTION ACTIVE with 0 bids
        active_empty, created_ae = self._get_or_create_product(
            seller=seller,
            title="ساعت مچی کلکسیونی قدیمی",
            category=categories["collectibles"],
            description="مزایده فعال بدون پیشنهاد؛ اولین پیشنهاد می‌تواند برابر قیمت پایه باشد.",
            price=Decimal("7000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ae:
            Auction.objects.create(
                product=active_empty,
                start_at=now - timedelta(hours=2),
                end_at=now + timedelta(days=3),
            )

        # 6. AUCTION ACTIVE with incremental bids
        active_bids, created_ab = self._get_or_create_product(
            seller=seller,
            title="کنسول بازی نسل جدید",
            category=categories["electronics"],
            description="مزایده فعال دارای دو پیشنهاد ثبت‌شده.",
            price=Decimal("18000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ab:
            auction_ab = Auction.objects.create(
                product=active_bids,
                start_at=now - timedelta(hours=5),
                end_at=now + timedelta(days=2),
            )
            place_bid(auction_id=auction_ab.pk, bidder=buyer_sara, amount=Decimal("18000000.00"))
            place_bid(auction_id=auction_ab.pk, bidder=buyer_reza, amount=Decimal("19500000.00"))

        # 7. AUCTION ENDED_PENDING (due, unfinalized, has bids)
        ended_pending, created_ep = self._get_or_create_product(
            seller=seller,
            title="تابلو نقاشی رنگ روغن",
            category=categories["books-art"],
            description="مزایده سررسیدشده و منتظر اجرای دستور finalize_due_auctions.",
            price=Decimal("2500000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ep:
            auction_ep = Auction.objects.create(
                product=ended_pending,
                start_at=now - timedelta(days=3),
                end_at=now - timedelta(hours=1),
            )
            Bid.objects.create(auction=auction_ep, bidder=buyer_sara, amount=Decimal("2600000.00"))
            Bid.objects.create(auction=auction_ep, bidder=buyer_reza, amount=Decimal("3100000.00"))

        # 8. AUCTION FINISHED_WITH_WINNER
        finished_win, created_fw = self._get_or_create_product(
            seller=seller,
            title="دوچرخه کوهستان حرفه‌ای",
            category=categories["collectibles"],
            description="مزایده پایان‌یافته با برنده و سفارش ثبت‌شده.",
            price=Decimal("12000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_fw:
            auction_fw = Auction.objects.create(
                product=finished_win,
                start_at=now - timedelta(days=4),
                end_at=now - timedelta(days=1),
            )
            Bid.objects.create(auction=auction_fw, bidder=buyer_sara, amount=Decimal("13500000.00"))
            finalize_auction(auction_id=auction_fw.pk)

        # 9. AUCTION FINISHED_NO_WINNER
        finished_empty, created_fe = self._get_or_create_product(
            seller=seller,
            title="مجموعه کتاب خطی نفیس",
            category=categories["books-art"],
            description="مزایده پایان‌یافته بدون هیچ پیشنهادی (بدون سفارش).",
            price=Decimal("4000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_fe:
            auction_fe = Auction.objects.create(
                product=finished_empty,
                start_at=now - timedelta(days=5),
                end_at=now - timedelta(days=2),
            )
            finalize_auction(auction_id=auction_fe.pk)

        self.stdout.write(
            self.style.SUCCESS(
                "داده‌های تستی دمو با موفقیت آماده شدند.\n"
                "کاربران دمو (رمز همه: DemoPassword123!):\n"
                "  - فروشنده: ali@demo.local (seller_ali)\n"
                "  - خریدار ۱: sara@demo.local (buyer_sara)\n"
                "  - خریدار ۲: reza@demo.local (buyer_reza)"
            )
        )
