import re
from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError

from apps.core.jalali import normalize_digits


class TomanInput(forms.TextInput):
    class Media:
        js = ("js/toman-input.js",)


class TomanField(forms.DecimalField):
    def __init__(self, **kwargs):
        kwargs.setdefault("max_digits", 12)
        kwargs.setdefault("decimal_places", 2)
        kwargs.setdefault("min_value", Decimal("1"))
        kwargs.setdefault("max_value", Decimal("9999999999"))
        kwargs.setdefault("widget", TomanInput(attrs={"inputmode": "numeric", "dir": "ltr", "data-toman": ""}))
        kwargs.setdefault("error_messages", {
            "min_value": "مبلغ باید بیشتر از صفر باشد.",
            "max_value": "مبلغ از حداکثر مجاز بیشتر است.",
            "max_digits": "مبلغ از حداکثر مجاز بیشتر است.",
            "max_whole_digits": "مبلغ از حداکثر مجاز بیشتر است.",
        })
        super().__init__(**kwargs)

    def to_python(self, value):
        if value in self.empty_values:
            return super().to_python(value)
        value = normalize_digits(str(value).strip())
        if not re.fullmatch(r"[0-9]+", value):
            raise ValidationError("مبلغ را به صورت عدد صحیح مثبت تومان وارد کنید.", code="invalid")
        return super().to_python(value)

    def prepare_value(self, value):
        if isinstance(value, Decimal) and value == value.to_integral_value():
            return str(value.quantize(Decimal("1")))
        return super().prepare_value(value)
