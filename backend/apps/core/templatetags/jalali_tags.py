from decimal import Decimal
from django import template

from apps.core.jalali import format_jalali_date, format_jalali_datetime

register = template.Library()


@register.filter
def jalali_date(value):
    return format_jalali_date(value)


@register.filter
def jalali_datetime(value):
    return format_jalali_datetime(value, sep=" - ")


@register.filter
def toman(value):
    if value is None or value == "":
        return "—"
    amount = Decimal(value)
    if amount == amount.to_integral_value():
        return f"{int(amount):,} تومان"
    return f"{amount:,.2f} تومان"
