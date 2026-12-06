from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm

from .models import User


class CustomUserCreationForm(AdminUserCreationForm):
    """Admin user creation form using email and phone_number instead of username."""

    class Meta(AdminUserCreationForm.Meta):
        model = User
        fields = ("email", "phone_number", "first_name", "last_name")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for required_field in ("email", "phone_number", "first_name", "last_name"):
            if required_field in self.fields:
                self.fields[required_field].required = True


class CustomUserChangeForm(UserChangeForm):
    """Admin user change form excluding internal-only username."""

    class Meta(UserChangeForm.Meta):
        model = User
        exclude = ("username",)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Django Admin configuration for MCR-001 Strategy A User model."""

    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User

    ordering = ("email",)
    list_display = ("email", "phone_number", "first_name", "last_name", "is_staff", "is_active")
    search_fields = ("email", "phone_number", "first_name", "last_name")

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("اطلاعات شخصی", {"fields": ("first_name", "last_name", "phone_number")}),
        (
            "دسترسی‌ها",
            {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")},
        ),
        ("تاریخ‌های مهم", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "phone_number",
                    "first_name",
                    "last_name",
                    "usable_password",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
