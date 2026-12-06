from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

from .managers import is_valid_phone_number, normalize_email_address


class EmailOrPhoneBackend(ModelBackend):
    """Authenticate active users via normalized email or 11-digit ASCII phone_number (DEC-01)."""

    def authenticate(self, request, username=None, password=None, identifier=None, **kwargs):
        raw_identifier = identifier if identifier is not None else username
        if not isinstance(raw_identifier, str) or password is None:
            return None

        user_model = get_user_model()
        lookup_kwargs = None

        if "@" in raw_identifier:
            normalized_email = normalize_email_address(raw_identifier)
            if normalized_email:
                lookup_kwargs = {"email": normalized_email}
        elif is_valid_phone_number(raw_identifier):
            lookup_kwargs = {"phone_number": raw_identifier}

        if lookup_kwargs is None:
            return None

        try:
            user = user_model._default_manager.get(**lookup_kwargs)
        except user_model.DoesNotExist:
            # Run the default password hasher to reduce timing differences.
            user_model().set_password(password)
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
