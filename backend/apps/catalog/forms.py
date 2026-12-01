from datetime import timedelta

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.auctions.models import Auction
from apps.core.fields import TomanField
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
        error_messages={
            "invalid_choice": "دسته‌بندی انتخاب‌شده معتبر نیست. لطفاً یکی از گزینه‌های فهرست را انتخاب کنید.",
        },
    )


class ProductForm(forms.ModelForm):
    price = TomanField(label="قیمت ثابت / قیمت پایه (تومان)")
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
        self._auction = None
        self._initial_start_raw = None
        self._initial_end_raw = None

        if self.instance and self.instance.pk:
            auction = getattr(self.instance, "auction", None)
            if auction is not None:
                self._auction = auction
                self._initial_start_raw = format_jalali_datetime(auction.start_at)
                self._initial_end_raw = format_jalali_datetime(auction.end_at)
                self.fields["start_at_jalali"].initial = self._initial_start_raw
                self.fields["end_at_jalali"].initial = self._initial_end_raw
        elif not self.is_bound:
            now = timezone.now()
            self.fields["start_at_jalali"].initial = format_jalali_datetime(now)
            self.fields["end_at_jalali"].initial = format_jalali_datetime(now + timedelta(days=2))

    def _parse_or_preserve(self, *, raw_value: str, initial_raw: str | None, stored_value, field_name: str):
        """Parse a submitted Jalali value, preserving the stored instant when unchanged.

        The visible format only contains minutes.  If the seller only edits another
        field, re-parsing that display value would silently truncate seconds and
        microseconds.  We compare the submitted wall-clock minute with the stored
        instant's displayed minute instead of comparing raw strings, so harmless
        formatting variants (Persian digits, ``-`` separators, extra spaces) also
        keep the exact stored instant.
        """
        try:
            parsed = parse_jalali_datetime(raw_value)
        except ValueError as exc:
            self.add_error(field_name, str(exc))
            return None

        if stored_value is not None and initial_raw is not None:
            if format_jalali_datetime(parsed) == initial_raw:
                return stored_value
        return parsed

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
                self.parsed_start_at = self._parse_or_preserve(
                    raw_value=raw_start,
                    initial_raw=self._initial_start_raw,
                    stored_value=self._auction.start_at if self._auction is not None else None,
                    field_name="start_at_jalali",
                )
            if raw_end:
                self.parsed_end_at = self._parse_or_preserve(
                    raw_value=raw_end,
                    initial_raw=self._initial_end_raw,
                    stored_value=self._auction.end_at if self._auction is not None else None,
                    field_name="end_at_jalali",
                )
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
            self.validate_auction(auction)

    def validate_auction(self, auction: Auction) -> None:
        """Validate Auction rules and map its field errors onto form fields."""
        try:
            auction.full_clean()
        except ValidationError as exc:
            field_map = {"start_at": "start_at_jalali", "end_at": "end_at_jalali"}
            for field, msgs in exc.message_dict.items():
                target = field_map.get(field)
                for msg in msgs:
                    self.add_error(target, msg)
            raise
