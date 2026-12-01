from decimal import Decimal

from django import forms


class BidForm(forms.Form):
    amount = forms.DecimalField(
        label="مبلغ پیشنهادی (تومان)",
        max_digits=12,
        decimal_places=2,
        min_value=Decimal("0.01"),
        widget=forms.NumberInput(attrs={"step": "0.01", "min": "0.01", "dir": "ltr"}),
    )
