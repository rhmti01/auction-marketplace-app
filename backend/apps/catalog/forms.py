from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

from .models import Category, Product

MAX_PRODUCT_IMAGE_BYTES = 5 * 1024 * 1024  # 5 MB (DEC-13)
ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
ALLOWED_IMAGE_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}


def validate_integer_toman_price(raw_price, cleaned_price) -> Decimal:
    """Validate positive integer Toman price (DEC-20)."""
    if isinstance(raw_price, bool) or isinstance(raw_price, float) or (
        isinstance(raw_price, str) and "." in raw_price
    ):
        raise ValidationError("قیمت باید عدد صحیح مثبت (تومان) باشد.", code="invalid")
    if cleaned_price is None or cleaned_price < 1:
        raise ValidationError("قیمت باید بزرگتر از صفر باشد.", code="min_value")
    return Decimal(cleaned_price)


def validate_uploaded_product_image(image):
    """Validate optional product image format (JPEG/PNG/WebP) and size <= 5MB (DEC-13)."""
    if not image:
        return None

    if image.size > MAX_PRODUCT_IMAGE_BYTES:
        raise ValidationError("حجم تصویر نباید بیشتر از ۵ مگابایت باشد.", code="file_too_large")

    content_type = getattr(image, "content_type", None)
    if content_type and content_type.lower() not in ALLOWED_IMAGE_CONTENT_TYPES:
        raise ValidationError(
            "فرمت تصویر باید JPEG، PNG یا WebP باشد.",
            code="invalid_image_format",
        )

    try:
        image.seek(0)
        with Image.open(image) as img:
            img.verify()
            fmt = (img.format or "").upper()
        image.seek(0)
    except (UnidentifiedImageError, OSError, ValueError):
        raise ValidationError("فایل ارسالی یک تصویر معتبر نیست.", code="invalid_image")

    if fmt not in ALLOWED_IMAGE_FORMATS:
        raise ValidationError(
            "فرمت تصویر باید JPEG، PNG یا WebP باشد.",
            code="invalid_image_format",
        )

    return image


class ProductCreateForm(forms.ModelForm):
    """Validation ModelForm for OP-CAT-03 product creation (DEC-13, DEC-20, BR-22)."""

    price = forms.IntegerField(min_value=1, required=True)
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False)

    class Meta:
        model = Product
        fields = ["title", "description", "price", "sale_type", "category", "image"]

    def clean_title(self):
        value = (self.cleaned_data.get("title") or "").strip()
        if not value:
            raise ValidationError("عنوان کالا الزامی است.", code="required")
        return value

    def clean_description(self):
        value = (self.cleaned_data.get("description") or "").strip()
        if not value:
            raise ValidationError("توضیحات کالا الزامی است.", code="required")
        return value

    def clean_price(self):
        return validate_integer_toman_price(
            self.data.get("price"),
            self.cleaned_data.get("price"),
        )

    def clean_sale_type(self):
        sale_type = self.cleaned_data.get("sale_type")
        if sale_type == Product.SaleType.AUCTION:
            raise ValidationError(
                "ثبت کالای مزایدهای بدون ثبت مزایده همزمان در این مرحله مجاز نیست.",
                code="auction_not_supported",
            )
        if sale_type != Product.SaleType.DIRECT:
            raise ValidationError("نوع فروش نامعتبر است.", code="invalid_choice")
        return sale_type

    def clean_image(self):
        return validate_uploaded_product_image(self.cleaned_data.get("image"))

    def clean(self):
        cleaned_data = super().clean()
        if "seller" in self.data:
            raise ValidationError(
                "تعیین فروشنده توسط کلاینت مجاز نیست.",
                code="forbidden_field",
            )
        return cleaned_data


class ProductUpdateForm(forms.Form):
    """Partial update validation form for OP-CAT-06 (DEC-07, DEC-08, DEC-13, DEC-20)."""

    title = forms.CharField(max_length=200, required=False)
    description = forms.CharField(required=False)
    price = forms.IntegerField(min_value=1, required=False)
    sale_type = forms.ChoiceField(choices=Product.SaleType.choices, required=False)
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False)
    image = forms.ImageField(required=False)
    remove_image = forms.BooleanField(required=False)

    def __init__(self, product: Product, *args, **kwargs):
        self.product = product
        super().__init__(*args, **kwargs)

    def clean_title(self):
        if "title" not in self.data:
            return self.product.title
        value = (self.cleaned_data.get("title") or "").strip()
        if not value:
            raise ValidationError("عنوان کالا الزامی است.", code="required")
        return value

    def clean_description(self):
        if "description" not in self.data:
            return self.product.description
        value = (self.cleaned_data.get("description") or "").strip()
        if not value:
            raise ValidationError("توضیحات کالا الزامی است.", code="required")
        return value

    def clean_price(self):
        if "price" not in self.data:
            return self.product.price
        return validate_integer_toman_price(
            self.data.get("price"),
            self.cleaned_data.get("price"),
        )

    def clean_sale_type(self):
        if "sale_type" not in self.data:
            return self.product.sale_type
        sale_type = self.cleaned_data.get("sale_type")
        if sale_type == Product.SaleType.AUCTION and self.product.sale_type != Product.SaleType.AUCTION:
            raise ValidationError(
                "تغییر نوع فروش به مزایده بدون ثبت مزایده همزمان مجاز نیست.",
                code="auction_not_supported",
            )
        return sale_type

    def clean_image(self):
        if "image" not in self.files:
            return None
        return validate_uploaded_product_image(self.cleaned_data.get("image"))

    def clean(self):
        cleaned_data = super().clean()
        if "seller" in self.data:
            self.add_error(
                None,
                ValidationError("تعیین یا تغییر فروشنده مجاز نیست.", code="forbidden_field"),
            )
        return cleaned_data