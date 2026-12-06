from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.db.models.functions import Lower

from .managers import (
    CustomUserManager,
    generate_internal_username,
    is_valid_phone_number,
    normalize_email_address,
)


class User(AbstractUser):
    """Custom user model using email as USERNAME_FIELD per MCR-001 Strategy A."""

    email = models.EmailField("email address", unique=True)
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        unique=True,
        verbose_name="شماره تماس",
    )

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name", "phone_number"]

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"
        constraints = [
            models.CheckConstraint(
                condition=Q(phone_number__isnull=True) | Q(phone_number__regex=r"^[0-9]{11}$"),
                name="check_user_phone_number_format",
            ),
            models.CheckConstraint(
                condition=Q(email=Lower("email")),
                name="check_user_email_normalized",
            ),
        ]

    def clean(self):
        """Enforce DEC-03, DEC-21, and DEC-22 identity validation rules."""
        self.email = normalize_email_address(self.email)
        if isinstance(self.first_name, str):
            self.first_name = self.first_name.strip()
        if isinstance(self.last_name, str):
            self.last_name = self.last_name.strip()
        if not self.username:
            self.username = generate_internal_username()

        super().clean()

        errors = {}
        if not self.first_name:
            errors["first_name"] = "نام الزامی است."
        if not self.last_name:
            errors["last_name"] = "نام خانوادگی الزامی است."
        if not is_valid_phone_number(self.phone_number):
            errors["phone_number"] = "شماره تماس باید دقیقاً ۱۱ رقم انگلیسی باشد."

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        """Normalize identity fields and ensure an internal username is set."""
        if self.email:
            self.email = normalize_email_address(self.email)
        if isinstance(self.first_name, str):
            self.first_name = self.first_name.strip()
        if isinstance(self.last_name, str):
            self.last_name = self.last_name.strip()
        if not self.username:
            self.username = generate_internal_username()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email
