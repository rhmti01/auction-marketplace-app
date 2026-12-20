import io
import json
import tempfile
from datetime import timedelta
from decimal import Decimal
from unittest.mock import patch

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import DatabaseError, IntegrityError, connection, transaction
from django.db.models.deletion import ProtectedError
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.auctions.models import Auction, Bid
from apps.catalog.admin import CategoryAdmin
from apps.catalog.models import Category, Product
from apps.orders.models import Order

User = get_user_model()


class CatalogModelConstraintTests(TestCase):
    """Database constraint and relationship tests for ``Category`` and ``Product``."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            username="catalog_seller",
            email="catalog_seller@example.com",
            password="StrongPassword123!",
        )
        cls.other_seller = User.objects.create_user(
            username="catalog_other_seller",
            email="catalog_other_seller@example.com",
            password="StrongPassword123!",
        )
        cls.category = Category.objects.create(
            name="Electronics",
            slug="electronics",
        )

    def _create_product(self, **overrides):
        defaults = {
            "seller": self.seller,
            "category": self.category,
            "title": "Vintage Camera",
            "description": "Well-preserved film camera.",
            "price": Decimal("250.00"),
            "sale_type": Product.SaleType.DIRECT,
        }
        defaults.update(overrides)
        return Product.objects.create(**defaults)

    def _build_unsaved_product(self, **overrides):
        defaults = {
            "seller": self.seller,
            "category": self.category,
            "title": "Candidate Product",
            "description": "Candidate description.",
            "price": Decimal("100.00"),
            "sale_type": Product.SaleType.DIRECT,
        }
        defaults.update(overrides)
        return Product(**defaults)

    def test_valid_category_and_product_creation(self):
        unicode_category = Category.objects.create(
            name="کتابهای نایاب",
            slug="کتاب-های-نایاب",
        )
        unicode_category.full_clean()
        self.assertEqual(str(unicode_category), "کتابهای نایاب")

        direct_product = self._create_product(
            category=unicode_category,
            price=Decimal("0.01"),
        )
        direct_product.full_clean()
        self.assertEqual(direct_product.sale_type, Product.SaleType.DIRECT)
        self.assertTrue(direct_product.is_available)
        self.assertIsNotNone(direct_product.created_at)
        self.assertIsNotNone(direct_product.updated_at)
        self.assertEqual(
            str(direct_product),
            f"{direct_product.title} ({direct_product.get_sale_type_display()})",
        )

        auction_product = self._create_product(
            title="Antique Watch",
            category=None,
            price=Decimal("1250000.50"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction_product.full_clean()
        self.assertIsNone(auction_product.category)
        self.assertEqual(auction_product.sale_type, Product.SaleType.AUCTION)

    def test_category_slug_uniqueness_and_required_fields(self):
        same_name_distinct_slug = Category.objects.create(
            name=self.category.name,
            slug="electronics-secondary",
        )
        same_name_distinct_slug.full_clean()

        duplicate_category = Category(
            name="Other Electronics",
            slug=self.category.slug,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_category.full_clean()
        self.assertIn("slug", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Category.objects.create(
                name="Other Electronics",
                slug=self.category.slug,
            )

        for field_name in ("name", "slug"):
            with self.subTest(blank_field=field_name):
                data = {"name": "Books", "slug": "books"}
                data[field_name] = ""
                with self.assertRaises(ValidationError) as ctx:
                    Category(**data).full_clean()
                self.assertIn(field_name, ctx.exception.message_dict)

            with self.subTest(null_field=field_name):
                data = {"name": "Books", "slug": "books-null"}
                data[field_name] = None
                with self.assertRaises(IntegrityError), transaction.atomic():
                    Category.objects.create(**data)

    def test_positive_product_price_enforced(self):
        for invalid_price in (Decimal("0.00"), Decimal("-0.01"), Decimal("-150.00")):
            with self.subTest(invalid_price=invalid_price):
                candidate = self._build_unsaved_product(price=invalid_price)
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("price", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    self._create_product(price=invalid_price)

        product = self._create_product(price=Decimal("50.00"))
        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.filter(pk=product.pk).update(price=Decimal("0.00"))

    def test_valid_product_sale_type_enforced(self):
        for invalid_sale_type in ("INVALID", "RENT", ""):
            with self.subTest(invalid_sale_type=invalid_sale_type):
                candidate = self._build_unsaved_product(sale_type=invalid_sale_type)
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("sale_type", ctx.exception.message_dict)

                with self.assertRaises(IntegrityError), transaction.atomic():
                    self._create_product(sale_type=invalid_sale_type)

    def test_product_required_fields_enforced(self):
        for blank_field in ("title", "description"):
            with self.subTest(blank_field=blank_field):
                candidate = self._build_unsaved_product(**{blank_field: ""})
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn(blank_field, ctx.exception.message_dict)

        null_cases = [
            ("seller", None),
            ("title", None),
            ("description", None),
            ("price", None),
            ("sale_type", None),
            ("is_available", None),
        ]
        for field_name, value in null_cases:
            with self.subTest(null_field=field_name):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    self._create_product(**{field_name: value})

    def test_seller_and_category_relationships_and_deletion_rules(self):
        category = Category.objects.create(name="Art", slug="art")
        product = self._create_product(category=category, title="Oil Painting")
        other_product = self._create_product(
            seller=self.other_seller,
            category=category,
            title="Bronze Sculpture",
        )

        self.assertIn(product, self.seller.products.all())
        self.assertNotIn(other_product, self.seller.products.all())
        self.assertIn(other_product, self.other_seller.products.all())
        self.assertCountEqual(category.products.all(), [product, other_product])

        # Deleting a seller with products is blocked by PROTECT.
        with self.assertRaises(ProtectedError), transaction.atomic():
            self.seller.delete()
        self.assertTrue(Product.objects.filter(pk=product.pk).exists())

        # Deleting a category sets product.category to NULL via SET_NULL.
        category.delete()
        product.refresh_from_db()
        self.assertIsNone(product.category)

    def test_deferred_foreign_keys_reject_missing_seller_and_category(self):
        temp_seller = User.objects.create_user(
            username="temp_deleted_seller",
            email="temp_deleted_seller@example.com",
            password="StrongPassword123!",
        )
        missing_seller_id = temp_seller.pk
        temp_seller.delete()

        temp_category = Category.objects.create(
            name="Temp Category",
            slug="temp-category",
        )
        missing_category_id = temp_category.pk
        temp_category.delete()

        # PostgreSQL FKs are DEFERRABLE INITIALLY DEFERRED; check_constraints()
        # triggers immediate validation inside the savepoint block.
        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.create(
                seller_id=missing_seller_id,
                category=self.category,
                title="Orphan Seller Product",
                description="Should fail deferred FK check.",
                price=Decimal("25.00"),
            )
            connection.check_constraints()

        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.create(
                seller=self.seller,
                category_id=missing_category_id,
                title="Orphan Category Product",
                description="Should fail deferred FK check.",
                price=Decimal("25.00"),
            )
            connection.check_constraints()


class CategoryAdminTests(TestCase):
    """Django Admin CRUD permission and SET_NULL preservation tests (AC-24, BR-10)."""

    @classmethod
    def setUpTestData(cls):
        cls.staff_admin = User.objects.create_superuser(
            email="cat.admin@example.com",
            phone_number="09120001001",
            first_name="Cat",
            last_name="Admin",
            password="StrongPassword!94",
        )
        cls.non_staff_user = User.objects.create_user(
            email="cat.buyer@example.com",
            phone_number="09120001002",
            first_name="Regular",
            last_name="User",
            password="StrongPassword!94",
        )
        cls.category = Category.objects.create(name="Collectibles", slug="collectibles")
        cls.product = Product.objects.create(
            seller=cls.staff_admin,
            category=cls.category,
            title="Vintage Coin",
            description="Rare coin",
            price=Decimal("500.00"),
            sale_type=Product.SaleType.DIRECT,
        )

    def test_category_admin_is_registered_and_configured(self):
        registered = admin.site._registry[Category]
        self.assertIsInstance(registered, CategoryAdmin)
        self.assertEqual(registered.list_display, ["name", "slug"])
        self.assertIn("name", registered.search_fields)
        self.assertIn("slug", registered.search_fields)
        self.assertEqual(registered.ordering, ["name"])

    def test_non_staff_user_is_blocked_from_category_admin(self):
        self.client.force_login(self.non_staff_user)
        urls = [
            reverse("admin:catalog_category_changelist"),
            reverse("admin:catalog_category_add"),
            reverse("admin:catalog_category_change", args=[self.category.pk]),
            reverse("admin:catalog_category_delete", args=[self.category.pk]),
        ]
        for url in urls:
            with self.subTest(url=url):
                res = self.client.get(url)
                self.assertEqual(res.status_code, 302)

    def test_staff_admin_crud_and_delete_preserves_product_set_null(self):
        self.client.force_login(self.staff_admin)

        changelist_url = reverse("admin:catalog_category_changelist")
        add_url = reverse("admin:catalog_category_add")

        list_res = self.client.get(changelist_url)
        self.assertEqual(list_res.status_code, 200)
        self.assertContains(list_res, "Collectibles")

        add_res = self.client.post(
            add_url,
            data={"name": "Antiques", "slug": "antiques"},
        )
        self.assertEqual(add_res.status_code, 302)
        created = Category.objects.get(slug="antiques")

        change_url = reverse("admin:catalog_category_change", args=[created.pk])
        change_res = self.client.post(
            change_url,
            data={"name": "Antiques Updated", "slug": "antiques-updated"},
        )
        self.assertEqual(change_res.status_code, 302)
        created.refresh_from_db()
        self.assertEqual(created.name, "Antiques Updated")

        delete_url = reverse("admin:catalog_category_delete", args=[self.category.pk])
        delete_res = self.client.post(delete_url, data={"post": "yes"})
        self.assertEqual(delete_res.status_code, 302)
        self.assertFalse(Category.objects.filter(pk=self.category.pk).exists())

        self.product.refresh_from_db()
        self.assertIsNone(self.product.category)


class ProductCreateApiTests(TestCase):
    """OP-CAT-03 (POST /api/v1/products/) tests with CSRF, multipart, and BR-22."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            email="seller.cat@example.com",
            phone_number="09120001101",
            first_name="Seller",
            last_name="One",
            password="StrongPassword!94",
        )
        cls.other_user = User.objects.create_user(
            email="other.cat@example.com",
            phone_number="09120001102",
            first_name="Other",
            last_name="User",
            password="StrongPassword!94",
        )
        cls.category = Category.objects.create(name="Electronics", slug="electronics-api")
        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.products_url = reverse("catalog:product_list_create")

    def setUp(self):
        super().setUp()
        self._tmp_media = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp_media.cleanup)
        self._media_override = override_settings(MEDIA_ROOT=self._tmp_media.name)
        self._media_override.enable()
        self.addCleanup(self._media_override.disable)

        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _login_seller(self):
        res = self.client.post(
            self.login_url,
            data=json.dumps(
                {"identifier": "seller.cat@example.com", "password": "StrongPassword!94"}
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _make_test_image(self, fmt="PNG", filename="test.png", content_type="image/png"):
        buf = io.BytesIO()
        Image.new("RGB", (10, 10), color="red").save(buf, format=fmt)
        return SimpleUploadedFile(filename, buf.getvalue(), content_type=content_type)

    def test_guest_and_csrf_enforcement(self):
        guest_res = self.client.post(
            self.products_url,
            data=json.dumps(
                {
                    "title": "Phone",
                    "description": "Nice phone",
                    "price": 100000,
                    "sale_type": "DIRECT",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(guest_res.status_code, 401)
        self.assertEqual(guest_res.json()["error"]["code"], "AUTH_REQUIRED")

        self._login_seller()
        no_csrf = self.client.post(
            self.products_url,
            data=json.dumps({}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

    def test_create_direct_product_json_with_and_without_category(self):
        self._login_seller()

        res_with_cat = self.client.post(
            self.products_url,
            data=json.dumps(
                {
                    "title": "  Mechanical Keyboard  ",
                    "description": "  Tactile switches  ",
                    "price": 2500000,
                    "sale_type": "DIRECT",
                    "category": self.category.id,
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_with_cat.status_code, 201)
        body = res_with_cat.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        data = body["data"]
        self.assertEqual(data["title"], "Mechanical Keyboard")
        self.assertEqual(data["price"], 2500000)
        self.assertEqual(data["sale_type"], "DIRECT")
        self.assertTrue(data["is_available"])
        self.assertIsNone(data["image_url"])
        self.assertEqual(data["category"]["id"], self.category.id)
        self.assertEqual(
            data["seller"],
            {"id": self.seller.id, "first_name": "Seller", "last_name": "One"},
        )
        for forbidden in ("email", "phone_number", "username"):
            self.assertNotIn(forbidden, data["seller"])

        res_no_cat = self.client.post(
            self.products_url,
            data=json.dumps(
                {
                    "title": "Uncategorized Item",
                    "description": "No category",
                    "price": 50000,
                    "sale_type": "DIRECT",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_no_cat.status_code, 201)
        self.assertIsNone(res_no_cat.json()["data"]["category"])

    def test_create_direct_product_multipart_with_valid_image(self):
        self._login_seller()
        image = self._make_test_image(fmt="JPEG", filename="item.jpg", content_type="image/jpeg")

        res = self.client.post(
            self.products_url,
            data={
                "title": "Camera",
                "description": "DSLR camera",
                "price": "12000000",
                "sale_type": "DIRECT",
                "category": str(self.category.id),
                "image": image,
            },
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 201)
        data = res.json()["data"]
        self.assertIsNotNone(data["image_url"])
        self.assertIn("/media/products/", data["image_url"])

    def test_rejects_auction_fake_seller_invalid_price_and_invalid_image(self):
        self._login_seller()
        initial_count = Product.objects.count()

        json_cases = [
            (
                "orphan_auction_br22",
                {
                    "title": "Auction Item",
                    "description": "Should be blocked",
                    "price": 100000,
                    "sale_type": "AUCTION",
                },
                "sale_type",
            ),
            (
                "fake_seller_br03",
                {
                    "title": "Spoofed Seller",
                    "description": "Should be blocked",
                    "price": 100000,
                    "sale_type": "DIRECT",
                    "seller": self.other_user.id,
                },
                "__all__",
            ),
            (
                "zero_price",
                {
                    "title": "Free Item",
                    "description": "Invalid price",
                    "price": 0,
                    "sale_type": "DIRECT",
                },
                "price",
            ),
            (
                "decimal_price",
                {
                    "title": "Decimal Item",
                    "description": "Invalid decimal price",
                    "price": 100.5,
                    "sale_type": "DIRECT",
                },
                "price",
            ),
        ]

        for label, payload, expected_field in json_cases:
            with self.subTest(case=label):
                res = self.client.post(
                    self.products_url,
                    data=json.dumps(payload),
                    content_type="application/json",
                    HTTP_X_CSRFTOKEN=self.csrf_token,
                )
                self.assertEqual(res.status_code, 400)
                body = res.json()
                self.assertEqual(body["error"]["code"], "FIELD_INVALID")
                self.assertIn(expected_field, body["field_errors"])

        # Invalid image format
        bad_file = SimpleUploadedFile("bad.txt", b"not-an-image", content_type="text/plain")
        bad_img_res = self.client.post(
            self.products_url,
            data={
                "title": "Bad Image",
                "description": "Invalid file",
                "price": "100000",
                "sale_type": "DIRECT",
                "image": bad_file,
            },
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(bad_img_res.status_code, 400)
        self.assertIn("image", bad_img_res.json()["field_errors"])

        # Oversized image (> 5MB)
        oversized = SimpleUploadedFile(
            "big.png",
            b"0" * (5 * 1024 * 1024 + 1),
            content_type="image/png",
        )
        big_img_res = self.client.post(
            self.products_url,
            data={
                "title": "Big Image",
                "description": "Too large",
                "price": "100000",
                "sale_type": "DIRECT",
                "image": oversized,
            },
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(big_img_res.status_code, 400)
        self.assertIn("image", big_img_res.json()["field_errors"])

        self.assertEqual(Product.objects.count(), initial_count)


class CategoryApiTests(TestCase):
    """OP-CAT-01 (GET /api/v1/categories/) public read-only endpoint tests."""

    @classmethod
    def setUpTestData(cls):
        cls.cat_b = Category.objects.create(name="Books", slug="books")
        cls.cat_a = Category.objects.create(name="Art", slug="art")
        cls.cat_c = Category.objects.create(name="Electronics", slug="electronics")
        cls.url = reverse("catalog:category_list")

    def test_public_get_returns_categories_ordered_by_name(self):
        res = self.client.get(self.url)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res.json(),
            {
                "data": [
                    {"id": self.cat_a.id, "name": "Art", "slug": "art"},
                    {"id": self.cat_b.id, "name": "Books", "slug": "books"},
                    {"id": self.cat_c.id, "name": "Electronics", "slug": "electronics"},
                ],
                "meta": None,
                "error": None,
            },
        )

    def test_empty_categories_returns_empty_list(self):
        Category.objects.all().delete()
        res = self.client.get(self.url)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json(), {"data": [], "meta": None, "error": None})

    def test_non_get_methods_are_rejected(self):
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.get(reverse("accounts:csrf"))
        token = csrf_client.cookies["csrftoken"].value

        for method in ("post", "patch", "delete"):
            with self.subTest(method=method):
                res = getattr(csrf_client, method)(self.url, HTTP_X_CSRFTOKEN=token)
                self.assertEqual(res.status_code, 405)

    def test_database_error_returns_500_database_failure(self):
        with patch.object(Category.objects, "order_by", side_effect=DatabaseError("db down")):
            res = self.client.get(self.url)
        self.assertEqual(res.status_code, 500)
        self.assertEqual(
            res.json(),
            {
                "data": None,
                "error": {
                    "code": "DATABASE_FAILURE",
                    "message": "An unexpected server error occurred. Please try again.",
                },
                "field_errors": {},
            },
        )


class SellerProductsAndUpdateApiTests(TestCase):
    """OP-CAT-04 (GET /api/v1/products/mine/) & OP-CAT-06 (PATCH /api/v1/products/<id>/)."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            email="owner.pb07@example.com",
            phone_number="09120001201",
            first_name="Owner",
            last_name="Seller",
            password="StrongPassword!94",
        )
        cls.other_user = User.objects.create_user(
            email="other.pb07@example.com",
            phone_number="09120001202",
            first_name="Other",
            last_name="User",
            password="StrongPassword!94",
        )
        cls.category = Category.objects.create(name="Art", slug="art-pb07")
        cls.other_category = Category.objects.create(name="Books", slug="books-pb07")

        cls.owned_direct = Product.objects.create(
            seller=cls.seller,
            category=cls.category,
            title="Direct Painting",
            description="Oil on canvas",
            price=Decimal("500000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        cls.owned_unavailable = Product.objects.create(
            seller=cls.seller,
            category=None,
            title="Sold Sketch",
            description="Already ordered",
            price=Decimal("200000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=False,
        )
        Order.objects.create(
            product=cls.owned_unavailable,
            buyer=cls.other_user,
            order_type=Order.OrderType.DIRECT,
            amount=Decimal("200000.00"),
        )

        cls.other_product = Product.objects.create(
            seller=cls.other_user,
            category=cls.category,
            title="Other Seller Item",
            description="Belongs to other user",
            price=Decimal("300000.00"),
            sale_type=Product.SaleType.DIRECT,
        )

        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.mine_url = reverse("catalog:seller_products")

    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _login(self, email):
        res = self.client.post(
            self.login_url,
            data=json.dumps({"identifier": email, "password": "StrongPassword!94"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def test_mine_requires_auth_and_returns_only_owned_products_paginated(self):
        guest_res = self.client.get(self.mine_url)
        self.assertEqual(guest_res.status_code, 401)
        self.assertEqual(guest_res.json()["error"]["code"], "AUTH_REQUIRED")

        self._login("owner.pb07@example.com")
        res = self.client.get(f"{self.mine_url}?page=1&page_size=1")
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertEqual(
            body["meta"],
            {"page": 1, "page_size": 1, "total_items": 2, "total_pages": 2},
        )
        self.assertEqual(len(body["data"]), 1)
        self.assertEqual(body["data"][0]["id"], self.owned_unavailable.id)
        self.assertTrue(body["data"][0]["edit_locks"]["price_locked"])
        self.assertTrue(body["data"][0]["edit_locks"]["sale_type_locked"])

        res_all = self.client.get(self.mine_url)
        returned_ids = {item["id"] for item in res_all.json()["data"]}
        self.assertEqual(returned_ids, {self.owned_direct.id, self.owned_unavailable.id})
        self.assertNotIn(self.other_product.id, returned_ids)

        bad_page = self.client.get(f"{self.mine_url}?page=0")
        self.assertEqual(bad_page.status_code, 400)
        self.assertEqual(bad_page.json()["error"]["code"], "FIELD_INVALID")

    def test_update_enforces_ownership_csrf_not_found_and_no_delete(self):
        url = reverse("catalog:product_detail_update", args=[self.owned_direct.id])

        guest_res = self.client.patch(
            url,
            data=json.dumps({"title": "Hack"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(guest_res.status_code, 401)

        self._login("other.pb07@example.com")
        no_csrf = self.client.patch(
            url,
            data=json.dumps({"title": "Hack"}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

        non_owner = self.client.patch(
            url,
            data=json.dumps({"title": "Hack"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(non_owner.status_code, 403)
        self.assertEqual(non_owner.json()["error"]["code"], "PERMISSION_DENIED")
        self.owned_direct.refresh_from_db()
        self.assertEqual(self.owned_direct.title, "Direct Painting")

        missing_url = reverse("catalog:product_detail_update", args=[999999])
        missing_res = self.client.patch(
            missing_url,
            data=json.dumps({"title": "Missing"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(missing_res.status_code, 404)
        self.assertEqual(missing_res.json()["error"]["code"], "RESOURCE_NOT_FOUND")

        del_res = self.client.delete(url, HTTP_X_CSRFTOKEN=self.csrf_token)
        self.assertEqual(del_res.status_code, 405)

    def test_owner_can_update_unlocked_product_and_rejects_seller_override(self):
        self._login("owner.pb07@example.com")
        url = reverse("catalog:product_detail_update", args=[self.owned_direct.id])

        bad_seller = self.client.patch(
            url,
            data=json.dumps({"seller": self.other_user.id}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(bad_seller.status_code, 400)
        self.assertEqual(bad_seller.json()["error"]["code"], "FIELD_INVALID")

        ok_res = self.client.patch(
            url,
            data=json.dumps(
                {
                    "title": "  Direct Painting Restored  ",
                    "price": 650000,
                    "category": self.other_category.id,
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(ok_res.status_code, 200)
        data = ok_res.json()["data"]
        self.assertEqual(data["title"], "Direct Painting Restored")
        self.assertEqual(data["price"], 650000)
        self.assertEqual(data["category"]["id"], self.other_category.id)

    def test_immutability_locks_reject_price_and_sale_type_changes_after_order_bid_or_start(self):
        self._login("owner.pb07@example.com")

        # 1. After Order exists
        ordered_url = reverse("catalog:product_detail_update", args=[self.owned_unavailable.id])
        res_order_price = self.client.patch(
            ordered_url,
            data=json.dumps({"price": 999000}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_order_price.status_code, 400)
        self.assertIn("price", res_order_price.json()["field_errors"])

        res_order_sale_type = self.client.patch(
            ordered_url,
            data=json.dumps({"sale_type": "AUCTION"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_order_sale_type.status_code, 400)
        self.assertIn("sale_type", res_order_sale_type.json()["field_errors"])
        self.owned_unavailable.refresh_from_db()
        self.assertEqual(self.owned_unavailable.price, Decimal("200000.00"))

        # 2. After Auction has started (DEC-08) and with Bid (BR-11/12)
        now = timezone.now()
        auction_product = Product.objects.create(
            seller=self.seller,
            title="Started Auction",
            description="Already started",
            price=Decimal("400000.00"),
            sale_type=Product.SaleType.AUCTION,
        )
        auction = Auction.objects.create(
            product=auction_product,
            start_at=now - timedelta(hours=1),
            end_at=now + timedelta(hours=2),
        )
        Bid.objects.create(auction=auction, bidder=self.other_user, amount=Decimal("450000.00"))

        auc_url = reverse("catalog:product_detail_update", args=[auction_product.id])
        res_auc_price = self.client.patch(
            auc_url,
            data=json.dumps({"price": 500000}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_auc_price.status_code, 400)
        self.assertIn("price", res_auc_price.json()["field_errors"])

        res_auc_type = self.client.patch(
            auc_url,
            data=json.dumps({"sale_type": "DIRECT"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_auc_type.status_code, 400)
        self.assertIn("sale_type", res_auc_type.json()["field_errors"])

        auction_product.refresh_from_db()
        self.assertEqual(auction_product.price, Decimal("400000.00"))
        self.assertEqual(auction_product.sale_type, Product.SaleType.AUCTION)


class CatalogListSearchApiTests(TestCase):
    """OP-CAT-02 (GET /api/v1/products/) search, slug filter, pagination, and query-count tests."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            email="catalog.public@example.com",
            phone_number="09120001301",
            first_name="Public",
            last_name="Seller",
            password="StrongPassword!94",
        )
        cls.cat_tech = Category.objects.create(name="Technology", slug="technology")
        cls.cat_art = Category.objects.create(name="Art", slug="art-pb08")

        cls.p_tech_laptop = Product.objects.create(
            seller=cls.seller,
            category=cls.cat_tech,
            title="Gaming Laptop Pro",
            description="High-end laptop",
            price=Decimal("45000000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        cls.p_art_painting = Product.objects.create(
            seller=cls.seller,
            category=cls.cat_art,
            title="Laptop Sketch Art",
            description="Ink sketch of a laptop",
            price=Decimal("1200000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        cls.p_tech_mouse = Product.objects.create(
            seller=cls.seller,
            category=cls.cat_tech,
            title="Wireless Mouse",
            description="Ergonomic mouse",
            price=Decimal("900000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        cls.p_unavailable = Product.objects.create(
            seller=cls.seller,
            category=cls.cat_tech,
            title="Unavailable Gaming Laptop",
            description="Sold out",
            price=Decimal("30000000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=False,
        )
        cls.url = reverse("catalog:product_list_create")

    def test_public_list_hides_unavailable_orders_desc_and_leaks_no_pii(self):
        res = self.client.get(self.url)
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertIsNone(body["error"])
        self.assertEqual(
            body["meta"],
            {"page": 1, "page_size": 12, "total_items": 3, "total_pages": 1},
        )
        returned_ids = [item["id"] for item in body["data"]]
        self.assertEqual(
            returned_ids,
            [self.p_tech_mouse.id, self.p_art_painting.id, self.p_tech_laptop.id],
        )
        self.assertNotIn(self.p_unavailable.id, returned_ids)

        for item in body["data"]:
            for forbidden in ("seller", "email", "phone_number", "username"):
                self.assertNotIn(forbidden, item)

    def test_combined_title_search_and_category_slug_filter_intersection(self):
        # Title search "laptop" matches 2 available items across 2 categories
        res_search = self.client.get(f"{self.url}?search=laptop")
        self.assertEqual(res_search.status_code, 200)
        self.assertEqual(
            {item["id"] for item in res_search.json()["data"]},
            {self.p_tech_laptop.id, self.p_art_painting.id},
        )

        # Combined search="laptop" + category="technology" gives exact intersection (AC-09)
        res_combined = self.client.get(f"{self.url}?search=laptop&category=technology")
        self.assertEqual(res_combined.status_code, 200)
        self.assertEqual(
            [item["id"] for item in res_combined.json()["data"]],
            [self.p_tech_laptop.id],
        )

    def test_constant_query_count_and_pagination_validation(self):
        with self.assertNumQueries(2):
            res = self.client.get(f"{self.url}?page=1&page_size=2")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res.json()["meta"],
            {"page": 1, "page_size": 2, "total_items": 3, "total_pages": 2},
        )
        self.assertEqual(len(res.json()["data"]), 2)

        for bad_query in ("page=0", "page_size=49", f"search={'a' * 201}"):
            with self.subTest(bad_query=bad_query):
                bad_res = self.client.get(f"{self.url}?{bad_query}")
                self.assertEqual(bad_res.status_code, 400)
                self.assertEqual(bad_res.json()["error"]["code"], "FIELD_INVALID")


class ProductDetailApiTests(TestCase):
    """OP-CAT-05 (GET /api/v1/products/<id>/) detail, safe seller DTO, and capability flags."""

    @classmethod
    def setUpTestData(cls):
        cls.seller = User.objects.create_user(
            email="seller.detail@example.com",
            phone_number="09120001401",
            first_name="Detail",
            last_name="Seller",
            password="StrongPassword!94",
        )
        cls.buyer = User.objects.create_user(
            email="buyer.detail@example.com",
            phone_number="09120001402",
            first_name="Detail",
            last_name="Buyer",
            password="StrongPassword!94",
        )
        cls.category = Category.objects.create(name="Watches", slug="watches-pb09")
        cls.available_direct = Product.objects.create(
            seller=cls.seller,
            category=cls.category,
            title="Classic Watch",
            description="Automatic movement",
            price=Decimal("8500000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        cls.unavailable_direct = Product.objects.create(
            seller=cls.seller,
            category=cls.category,
            title="Closed Watch",
            description="No longer available",
            price=Decimal("5000000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=False,
        )

    def test_guest_and_buyer_detail_on_available_and_unavailable_product(self):
        avail_url = reverse("catalog:product_detail_update", args=[self.available_direct.id])
        guest_res = self.client.get(avail_url)
        self.assertEqual(guest_res.status_code, 200)
        body = guest_res.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        data = body["data"]
        self.assertEqual(data["id"], self.available_direct.id)
        self.assertEqual(data["price"], 8500000)
        self.assertEqual(
            data["seller"],
            {"id": self.seller.id, "first_name": "Detail", "last_name": "Seller"},
        )
        for forbidden in ("email", "phone_number", "username"):
            self.assertNotIn(forbidden, data["seller"])
        self.assertEqual(
            data["capabilities"],
            {
                "is_owner": False,
                "can_edit": False,
                "can_direct_purchase": True,
                "can_bid": False,
            },
        )
        self.assertIsNone(data["auction"])

        # Unavailable product remains readable (DEC-05) with trading disabled.
        unavail_url = reverse("catalog:product_detail_update", args=[self.unavailable_direct.id])
        unavail_res = self.client.get(unavail_url)
        self.assertEqual(unavail_res.status_code, 200)
        unavail_data = unavail_res.json()["data"]
        self.assertFalse(unavail_data["is_available"])
        self.assertFalse(unavail_data["capabilities"]["can_direct_purchase"])
        self.assertFalse(unavail_data["capabilities"]["can_bid"])

    def test_owner_sees_is_owner_true_and_can_direct_purchase_false(self):
        self.client.force_login(self.seller)
        avail_url = reverse("catalog:product_detail_update", args=[self.available_direct.id])
        res = self.client.get(avail_url)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res.json()["data"]["capabilities"],
            {
                "is_owner": True,
                "can_edit": True,
                "can_direct_purchase": False,
                "can_bid": False,
            },
        )

    def test_missing_product_returns_404_resource_not_found(self):
        missing_url = reverse("catalog:product_detail_update", args=[999999])
        res = self.client.get(missing_url)
        self.assertEqual(res.status_code, 404)
        self.assertEqual(
            res.json(),
            {
                "data": None,
                "error": {
                    "code": "RESOURCE_NOT_FOUND",
                    "message": "Product not found.",
                },
                "field_errors": {},
            },
        )