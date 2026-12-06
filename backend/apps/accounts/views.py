import json

from django.contrib.auth import get_user_model
from django.db import DatabaseError, IntegrityError, transaction
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .forms import RegistrationForm

User = get_user_model()


def serialize_safe_user(user) -> dict:
    """Serialize SafeUser payload per OpenAPI contract without internal username."""
    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "phone_number": user.phone_number,
        "date_joined": user.date_joined.isoformat(),
    }


def json_error(code: str, message: str, status: int, field_errors: dict | None = None) -> JsonResponse:
    """Build standard ErrorEnvelope JsonResponse (DEC-14 / DEC-31)."""
    return JsonResponse(
        {
            "data": None,
            "error": {"code": code, "message": message},
            "field_errors": field_errors or {},
        },
        status=status,
    )


@require_POST
def register_view(request):
    """OP-ACC-02: POST /api/v1/auth/register/ without auto-login (DEC-02)."""
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return json_error(
            code="FIELD_INVALID",
            message="Invalid JSON request body.",
            status=400,
        )

    if not isinstance(payload, dict):
        return json_error(
            code="FIELD_INVALID",
            message="JSON request body must be an object.",
            status=400,
        )

    form = RegistrationForm(data=payload)
    if not form.is_valid():
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=form.errors.get_json_data(),
        )

    try:
        with transaction.atomic():
            user = User.objects.create_user(
                email=form.cleaned_data["email"],
                phone_number=form.cleaned_data["phone_number"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                password=form.cleaned_data["password"],
            )
    except IntegrityError:
        return json_error(
            code="CONCURRENT_CONFLICT",
            message="This email or phone number is already registered.",
            status=409,
        )
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return JsonResponse(
        {
            "data": serialize_safe_user(user),
            "meta": None,
            "error": None,
        },
        status=201,
    )
