from django import forms


class DirectPurchaseConfirmForm(forms.Form):
    confirm = forms.BooleanField(
        label="تایید ثبت سفارش خرید مستقیم",
        required=True,
        initial=True,
        widget=forms.HiddenInput(),
    )
