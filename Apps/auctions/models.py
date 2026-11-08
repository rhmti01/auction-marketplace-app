from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import F, Q


class Auction(models.Model):
    product = models.OneToOneField(
        "catalog.Product",
        on_delete=models.CASCADE,
        related_name="auction",
        limit_choices_to={"sale_type": "AUCTION"},
        verbose_name="کالای مزایده",
    )
    start_at = models.DateTimeField(verbose_name="زمان شروع مزایده")
    end_at = models.DateTimeField(verbose_name="زمان پایان مزایده")
    finalized_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان نهایی‌سازی",
    )

    class Meta:
        verbose_name = "مزایده"
        verbose_name_plural = "مزایده‌ها"
        ordering = ["-end_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(start_at__lt=F("end_at")),
                name="check_auction_dates",
            ),
        ]

    def clean(self):
        super().clean()
        errors = {}
        if self.start_at and self.end_at and self.start_at >= self.end_at:
            errors["end_at"] = "زمان پایان مزایده باید بعد از زمان شروع باشد."
        if self.product_id and self.product.sale_type != "AUCTION":
            errors["product"] = "تنها کالای مزایده‌ای می‌تواند مزایده داشته باشد."
        if self.pk:
            previous = type(self).objects.filter(pk=self.pk).first()
            if previous and (previous.finalized_at or self.bids.exists()):
                for field in ("product_id", "start_at", "end_at"):
                    if getattr(previous, field) != getattr(self, field):
                        errors[field.removesuffix("_id")] = "پس از ثبت پیشنهاد یا نهایی‌سازی، این مقدار قابل تغییر نیست."
        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"مزایده برای: {self.product.title}"


class Bid(models.Model):
    auction = models.ForeignKey(
        Auction,
        on_delete=models.PROTECT,
        related_name="bids",
        verbose_name="مزایده",
    )
    bidder = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="bids",
        verbose_name="پیشنهاددهنده",
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        verbose_name="مبلغ پیشنهادی",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="زمان ثبت پیشنهاد",
    )

    class Meta:
        verbose_name = "پیشنهاد قیمت"
        verbose_name_plural = "پیشنهادهای قیمت"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="check_positive_bid_amount",
            ),
        ]

    def __str__(self):
        return f"{self.bidder.username} - {self.amount} ({self.auction.product.title})"
