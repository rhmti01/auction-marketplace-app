from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q


class Order(models.Model):
    class OrderType(models.TextChoices):
        DIRECT = 'DIRECT', 'خرید مستقیم'
        AUCTION = 'AUCTION', 'برنده مزایده'

    class Status(models.TextChoices):
        REGISTERED = 'REGISTERED', 'ثبت‌شده'

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="خریدار"
    )
    product = models.OneToOneField(
        "catalog.Product",
        on_delete=models.PROTECT,
        related_name="order",
        verbose_name="کالای سفارش داده‌شده",
    )
    order_type = models.CharField(
        max_length=10,
        choices=OrderType.choices,
        verbose_name="نوع سفارش"
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.REGISTERED,
        verbose_name="وضعیت ثبت سفارش",
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        verbose_name="مبلغ نهایی ثبت‌شده",
    )
    winning_bid = models.OneToOneField(
        "auctions.Bid",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="resulting_order",
        verbose_name="پیشنهاد برنده (در صورت مزایده)",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="زمان ثبت سفارش",
    )

    class Meta:
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="check_positive_order_amount",
            ),
            models.CheckConstraint(
                condition=Q(order_type__in=["DIRECT", "AUCTION"]),
                name="check_order_type",
            ),
            models.CheckConstraint(
                condition=Q(status="REGISTERED"),
                name="check_order_status",
            ),
            models.CheckConstraint(
                condition=Q(order_type="AUCTION") | Q(winning_bid__isnull=True),
                name="check_direct_order_without_bid",
            ),
        ]

    def __str__(self):
        return f"سفارش #{self.id} - {self.product.title} ({self.buyer.username})"
