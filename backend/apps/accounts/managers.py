import re
import uuid

from django.contrib.auth.base_user import BaseUserManager

PHONE_NUMBER_PATTERN = re.compile(r"^[0-9]{11}$")


def normalize_email_address(email: str | None) -> str:
    """Trim surrounding whitespace and lowercase the full email address (DEC-21)."""
    if email is None:
        return ""
    return str(email).strip().lower()


def generate_internal_username() -> str:
    """Generate a unique internal-only username for AbstractUser compatibility."""
    return f"u_{uuid.uuid4().hex}"


def is_valid_phone_number(phone_number: str | None) -> bool:
    """Return True iff phone_number is exactly 11 ASCII digits (DEC-22)."""
    return isinstance(phone_number, str) and bool(PHONE_NUMBER_PATTERN.fullmatch(phone_number))


class CustomUserManager(BaseUserManager):
    """Custom manager for ``accounts.User`` implementing MCR-001 Strategy A."""

    @classmethod
    def normalize_email(cls, email: str | None) -> str:
        """Normalize email by trimming whitespace and lowercasing all characters."""
        return normalize_email_address(email)

    def _create_user(
        self,
        email: str,
        phone_number: str | None,
        first_name: str | None,
        last_name: str | None,
        password: str | None = None,
        *,
        allow_legacy_minimal: bool = False,
        **extra_fields,
    ):
        normalized_email = self.normalize_email(email)
        if not normalized_email:
            raise ValueError("The email address must be set.")

        # Never require or trust a user-facing username; always populate internally.
        has_legacy_username = "username" in extra_fields
        extra_fields.pop("username", None)
        internal_username = generate_internal_username()

        if (
            allow_legacy_minimal
            and has_legacy_username
            and phone_number is None
            and first_name is None
            and last_name is None
        ):
            clean_first_name = ""
            clean_last_name = ""
            clean_phone_number = None
        else:
            if not is_valid_phone_number(phone_number):
                raise ValueError("Phone number must be exactly 11 ASCII digits.")

            clean_first_name = (first_name or "").strip() if isinstance(first_name, str) else ""
            if not clean_first_name:
                raise ValueError("First name must be set.")

            clean_last_name = (last_name or "").strip() if isinstance(last_name, str) else ""
            if not clean_last_name:
                raise ValueError("Last name must be set.")

            clean_phone_number = phone_number

        user = self.model(
            username=internal_username,
            email=normalized_email,
            phone_number=clean_phone_number,
            first_name=clean_first_name,
            last_name=clean_last_name,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(
        self,
        email: str,
        phone_number: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        password: str | None = None,
        **extra_fields,
    ):
        """Create and save a standard user without a user-facing username."""
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        extra_fields.setdefault("is_active", True)
        return self._create_user(
            email=email,
            phone_number=phone_number,
            first_name=first_name,
            last_name=last_name,
            password=password,
            allow_legacy_minimal=True,
            **extra_fields,
        )

    def create_superuser(
        self,
        email: str,
        phone_number: str,
        first_name: str,
        last_name: str,
        password: str | None = None,
        **extra_fields,
    ):
        """Create and save a superuser without a user-facing username."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self._create_user(
            email=email,
            phone_number=phone_number,
            first_name=first_name,
            last_name=last_name,
            password=password,
            allow_legacy_minimal=False,
            **extra_fields,
        )
