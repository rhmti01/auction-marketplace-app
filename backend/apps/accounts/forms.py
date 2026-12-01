from django import forms
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label="ایمیل", required=True)
    first_name = forms.CharField(label="نام", max_length=150, required=False)
    last_name = forms.CharField(label="نام خانوادگی", max_length=150, required=False)
    phone_number = forms.CharField(label="شماره تماس (اختیاری)", max_length=15, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "first_name", "last_name", "phone_number")

    def clean_email(self):
        email = (self.cleaned_data.get("email") or "").strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("این ایمیل قبلاً ثبت شده است.")
        return email

    def clean_phone_number(self):
        phone = (self.cleaned_data.get("phone_number") or "").strip()
        if not phone:
            return None
        if User.objects.filter(phone_number=phone).exists():
            raise forms.ValidationError("این شماره تماس قبلاً ثبت شده است.")
        return phone


class EmailLoginForm(forms.Form):
    email = forms.EmailField(label="ایمیل", required=True)
    password = forms.CharField(
        label="رمز عبور",
        strip=False,
        widget=forms.PasswordInput,
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        email = (cleaned_data.get("email") or "").strip().lower()
        password = cleaned_data.get("password")
        if email and password:
            matched_user = User.objects.filter(email__iexact=email).first()
            if matched_user is not None:
                self.user_cache = authenticate(
                    self.request,
                    username=matched_user.username,
                    password=password,
                )
            if self.user_cache is None or not self.user_cache.is_active:
                raise forms.ValidationError("ایمیل یا رمز عبور نامعتبر است.")
        return cleaned_data

    def get_user(self):
        return self.user_cache
