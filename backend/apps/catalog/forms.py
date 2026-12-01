from datetime import timedelta

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.auctions.models import Auction
from apps.core.jalali import format_jalali_datetime, parse_jalali_datetime

from .models import Category, Product


class ProductSearchForm(forms.Form):
    q = forms.CharField(
        label="جستجو در عنوان کالا",
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "مثلاً: لپ‌تاپ، دوربین..."}),
    )
    category = forms.ModelChoiceField(
        label="دسته‌بندی",
        queryset=Category.objects.all(),
        required=False,
        empty_label="همه دسته‌بندی‌ها",
    )


class ProductForm(forms.ModelForm):
    start_at_jalali = forms.CharField(
        label="زمان شروع مزایده (شمسی)",
        required=False,
        help_text="قالب: 1405/09/10 14:30 — فقط برای نوع مزایده",
        widget=forms.TextInput(attrs={"placeholder": "1405/09/10 14:30", "dir": "ltr"}),
    )
    end_at_jalali = forms.CharField(
        label="زمان پایان مزایده (شمسی)",
        required=False,
        help_text="قالب: 1405/09/12 20:00 — باید بعد از زمان شروع باشد",
        widget=forms.TextInput(attrs={"placeholder": "1405/09/12 20:00", "dir": "ltr"}),
    )

    class Meta:
        model = Product
        fields = ("title", "category", "sale_type", "price", "description", "image")
        labels = {
            "title": "عنوان کالا",
            "category": "دسته‌بندی",
            "sale_type": "روش عرضه",
            "price": "قیمت ثابت / قیمت پایه (تومان)",
            "description": "توضیحات کالا",
            "image": "تصویر کالا (اختیاری)",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.parsed_start_at = None
        self.parsed_end_at = None

        if self.instance and self.instance.pk:
            auction = getattr(self.instance, "auction", None)
            if auction is not None:
                self.fields["start_at_jalali"].initial = format_jalali_datetime(auction.start_at)
                self.fields["end_at_jalali"].initial = format_jalali_datetime(auction.end_at)
        elif not self.is_bound:
            now = timezone.now()
            self.fields["start_at_jalali"].initial = format_jalali_datetime(now)
            self.fields["end_at_jalali"].initial = format_jalali_datetime(now + timedelta(days=2))

    def clean(self):
        cleaned_data = super().clean()
        sale_type = cleaned_data.get("sale_type")
        if sale_type == Product.SaleType.AUCTION:
            raw_start = (cleaned_data.get("start_at_jalali") or "").strip()
            raw_end = (cleaned_data.get("end_at_jalali") or "").strip()
            if not raw_start:
                self.add_error("start_at_jalali", "برای کالای مزایده‌ای وارد کردن زمان شروع الزامی است.")
            if not raw_end:
                self.add_error("end_at_jalali", "برای کالای مزایده‌ای وارد کردن زمان پایان الزامی است.")
            if raw_start:
                try:
                    self.parsed_start_at = parse_jalali_datetime(raw_start)
                except ValueError as exc:
                    self.add_error("start_at_jalali", str(exc))
            if raw_end:
                try:
                    self.parsed_end_at = parse_jalali_datetime(raw_end)
                except ValueError as exc:
                    self.add_error("end_at_jalali", str(exc))
            if self.parsed_start_at and self.parsed_end_at and self.parsed_start_at >= self.parsed_end_at:
                self.add_error("end_at_jalali", "زمان پایان مزایده باید بعد از زمان شروع باشد.")
        return cleaned_data

    def validate_model_rules(self, *, product: Product, auction: Auction | None = None) -> None:
        """Run Product.clean() and Auction.clean() and surface field errors cleanly."""
        try:
            product.full_clean()
        except ValidationError as exc:
            for field, msgs in exc.message_dict.items():
                target = field if field in self.fields else None
                for msg in msgs:
                    self.add_error(target, msg)
            raise

        if auction is not None:
            try:
                auction.full_clean()
            except ValidationError as exc:
                field_map = {"start_at": "start_at_jalali", "end_at": "end_at_jalali"}
                for field, msgs in exc.message_dict.items():
                    target = field_map.get(field)
                    for msg in msgs:
                        self.add_error(target, msg)
                raise
