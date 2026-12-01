from django import forms

from apps.core.fields import TomanField


class BidForm(forms.Form):
    amount = TomanField(
        label="مبلغ پیشنهادی (تومان)",
    )
