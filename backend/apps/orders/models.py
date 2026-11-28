from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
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
        on_delete=models.PROTECT,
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
                condition=(Q(order_type="DIRECT", winning_bid__isnull=True) | Q(order_type="AUCTION", winning_bid__isnull=False)),
                name="check_order_type_and_winning_bid",
            ),
        ]

    def __str__(self):
        return f"سفارش #{self.id} - {self.product.title} ({self.buyer.username})"

    def clean(self):
        super().clean()
        errors = {}
        if self.product_id:
            if self.order_type != self.product.sale_type:
                errors["order_type"] = "نوع سفارش باید با نوع فروش کالا مطابقت داشته باشد."
            if self.buyer_id and self.buyer_id == self.product.seller_id:
                errors["buyer"] = "فروشنده نمی‌تواند کالای خود را خریداری کند."
        if self.order_type == self.OrderType.DIRECT:
            if self.winning_bid_id:
                errors["winning_bid"] = "سفارش مستقیم نباید پیشنهاد برنده داشته باشد."
            if self.product_id and self.amount is not None and self.amount != self.product.price:
                errors["amount"] = "مبلغ سفارش مستقیم باید با قیمت کالا مطابقت داشته باشد."
        elif self.order_type == self.OrderType.AUCTION:
            if not self.winning_bid_id:
                errors["winning_bid"] = "سفارش مزایده‌ای باید پیشنهاد برنده داشته باشد."
            else:
                bid = self.winning_bid
                if self.product_id and bid.auction.product_id != self.product_id:
                    errors["winning_bid"] = "پیشنهاد برنده باید متعلق به مزایده همین کالا باشد."
                if self.buyer_id and bid.bidder_id != self.buyer_id:
                    errors["buyer"] = "خریدار باید پیشنهاددهنده برنده باشد."
                if self.amount is not None and self.amount != bid.amount:
                    errors["amount"] = "مبلغ سفارش باید با مبلغ پیشنهاد برنده برابر باشد."
        if errors:
            raise ValidationError(errors)
