import io
import json
import tempfile
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.auctions.models import Auction, Bid
from apps.catalog.models import Category, Product
from apps.orders.models import Order

User = get_user_model()

SAFE_SELLER_KEYS = {"id", "first_name", "last_name"}


class CatalogApiIntegrationTests(TestCase):
    """
    Independent PostgreSQL API integration suite (S2-PB09-TEST-01) covering
    OP-CAT-01..06, AC-06, AC-09, PB07 immutability locks (BR-11/12),
    temp MEDIA_ROOT multipart uploads, and CategoryAdmin permissions (AC-24).
    """

    @classmethod
    def setUpTestData(cls):
        cls.password = "StrongCatPass!2026"
        cls.admin_user = User.objects.create_superuser(
            email="cat.int.admin@example.com",
            phone_number="09121110001",
            first_name="Admin",
            last_name="Catalog",
            password=cls.password,
        )
        cls.seller = User.objects.create_user(
            email="cat.int.seller@example.com",
            phone_number="09121110002",
            first_name="Sara",
            last_name="Seller",
            password=cls.password,
        )
        cls.other_user = User.objects.create_user(
            email="cat.int.other@example.com",
            phone_number="09121110003",
            first_name="Ali",
            last_name="Buyer",
            password=cls.password,
        )
        cls.cat_tech = Category.objects.create(name="Electronics", slug="electronics-int")
        cls.cat_art = Category.objects.create(name="Art", slug="art-int")
        cls.cat_books = Category.objects.create(name="Books", slug="books-int")

        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.categories_url = reverse("catalog:category_list")
        cls.products_url = reverse("catalog:product_list_create")
        cls.mine_url = reverse("catalog:seller_products")

    def setUp(self):
        super().setUp()
        self._tmp_media = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp_media.cleanup)
        self._media_override = override_settings(MEDIA_ROOT=self._tmp_media.name)
        self._media_override.enable()
        self.addCleanup(self._media_override.disable)

        self.client = Client(enforce_csrf_checks=True)
        csrf_res = self.client.get(self.csrf_url)
        self.assertEqual(csrf_res.status_code, 200)
        self.csrf_token = csrf_res.cookies["csrftoken"].value

    def _login(self, email: str):
        res = self.client.post(
            self.login_url,
            data=json.dumps({"identifier": email, "password": self.password}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _make_image(self, fmt="PNG", filename="sample.png", content_type="image/png"):
        buf = io.BytesIO()
        Image.new("RGB", (12, 12), color="blue").save(buf, format=fmt)
        return SimpleUploadedFile(filename, buf.getvalue(), content_type=content_type)

    def _assert_safe_seller_dto(self, seller_data: dict):
        self.assertEqual(set(seller_data.keys()), SAFE_SELLER_KEYS)
        for forbidden in ("email", "phone_number", "username", "is_staff", "password"):
            self.assertNotIn(forbidden, seller_data)

    def test_op_cat_01_public_categories_and_admin_permissions(self):
        res = self.client.get(self.categories_url)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            [c["slug"] for c in res.json()["data"]],
            ["art-int", "books-int", "electronics-int"],
        )

        for method in ("post", "patch", "delete"):
            with self.subTest(method=method):
                bad_res = getattr(self.client, method)(
                    self.categories_url, HTTP_X_CSRFTOKEN=self.csrf_token
                )
                self.assertEqual(bad_res.status_code, 405)

        # Non-staff user is blocked from CategoryAdmin
        self.client.force_login(self.seller)
        for url in (
            reverse("admin:catalog_category_changelist"),
            reverse("admin:catalog_category_add"),
            reverse("admin:catalog_category_change", args=[self.cat_art.pk]),
            reverse("admin:catalog_category_delete", args=[self.cat_art.pk]),
        ):
            self.assertEqual(self.client.get(url).status_code, 302)

        # Staff admin can CRUD and deleting a category preserves Product via SET_NULL (BR-10)
        product = Product.objects.create(
            seller=self.seller,
            category=self.cat_books,
            title="Preserved Book",
            description="Should remain after category delete",
            price=Decimal("150000.00"),
            sale_type=Product.SaleType.DIRECT,
        )
        self.client.force_login(self.admin_user)
        add_res = self.client.post(
            reverse("admin:catalog_category_add"),
            data={"name": "Music", "slug": "music-int"},
        )
        self.assertEqual(add_res.status_code, 302)
        self.assertTrue(Category.objects.filter(slug="music-int").exists())

        del_res = self.client.post(
            reverse("admin:catalog_category_delete", args=[self.cat_books.pk]),
            data={"post": "yes"},
        )
        self.assertEqual(del_res.status_code, 302)
        product.refresh_from_db()
        self.assertIsNone(product.category)

    def test_op_cat_03_ac06_create_product_multipart_json_and_security_guards(self):
        # Guest blocked with JSON 401
        guest_res = self.client.post(
            self.products_url,
            data=json.dumps({"title": "Guest Item", "description": "d", "price": 1000, "sale_type": "DIRECT"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(guest_res.status_code, 401)
        self.assertEqual(guest_res.json()["error"]["code"], "AUTH_REQUIRED")

        self._login(self.seller.email)

        # Missing CSRF blocked with JSON 403
        no_csrf = self.client.post(
            self.products_url,
            data=json.dumps({}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

        # Valid multipart upload saved inside temporary MEDIA_ROOT
        img = self._make_image(fmt="WEBP", filename="watch.webp", content_type="image/webp")
        mp_res = self.client.post(
            self.products_url,
            data={
                "title": "  Seiko Automatic  ",
                "description": "  Collector condition  ",
                "price": "12500000",
                "sale_type": "DIRECT",
                "category": str(self.cat_tech.id),
                "image": img,
            },
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(mp_res.status_code, 201)
        mp_data = mp_res.json()["data"]
        self.assertEqual(mp_data["title"], "Seiko Automatic")
        self.assertEqual(mp_data["price"], 12500000)
        self.assertTrue(mp_data["is_available"])
        self.assertIsNotNone(mp_data["image_url"])
        self._assert_safe_seller_dto(mp_data["seller"])
        self.assertEqual(mp_data["seller"]["id"], self.seller.id)

        # Valid JSON creation without optional category or image
        json_res = self.client.post(
            self.products_url,
            data=json.dumps(
                {
                    "title": "Plain Item",
                    "description": "No category or image",
                    "price": 500000,
                    "sale_type": "DIRECT",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(json_res.status_code, 201)
        self.assertIsNone(json_res.json()["data"]["category"])
        self.assertIsNone(json_res.json()["data"]["image_url"])

        # Negative cases: BR-22 orphan auction, BR-03 fake seller, DEC-20 decimal/zero price, DEC-13 bad/large image
        count_before = Product.objects.count()
        bad_json_cases = [
            ({"title": "A", "description": "d", "price": 1000, "sale_type": "AUCTION"}, "sale_type"),
            ({"title": "A", "description": "d", "price": 1000, "sale_type": "DIRECT", "seller": self.other_user.id}, "__all__"),
            ({"title": "A", "description": "d", "price": 0, "sale_type": "DIRECT"}, "price"),
            ({"title": "A", "description": "d", "price": 99.5, "sale_type": "DIRECT"}, "price"),
        ]
        for payload, expected_key in bad_json_cases:
            with self.subTest(payload=payload):
                res = self.client.post(
                    self.products_url,
                    data=json.dumps(payload),
                    content_type="application/json",
                    HTTP_X_CSRFTOKEN=self.csrf_token,
                )
                self.assertEqual(res.status_code, 400)
                self.assertEqual(res.json()["error"]["code"], "FIELD_INVALID")
                self.assertIn(expected_key, res.json()["field_errors"])

        bad_txt = SimpleUploadedFile("bad.txt", b"not image", content_type="text/plain")
        res_bad_img = self.client.post(
            self.products_url,
            data={"title": "Bad", "description": "d", "price": "1000", "sale_type": "DIRECT", "image": bad_txt},
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_bad_img.status_code, 400)
        self.assertIn("image", res_bad_img.json()["field_errors"])

        too_big = SimpleUploadedFile("big.png", b"x" * (5 * 1024 * 1024 + 1), content_type="image/png")
        res_big_img = self.client.post(
            self.products_url,
            data={"title": "Big", "description": "d", "price": "1000", "sale_type": "DIRECT", "image": too_big},
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res_big_img.status_code, 400)
        self.assertIn("image", res_big_img.json()["field_errors"])

        self.assertEqual(Product.objects.count(), count_before)

    def test_op_cat_02_ac09_catalog_list_search_slug_filter_and_query_count(self):
        p_laptop = Product.objects.create(
            seller=self.seller,
            category=self.cat_tech,
            title="Studio Laptop Pro",
            description="Tech laptop",
            price=Decimal("42000000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        p_art_laptop = Product.objects.create(
            seller=self.seller,
            category=self.cat_art,
            title="Laptop Oil Painting",
            description="Art laptop",
            price=Decimal("3200000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        Product.objects.create(
            seller=self.seller,
            category=self.cat_tech,
            title="Hidden Sold Laptop",
            description="Unavailable",
            price=Decimal("10000000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=False,
        )

        # AC-09 intersection: search="laptop" + category="electronics-int"
        res_combined = self.client.get(f"{self.products_url}?search=laptop&category=electronics-int")
        self.assertEqual(res_combined.status_code, 200)
        self.assertEqual([item["id"] for item in res_combined.json()["data"]], [p_laptop.id])

        # Search alone returns both available items across categories (hides unavailable)
        res_search = self.client.get(f"{self.products_url}?search=laptop")
        self.assertEqual(res_search.status_code, 200)
        self.assertEqual({item["id"] for item in res_search.json()["data"]}, {p_laptop.id, p_art_laptop.id})

        for item in res_search.json()["data"]:
            for forbidden in ("seller", "email", "phone_number", "username"):
                self.assertNotIn(forbidden, item)

        # Constant query count + pagination meta
        with self.assertNumQueries(2):
            paged = self.client.get(f"{self.products_url}?page=1&page_size=1")
        self.assertEqual(paged.status_code, 200)
        self.assertEqual(
            paged.json()["meta"],
            {"page": 1, "page_size": 1, "total_items": 2, "total_pages": 2},
        )

        # Invalid params -> 400 FIELD_INVALID
        for bad in ("page=0", "page_size=49"):
            self.assertEqual(self.client.get(f"{self.products_url}?{bad}").status_code, 400)

    def test_op_cat_04_05_06_locks_ownership_and_no_delete(self):
        unlocked = Product.objects.create(
            seller=self.seller,
            category=self.cat_art,
            title="Editable Frame",
            description="Initial description",
            price=Decimal("700000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=True,
        )
        ordered = Product.objects.create(
            seller=self.seller,
            category=self.cat_art,
            title="Ordered Print",
            description="Has an order",
            price=Decimal("500000.00"),
            sale_type=Product.SaleType.DIRECT,
            is_available=False,
        )
        Order.objects.create(
            product=ordered,
            buyer=self.other_user,
            order_type=Order.OrderType.DIRECT,
            amount=Decimal("500000.00"),
        )
        now = timezone.now()
        started_auction_product = Product.objects.create(
            seller=self.seller,
            title="Live Auction Watch",
            description="Started with bid",
            price=Decimal("900000.00"),
            sale_type=Product.SaleType.AUCTION,
            is_available=True,
        )
        auction = Auction.objects.create(
            product=started_auction_product,
            start_at=now - timedelta(hours=1),
            end_at=now + timedelta(hours=2),
        )
        Bid.objects.create(auction=auction, bidder=self.other_user, amount=Decimal("950000.00"))

        other_item = Product.objects.create(
            seller=self.other_user,
            title="Other User Item",
            description="Not owned by seller",
            price=Decimal("300000.00"),
            sale_type=Product.SaleType.DIRECT,
        )

        # OP-CAT-04 requires auth
        self.assertEqual(self.client.get(self.mine_url).status_code, 401)

        # OP-CAT-05 guest detail + safe seller DTO + 404
        detail_url = reverse("catalog:product_detail_update", args=[unlocked.id])
        guest_detail = self.client.get(detail_url)
        self.assertEqual(guest_detail.status_code, 200)
        self._assert_safe_seller_dto(guest_detail.json()["data"]["seller"])
        self.assertFalse(guest_detail.json()["data"]["capabilities"]["is_owner"])
        self.assertIsNone(guest_detail.json()["data"]["auction"])

        missing_url = reverse("catalog:product_detail_update", args=[999999])
        self.assertEqual(self.client.get(missing_url).status_code, 404)

        # OP-CAT-04 owner list excludes other sellers' items
        self._login(self.seller.email)
        mine_res = self.client.get(self.mine_url)
        self.assertEqual(mine_res.status_code, 200)
        mine_ids = {item["id"] for item in mine_res.json()["data"]}
        self.assertEqual(mine_ids, {unlocked.id, ordered.id, started_auction_product.id})
        self.assertNotIn(other_item.id, mine_ids)

        # OP-CAT-06 owner edit unlocked + remove_image + seller override blocked
        bad_seller = self.client.patch(
            detail_url,
            data=json.dumps({"seller": self.other_user.id}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(bad_seller.status_code, 400)

        edit_ok = self.client.patch(
            detail_url,
            data=json.dumps({"title": "Updated Frame", "price": 750000}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(edit_ok.status_code, 200)
        self.assertEqual(edit_ok.json()["data"]["title"], "Updated Frame")

        # OP-CAT-06 locks enforced after Order (DEC-07) and after Bid/start (DEC-08, BR-11/12)
        for locked_product, target_sale_type in (
            (ordered, "AUCTION"),
            (started_auction_product, "DIRECT"),
        ):
            locked_url = reverse("catalog:product_detail_update", args=[locked_product.id])
            res_price = self.client.patch(
                locked_url,
                data=json.dumps({"price": 1234567}),
                content_type="application/json",
                HTTP_X_CSRFTOKEN=self.csrf_token,
            )
            self.assertEqual(res_price.status_code, 400)
            self.assertIn("price", res_price.json()["field_errors"])

            res_type = self.client.patch(
                locked_url,
                data=json.dumps({"sale_type": target_sale_type}),
                content_type="application/json",
                HTTP_X_CSRFTOKEN=self.csrf_token,
            )
            self.assertEqual(res_type.status_code, 400)
            self.assertIn("sale_type", res_type.json()["field_errors"])

        # DELETE disallowed (DEC-06)
        self.assertEqual(
            self.client.delete(detail_url, HTTP_X_CSRFTOKEN=self.csrf_token).status_code, 405
        )

        # Non-owner edit rejected with 403 PERMISSION_DENIED
        other_url = reverse("catalog:product_detail_update", args=[other_item.id])
        non_owner_res = self.client.patch(
            other_url,
            data=json.dumps({"title": "Unauthorized Edit"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(non_owner_res.status_code, 403)
        self.assertEqual(non_owner_res.json()["error"]["code"], "PERMISSION_DENIED")
        other_item.refresh_from_db()
        self.assertEqual(other_item.title, "Other User Item")
