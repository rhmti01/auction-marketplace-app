from django.core.exceptions import ValidationError
from django.db import models


class Auction(models.Model):
    product = models.OneToOneField(
        'catalog.Product',
        on_delete=models.CASCADE,
        related_name='auction',
        limit_choices_to={'sale_type': 'AUCTION'},
        verbose_name="کالای مزایده"
    )
    start_time = models.DateTimeField(
        verbose_name="زمان شروع مزایده"
    )
    end_time = models.DateTimeField(
        verbose_name="زمان پایان مزایده"
    )
    finalized_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="زمان نهایی‌سازی"
    )

    class Meta:
        verbose_name = "مزایده"
        verbose_name_plural = "مزایده‌ها"
        ordering = ['-end_time']

    def clean(self):
        super().clean()
        if self.start_time and self.end_time and self.start_time >= self.end_time:
            raise ValidationError({
                'end_time': "زمان پایان مزایده باید بعد از زمان شروع باشد."
            })

    def __str__(self):
        return f"مزایده برای: {self.product.title}"