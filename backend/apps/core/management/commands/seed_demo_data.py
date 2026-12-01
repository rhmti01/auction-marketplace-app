import json
import os
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction
from django.db.models.deletion import ProtectedError
from django.utils import timezone

from apps.auctions.models import Auction, Bid
from apps.auctions.services import finalize_auction, place_bid
from apps.catalog.models import Category, Product
from apps.orders.models import Order
from apps.orders.services import create_direct_purchase_order

MANIFEST_VERSION = 2
DEFAULT_DEMO_PASSWORD = "DemoPassword123!"


class Command(BaseCommand):
    help = (
        "ایجاد داده‌های تستی استاندارد برای دمو فاز دوم (به‌صورت idempotent). "
        "برای آماده‌سازی صریح مجدد از --reset-demo استفاده کنید."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset-demo",
            action="store_true",
            help=(
                "حذف صریح فقط داده‌هایی که همین دستور در اجرای قبلی ساخته است "
                "(بر اساس manifest) و ساخت مجدد آن‌ها با زمان‌های تازه."
            ),
        )
        parser.add_argument(
            "--password",
            default=None,
            help=(
                "رمز حساب‌های دمو که در این اجرا ساخته می‌شوند. "
                "اگر داده نشود از DEMO_PASSWORD یا رمز نمونه پیش‌فرض استفاده می‌شود."
            ),
        )

    # ------------------------------------------------------------------
    # Manifest tracking: only objects created by this command are tracked.
    # The manifest lives under MEDIA_ROOT (ignored by git), never in source.
    # ------------------------------------------------------------------
    def _manifest_path(self) -> Path:
        return Path(settings.MEDIA_ROOT) / "demo" / "seed_manifest.json"

    def _database_identity(self) -> dict:
        """Identify the database this manifest belongs to.

        MEDIA_ROOT is shared by every database that uses this checkout.  Without
        this identity a manifest from a test/demo database could be reused to
        reset another database whose rows merely happen to have the same PKs
        and values.
        """
        return {
            "vendor": connection.vendor,
            "name": str(connection.settings_dict.get("NAME", "")),
        }

    def _empty_manifest(self) -> dict:
        return {
            "version": MANIFEST_VERSION,
            "database": self._database_identity(),
            "created_at": timezone.now().isoformat(),
            "last_updated": None,
            "users": [],
            "categories": [],
            "products": [],
            "auctions": [],
            "bids": [],
            "orders": [],
        }

    def _load_manifest(self) -> dict | None:
        path = self._manifest_path()
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise CommandError(
                f"فایل manifest داده‌های دمو قابل خواندن نیست: {path}"
            ) from exc
        if not isinstance(data, dict):
            raise CommandError(
                f"ساختار manifest داده‌های دمو معتبر نیست: {path}"
            )
        if data.get("version") != MANIFEST_VERSION:
            raise CommandError(
                "نسخه manifest داده‌های دمو پشتیبانی نمی‌شود؛ برای جلوگیری از حذف "
                f"داده نامرتبط، عملیات متوقف شد. فایل تولیدشده را بررسی کنید: {path}"
            )
        manifest_database = data.get("database")
        if manifest_database != self._database_identity():
            raise CommandError(
                "manifest داده‌های دمو به یک دیتابیس دیگر تعلق دارد؛ برای جلوگیری از "
                "حذف ناامن داده، عملیات متوقف شد. "
                f"دیتابیس manifest: {manifest_database!r} — دیتابیس فعلی: "
                f"{self._database_identity()!r}. "
                "این فایل تولیدشده و git-ignored است؛ اگر دیتابیس فعلی مستقل و "
                "مخصوص دمو است، ابتدا این فایل را به مسیر دیگری منتقل کنید."
            )
        for key in ("users", "categories", "products", "auctions", "bids", "orders"):
            data.setdefault(key, [])
        return data

    def _save_manifest(self, manifest: dict) -> None:
        path = self._manifest_path()
        path.parent.mkdir(parents=True, exist_ok=True)
        manifest["last_updated"] = timezone.now().isoformat()
        temporary = path.with_suffix(".tmp")
        temporary.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        os.replace(temporary, path)

    def _track(self, manifest: dict, key: str, entry: dict) -> None:
        if not any(item.get("pk") == entry["pk"] for item in manifest[key]):
            manifest[key].append(entry)

    def _track_user(self, manifest: dict, user) -> None:
        self._track(
            manifest,
            "users",
            {"pk": user.pk, "username": user.username, "email": user.email or ""},
        )

    def _track_category(self, manifest: dict, category: Category) -> None:
        self._track(manifest, "categories", {"pk": category.pk, "slug": category.slug})

    def _track_product(self, manifest: dict, product: Product) -> None:
        self._track(
            manifest,
            "products",
            {
                "pk": product.pk,
                "seller_id": product.seller_id,
                "title": product.title,
                "sale_type": product.sale_type,
                "price": str(product.price),
            },
        )

    def _track_auction(self, manifest: dict, auction: Auction) -> None:
        self._track(
            manifest,
            "auctions",
            {"pk": auction.pk, "product_id": auction.product_id},
        )

    def _track_bid(self, manifest: dict, bid: Bid) -> None:
        self._track(
            manifest,
            "bids",
            {
                "pk": bid.pk,
                "auction_id": bid.auction_id,
                "bidder_id": bid.bidder_id,
                "amount": str(bid.amount),
            },
        )

    def _track_order(self, manifest: dict, order: Order | None) -> None:
        if order is None:
            return
        self._track(
            manifest,
            "orders",
            {
                "pk": order.pk,
                "product_id": order.product_id,
                "buyer_id": order.buyer_id,
                "amount": str(order.amount),
            },
        )

    # ------------------------------------------------------------------
    # Reset (explicit only)
    # ------------------------------------------------------------------
    def _verify_entries(self, entries: list[dict], model, check) -> set[int]:
        """Return existing tracked PKs, aborting if a PK now points to other data.

        This protects against an old manifest being used after the database was
        recreated and primary keys were reused by unrelated rows.
        """
        verified = set()
        for entry in entries:
            obj = model.objects.filter(pk=entry.get("pk")).first()
            if obj is None:
                continue
            if not check(obj, entry):
                raise CommandError(
                    "فایل manifest داده‌های دمو با دیتابیس هم‌خوانی ندارد. "
                    "برای جلوگیری از حذف داده نامرتبط، عملیات reset متوقف شد."
                )
            verified.add(obj.pk)
        return verified

    def _reset_demo(self, manifest: dict) -> None:
        User = get_user_model()

        user_ids = self._verify_entries(
            manifest["users"],
            User,
            lambda obj, entry: obj.username == entry.get("username")
            and (obj.email or "") == entry.get("email", ""),
        )
        category_ids = self._verify_entries(
            manifest["categories"],
            Category,
            lambda obj, entry: obj.slug == entry.get("slug"),
        )
        product_ids = self._verify_entries(
            manifest["products"],
            Product,
            lambda obj, entry: obj.seller_id == entry.get("seller_id")
            and obj.title == entry.get("title")
            and obj.sale_type == entry.get("sale_type")
            and str(obj.price) == entry.get("price"),
        )
        auction_ids = self._verify_entries(
            manifest["auctions"],
            Auction,
            lambda obj, entry: obj.product_id == entry.get("product_id"),
        )
        bid_ids = self._verify_entries(
            manifest["bids"],
            Bid,
            lambda obj, entry: obj.auction_id == entry.get("auction_id")
            and obj.bidder_id == entry.get("bidder_id")
            and str(obj.amount) == entry.get("amount"),
        )
        order_ids = self._verify_entries(
            manifest["orders"],
            Order,
            lambda obj, entry: obj.product_id == entry.get("product_id")
            and obj.buyer_id == entry.get("buyer_id")
            and str(obj.amount) == entry.get("amount"),
        )

        if Auction.objects.filter(product_id__in=product_ids).exclude(pk__in=auction_ids).exists():
            raise CommandError(
                "روی یکی از کالاهای دمو مزایده‌ای ثبت شده که توسط این دستور ساخته نشده است. "
                "برای جلوگیری از حذف مزایده یا پیشنهادهای کاربر، reset متوقف شد. "
                "برای ارائه تازه از یک دیتابیس مستقل دمو استفاده کنید."
            )
        if Order.objects.filter(product_id__in=product_ids).exclude(pk__in=order_ids).exists():
            raise CommandError(
                "روی یکی از کالاهای دمو سفارشی ثبت شده که توسط این دستور ساخته نشده است. "
                "برای جلوگیری از حذف سفارش کاربر، reset متوقف شد. "
                "برای ارائه تازه از یک دیتابیس مستقل دمو استفاده کنید."
            )
        if Bid.objects.filter(auction_id__in=auction_ids).exclude(pk__in=bid_ids).exists():
            raise CommandError(
                "روی یکی از مزایده‌های دمو پیشنهادی ثبت شده که توسط این دستور ساخته نشده است. "
                "برای جلوگیری از حذف پیشنهاد کاربر، reset متوقف شد. "
                "برای ارائه تازه از یک دیتابیس مستقل دمو استفاده کنید."
            )

        try:
            with transaction.atomic():
                if order_ids:
                    Order.objects.filter(pk__in=order_ids).delete()
                if bid_ids:
                    Bid.objects.filter(pk__in=bid_ids).delete()
                if auction_ids:
                    Auction.objects.filter(pk__in=auction_ids).delete()
                if product_ids:
                    Product.objects.filter(pk__in=product_ids).delete()

                # A category is removed only when no non-demo product uses it.
                for category in Category.objects.filter(pk__in=category_ids):
                    if not category.products.exists():
                        category.delete()

                # A demo account is removed only when it owns nothing else.
                for user in User.objects.filter(pk__in=user_ids):
                    if (
                        not user.products.exists()
                        and not user.orders.exists()
                        and not user.bids.exists()
                    ):
                        user.delete()
        except ProtectedError as exc:
            raise CommandError(
                "حذف داده‌های دمو به دلیل وجود رکورد وابسته انجام نشد؛ هیچ تغییری ذخیره نشد. "
                "برای ارائه تازه از یک دیتابیس مستقل دمو استفاده کنید."
            ) from exc

    # ------------------------------------------------------------------
    # Seed
    # ------------------------------------------------------------------
    def _get_or_create_user(
        self,
        *,
        manifest: dict,
        password: str,
        username: str,
        email: str,
        first_name: str,
        last_name: str,
        phone_number: str | None,
    ):
        User = get_user_model()
        user = User.objects.filter(username=username).first()
        if user is not None:
            if (user.email or "").lower() != email.lower():
                raise CommandError(
                    f"حساب «{username}» از قبل با ایمیل دیگری وجود دارد. "
                    "برای جلوگیری از اتصال داده‌های دمو به یک حساب واقعی، عملیات متوقف شد. "
                    "دیتابیس مستقل دمو یا نام کاربری دموی دیگری استفاده کنید."
                )
            return user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
        )
        self._track_user(manifest, user)
        return user

    def _get_or_create_product(self, *, manifest: dict, seller, title: str, **defaults):
        product = Product.objects.filter(seller=seller, title=title).first()
        if product is not None:
            expected_sale_type = defaults.get("sale_type")
            if expected_sale_type is not None and product.sale_type != expected_sale_type:
                raise CommandError(
                    f"کالای «{title}» از قبل با نوع فروش دیگری وجود دارد. "
                    "برای جلوگیری از یک سناریوی دمو ناسازگار، عملیات متوقف شد. "
                    "دیتابیس مستقل دمو یا عنوان/داده دموی دیگری استفاده کنید."
                )
            return product, False
        product = Product(seller=seller, title=title, **defaults)
        product.full_clean()
        product.save()
        self._track_product(manifest, product)
        return product, True

    def _seed(self, manifest: dict, *, password: str) -> None:
        now = timezone.now()

        seller = self._get_or_create_user(
            manifest=manifest,
            password=password,
            username="seller_ali",
            email="ali@demo.local",
            first_name="علی",
            last_name="فروشنده",
            phone_number="09121110001",
        )
        buyer_sara = self._get_or_create_user(
            manifest=manifest,
            password=password,
            username="buyer_sara",
            email="sara@demo.local",
            first_name="سارا",
            last_name="خریدار",
            phone_number="09121110002",
        )
        buyer_reza = self._get_or_create_user(
            manifest=manifest,
            password=password,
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
            category, created = Category.objects.get_or_create(
                slug=slug, defaults={"name": name}
            )
            if not created and category.name != name:
                raise CommandError(
                    f"دسته‌بندی با slug «{slug}» از قبل با نام دیگری وجود دارد. "
                    "برای جلوگیری از اتصال کالاهای دمو به یک دسته واقعی، عملیات متوقف شد. "
                    "دیتابیس مستقل دمو یا دسته‌بندی دموی دیگری استفاده کنید."
                )
            if created:
                self._track_category(manifest, category)
            categories[slug] = category

        # 1. DIRECT available
        self._get_or_create_product(
            manifest=manifest,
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
            manifest=manifest,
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
            manifest=manifest,
            seller=seller,
            title="هدفون بی‌سیم حرفه‌ای",
            category=categories["electronics"],
            description="هدفون استودیویی فروخته‌شده در دمو خرید مستقیم.",
            price=Decimal("4800000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        if created_sold:
            order = create_direct_purchase_order(
                product_id=sold_direct.pk, buyer=buyer_sara
            )
            self._track_order(manifest, order)

        # 4. AUCTION NOT_STARTED
        not_started, created_ns = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="دوربین عکاسی آنالوگ کلاسیک",
            category=categories["collectibles"],
            description="مزایده شروع‌نشده برای تست محدودیت پیش از آغاز بازه.",
            price=Decimal("5500000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ns:
            auction = Auction.objects.create(
                product=not_started,
                start_at=now + timedelta(days=1),
                end_at=now + timedelta(days=4),
            )
            self._track_auction(manifest, auction)

        # 5. AUCTION ACTIVE with 0 bids
        active_empty, created_ae = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="ساعت مچی کلکسیونی قدیمی",
            category=categories["collectibles"],
            description="مزایده فعال بدون پیشنهاد؛ اولین پیشنهاد می‌تواند برابر قیمت پایه باشد.",
            price=Decimal("7000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ae:
            auction = Auction.objects.create(
                product=active_empty,
                start_at=now - timedelta(hours=2),
                end_at=now + timedelta(days=3),
            )
            self._track_auction(manifest, auction)

        # 6. AUCTION ACTIVE with incremental bids
        active_bids, created_ab = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="کنسول بازی نسل جدید",
            category=categories["electronics"],
            description="مزایده فعال دارای دو پیشنهاد ثبت‌شده.",
            price=Decimal("18000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ab:
            auction = Auction.objects.create(
                product=active_bids,
                start_at=now - timedelta(hours=5),
                end_at=now + timedelta(days=2),
            )
            self._track_auction(manifest, auction)
            first_bid = place_bid(
                auction_id=auction.pk, bidder=buyer_sara, amount=Decimal("18000000.00")
            )
            self._track_bid(manifest, first_bid)
            second_bid = place_bid(
                auction_id=auction.pk, bidder=buyer_reza, amount=Decimal("19500000.00")
            )
            self._track_bid(manifest, second_bid)

        # 7. AUCTION ENDED_PENDING (due, unfinalized, has bids)
        ended_pending, created_ep = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="تابلو نقاشی رنگ روغن",
            category=categories["books-art"],
            description="مزایده سررسیدشده؛ با دکمه نهایی‌سازی در صفحه کالا نتیجه‌اش ثبت می‌شود.",
            price=Decimal("2500000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_ep:
            auction = Auction.objects.create(
                product=ended_pending,
                start_at=now - timedelta(days=3),
                end_at=now - timedelta(hours=1),
            )
            self._track_auction(manifest, auction)
            first_bid = Bid.objects.create(
                auction=auction, bidder=buyer_sara, amount=Decimal("2600000.00")
            )
            self._track_bid(manifest, first_bid)
            second_bid = Bid.objects.create(
                auction=auction, bidder=buyer_reza, amount=Decimal("3100000.00")
            )
            self._track_bid(manifest, second_bid)

        # 8. AUCTION FINISHED_WITH_WINNER
        finished_win, created_fw = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="دوچرخه کوهستان حرفه‌ای",
            category=categories["collectibles"],
            description="مزایده پایان‌یافته با برنده و سفارش ثبت‌شده.",
            price=Decimal("12000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_fw:
            auction = Auction.objects.create(
                product=finished_win,
                start_at=now - timedelta(days=4),
                end_at=now - timedelta(days=1),
            )
            self._track_auction(manifest, auction)
            winning_bid = Bid.objects.create(
                auction=auction, bidder=buyer_sara, amount=Decimal("13500000.00")
            )
            self._track_bid(manifest, winning_bid)
            _, order = finalize_auction(auction_id=auction.pk)
            self._track_order(manifest, order)

        # 9. AUCTION FINISHED_NO_WINNER
        finished_empty, created_fe = self._get_or_create_product(
            manifest=manifest,
            seller=seller,
            title="مجموعه کتاب خطی نفیس",
            category=categories["books-art"],
            description="مزایده پایان‌یافته بدون هیچ پیشنهادی (بدون سفارش).",
            price=Decimal("4000000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        if created_fe:
            auction = Auction.objects.create(
                product=finished_empty,
                start_at=now - timedelta(days=5),
                end_at=now - timedelta(days=2),
            )
            self._track_auction(manifest, auction)
            _, order = finalize_auction(auction_id=auction.pk)
            self._track_order(manifest, order)

    def handle(self, *args, **options):
        password = options.get("password") or os.getenv("DEMO_PASSWORD") or DEFAULT_DEMO_PASSWORD
        manifest = self._load_manifest()
        reset_requested = bool(options.get("reset_demo"))

        if reset_requested and manifest is None:
            raise CommandError(
                "هیچ manifest معتبری از داده‌های دمو پیدا نشد؛ برای جلوگیری از حذف "
                "داده نامرتبط، reset انجام نشد. برای ارائه تازه از یک دیتابیس مستقل دمو "
                "استفاده کنید یا ابتدا seed_demo_data را یک بار اجرا کنید."
            )

        if reset_requested:
            self.stdout.write(
                self.style.WARNING(
                    "بازنشانی صریح داده‌های دمو آغاز شد؛ فقط رکوردهای ثبت‌شده در manifest حذف می‌شوند."
                )
            )

        with transaction.atomic():
            if reset_requested:
                self._reset_demo(manifest)
                manifest = self._empty_manifest()
            elif manifest is None:
                manifest = self._empty_manifest()

            self._seed(manifest, password=password)

        self._save_manifest(manifest)
        self.stdout.write(
            self.style.SUCCESS(
                "داده‌های تستی دمو با موفقیت آماده شدند.\n"
                "کاربران دمو:\n"
                "  - فروشنده: ali@demo.local (seller_ali)\n"
                "  - خریدار ۱: sara@demo.local (buyer_sara)\n"
                "  - خریدار ۲: reza@demo.local (buyer_reza)\n"
                "رمز حساب‌های تازه‌ساخته‌شده از --password یا DEMO_PASSWORD خوانده می‌شود؛ "
                "رمز پیش‌فرض نمونه فقط برای محیط دمو است و در راهنمای دمو آمده است."
            )
        )
