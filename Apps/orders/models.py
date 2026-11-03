from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Order(models.Model):
    class OrderType(models.TextChoices):
        DIRECT = 'DIRECT', 'خرید مستقیم'
        AUCTION = 'AUCTION', 'برنده مزایده'

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'در انتظار پرداخت'
        COMPLETED = 'COMPLETED', 'تکمیل‌شده'
        CANCELLED = 'CANCELLED', 'لغوشده'

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="خریدار"
    )
    product = models.OneToOneField(
        'catalog.Product',
        on_delete=models.PROTECT,
        related_name='order',
        verbose_name="کالای سفارش داده‌شده"
    )
    order_type = models.CharField(
        max_length=10,
        choices=OrderType.choices,
        verbose_name="نوع سفارش"
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="وضعیت سفارش"
    )
    final_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name="مبلغ نهایی"
    )
    winning_bid = models.OneToOneField(
        'auctions.Bid',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resulting_order',
        verbose_name="پیشنهاد برنده (در صورت مزایده)"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="زمان ثبت سفارش"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخرین به‌روزرسانی"
    )

    class Meta:
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"
        ordering = ['-created_at']

    def __str__(self):
        return f"سفارش #{self.id} - {self.product.title} ({self.buyer.username})"