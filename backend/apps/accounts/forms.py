from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .managers import is_valid_phone_number, normalize_email_address

User = get_user_model()


class RegistrationForm(forms.Form):
    """Validation form for OP-ACC-02 user registration (MCR-001 Strategy A)."""

    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(max_length=254, required=True)
    phone_number = forms.CharField(
        min_length=11,
        max_length=11,
        required=True,
        strip=False,
    )
    password = forms.CharField(min_length=8, required=True, strip=False)
    password_confirmation = forms.CharField(min_length=8, required=True, strip=False)

    def clean_first_name(self):
        value = (self.cleaned_data.get("first_name") or "").strip()
        if not value:
            raise ValidationError("نام الزامی است.", code="required")
        return value

    def clean_last_name(self):
        value = (self.cleaned_data.get("last_name") or "").strip()
        if not value:
            raise ValidationError("نام خانوادگی الزامی است.", code="required")
        return value

    def clean_email(self):
        raw_email = self.cleaned_data.get("email")
        normalized = normalize_email_address(raw_email)
        if not normalized:
            raise ValidationError("ایمیل الزامی است.", code="required")
        if User.objects.filter(email=normalized).exists():
            raise ValidationError("این ایمیل قبلاً ثبت شده است.", code="unique")
        return normalized

    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number")
        if not is_valid_phone_number(phone):
            raise ValidationError(
                "Phone number must be exactly 11 ASCII digits.",
                code="invalid",
            )
        if User.objects.filter(phone_number=phone).exists():
            raise ValidationError("این شماره تماس قبلاً ثبت شده است.", code="unique")
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirmation = cleaned_data.get("password_confirmation")

        if password and password_confirmation and password != password_confirmation:
            self.add_error(
                "password_confirmation",
                ValidationError("تکرار رمز عبور با رمز عبور مطابقت ندارد.", code="password_mismatch"),
            )

        if password:
            candidate = User(
                first_name=cleaned_data.get("first_name", ""),
                last_name=cleaned_data.get("last_name", ""),
                email=cleaned_data.get("email", ""),
                phone_number=cleaned_data.get("phone_number"),
            )
            try:
                validate_password(password, user=candidate)
            except ValidationError as exc:
                self.add_error("password", exc)

        return cleaned_data


class LoginForm(forms.Form):
    """Validation form for OP-ACC-03 session login (DEC-01)."""

    identifier = forms.CharField(max_length=254, required=True, strip=False)
    password = forms.CharField(min_length=1, required=True, strip=False)

    def clean_identifier(self):
        value = self.cleaned_data.get("identifier") or ""
        if not value.strip():
            raise ValidationError("ایمیل یا شماره تماس الزامی است.", code="required")
        return value


class ProfileUpdateForm(forms.Form):
    """Validation form for OP-ACC-06 profile update (DEC-03: first_name/last_name only)."""

    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)

    def clean_first_name(self):
        value = (self.cleaned_data.get("first_name") or "").strip()
        if not value:
            raise ValidationError("نام الزامی است.", code="required")
        return value

    def clean_last_name(self):
        value = (self.cleaned_data.get("last_name") or "").strip()
        if not value:
            raise ValidationError("نام خانوادگی الزامی است.", code="required")
        return value


class PasswordChangeApiForm(forms.Form):
    """Validation form for OP-ACC-07 authenticated password change (DEC-04 / DEC-PWD-01)."""

    current_password = forms.CharField(min_length=1, required=True, strip=False)
    new_password = forms.CharField(min_length=8, required=True, strip=False)
    new_password_confirmation = forms.CharField(min_length=8, required=True, strip=False)

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_current_password(self):
        current_password = self.cleaned_data.get("current_password") or ""
        if not self.user.check_password(current_password):
            raise ValidationError("رمز عبور فعلی نادرست است.", code="invalid_password")
        return current_password

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get("new_password")
        new_password_confirmation = cleaned_data.get("new_password_confirmation")

        if (
            new_password
            and new_password_confirmation
            and new_password != new_password_confirmation
        ):
            self.add_error(
                "new_password_confirmation",
                ValidationError(
                    "تکرار رمز عبور جدید با رمز عبور جدید مطابقت ندارد.",
                    code="password_mismatch",
                ),
            )

        if new_password:
            try:
                validate_password(new_password, user=self.user)
            except ValidationError as exc:
                self.add_error("new_password", exc)

        return cleaned_data
