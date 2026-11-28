from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    # فیلدهای پایه مانند username, email, first_name, last_name, password در AbstractUser وجود دارند.
    email = models.EmailField("email address", unique=True)
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        unique=True,
        verbose_name="شماره تماس"
    )

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"

    def __str__(self):
        return self.username
