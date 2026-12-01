from decimal import Decimal
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from django.utils import timezone

from apps.auctions.forms import BidForm
from apps.auctions.models import Auction, Bid
from apps.catalog.admin import ProductAdminForm
from apps.catalog.forms import ProductForm
from apps.catalog.models import Product
from apps.core.fields import TomanField


class TomanFieldTests(SimpleTestCase):
    def test_positive_integers_in_both_scripts(self):
        field = TomanField()
        for value in ("12345", "۱۲۳۴۵", "١٢٣٤٥"):
            with self.subTest(value=value):
                self.assertEqual(field.clean(value), Decimal("12345"))

    def test_rejects_invalid_amounts(self):
        field = TomanField()
        for value in ("1.22", "-1", "0", "abc", "10000000000"):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                field.clean(value)

    def test_form_widgets_are_text_inputs(self):
        for form, name in ((ProductForm(), "price"), (BidForm(), "amount"), (ProductAdminForm(), "price")):
            with self.subTest(form=type(form).__name__):
                widget = form.fields[name].widget
                self.assertEqual(widget.input_type, "text")
                self.assertEqual(widget.attrs["inputmode"], "numeric")
                self.assertIn("js/toman-input.js", str(form.media))

    def test_integral_stored_decimal_is_displayed_without_fraction(self):
        self.assertEqual(TomanField().prepare_value(Decimal("1200.00")), "1200")


class TomanRequestTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.seller = user_model.objects.create_user(username="price_seller", email="price-seller@example.com")
        cls.buyer = user_model.objects.create_user(username="price_buyer", email="price-buyer@example.com")
        cls.product = Product.objects.create(
            seller=cls.seller, title="کالای آزمایشی", description="آزمون",
            sale_type=Product.SaleType.AUCTION, price=Decimal("100"),
        )
        cls.auction = Auction.objects.create(
            product=cls.product, start_at=timezone.now() - timedelta(hours=1),
            end_at=timezone.now() + timedelta(hours=1),
        )

    def test_invalid_product_price_is_rejected_without_javascript(self):
        self.client.force_login(self.seller)
        for value in ("1.22", "-1", "0", "abc", "10000000000"):
            with self.subTest(value=value):
                response = self.client.post(reverse("catalog:product_create"), {
                    "title": "کالا", "description": "توضیح", "sale_type": "DIRECT", "price": value,
                })
                self.assertEqual(response.status_code, 200)
                self.assertIn("price", response.context["form"].errors)
        self.assertEqual(Product.objects.count(), 1)

    def test_invalid_bid_is_rejected_without_javascript(self):
        self.client.force_login(self.buyer)
        for value in ("1.22", "-1", "0", "abc", "10000000000"):
            with self.subTest(value=value):
                self.client.post(reverse("auctions:place_bid", args=[self.auction.pk]), {"amount": value})
                self.assertFalse(Bid.objects.filter(auction=self.auction).exists())

    def test_persian_digits_are_accepted_in_product_and_bid_requests(self):
        self.client.force_login(self.seller)
        response = self.client.post(reverse("catalog:product_create"), {
            "title": "کالای فارسی", "description": "توضیح", "sale_type": "DIRECT", "price": "۱۲۳۴",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Product.objects.get(title="کالای فارسی").price, Decimal("1234"))
        self.client.force_login(self.buyer)
        self.client.post(reverse("auctions:place_bid", args=[self.auction.pk]), {"amount": "۱۲۳"})
        self.assertEqual(Bid.objects.get(auction=self.auction).amount, Decimal("123"))
