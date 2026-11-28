from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q

from apps.core.models import TimeStampedModel


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(
        max_length=120,
        unique=True,
        allow_unicode=True,
        verbose_name="اسلاگ (شناسه در URL)",
    )

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    class SaleType(models.TextChoices):
        DIRECT = "DIRECT", "فروش مستقیم"
        AUCTION = "AUCTION", "مزایده"

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="فروشنده",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="دسته‌بندی",
    )
    title = models.CharField(max_length=200, verbose_name="عنوان کالا")
    description = models.TextField(verbose_name="توضیحات")
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        verbose_name="قیمت پایه / فروش مستقیم",
    )
    image = models.ImageField(
        upload_to="products/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="تصویر کالا",
    )
    sale_type = models.CharField(
        max_length=10,
        choices=SaleType.choices,
        default=SaleType.DIRECT,
        verbose_name="نوع عرضه",
    )
    is_available = models.BooleanField(
        default=True,
        verbose_name="در دسترس برای خرید یا مزایده",
    )

    class Meta:
        verbose_name = "کالا"
        verbose_name_plural = "کالاها"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(price__gt=0),
                name="check_positive_price",
            ),
            models.CheckConstraint(
                condition=Q(sale_type__in=["DIRECT", "AUCTION"]),
                name="check_product_sale_type",
            ),
        ]

    def __str__(self):
        return f"{self.title} ({self.get_sale_type_display()})"

    def clean(self):
        super().clean()
        if not self.pk:
            return
        previous = type(self).objects.filter(pk=self.pk).first()
        if previous is None:
            return
        has_order = hasattr(previous, "order")
        has_auction = hasattr(previous, "auction")
        has_bids = has_auction and previous.auction.bids.exists()
        errors = {}
        if previous.sale_type != self.sale_type and (has_order or has_auction):
            errors["sale_type"] = "تا زمانی که مزایده یا سفارش وجود دارد، نوع فروش قابل تغییر نیست."
        if has_order or has_bids:
            for field in ("seller", "price"):
                attribute = "seller_id" if field == "seller" else field
                if getattr(previous, attribute) != getattr(self, attribute):
                    errors[field] = "پس از ثبت پیشنهاد یا سفارش، این مقدار قابل تغییر نیست."
        if errors:
            raise ValidationError(errors)
