from django.contrib.auth import (
    authenticate,
    get_user_model,
    login,
    logout,
    update_session_auth_hash,
)
from django.db import DatabaseError, IntegrityError, transaction
from django.middleware.csrf import get_token, rotate_token
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from apps.core.api import api_login_required, json_error, json_success, parse_json_object

from .forms import (
    LoginForm,
    PasswordChangeApiForm,
    ProfileUpdateForm,
    RegistrationForm,
)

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


@require_GET
def csrf_view(request):
    """OP-ACC-01: GET /api/v1/auth/csrf/ to issue CSRF cookie and return session status."""
    get_token(request)
    user = getattr(request, "user", None)
    if user is not None and user.is_authenticated and user.is_active:
        return json_success(
            {
                "authenticated": True,
                "user": serialize_safe_user(user),
            },
            status=200,
        )
    return json_success(
        {
            "authenticated": False,
            "user": None,
        },
        status=200,
    )


@require_POST
def register_view(request):
    """OP-ACC-02: POST /api/v1/auth/register/ without auto-login (DEC-02)."""
    payload, error_response = parse_json_object(request)
    if error_response is not None:
        return error_response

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

    return json_success(serialize_safe_user(user), status=201)


@require_POST
def login_view(request):
    """OP-ACC-03: POST /api/v1/auth/login/ using EmailOrPhoneBackend and session login."""
    payload, error_response = parse_json_object(request)
    if error_response is not None:
        return error_response

    form = LoginForm(data=payload)
    if not form.is_valid():
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=form.errors.get_json_data(),
        )

    try:
        user = authenticate(
            request,
            identifier=form.cleaned_data["identifier"],
            password=form.cleaned_data["password"],
        )
        if user is None:
            return json_error(
                code="AUTH_INVALID",
                message="Invalid login credentials.",
                status=401,
            )
        # Django's login() rotates the CSRF token internally.
        login(request, user)
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(serialize_safe_user(user), status=200)


@require_POST
@api_login_required
def logout_view(request):
    """OP-ACC-04: POST /api/v1/auth/logout/ to terminate authenticated session."""
    try:
        logout(request)
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success({"logged_out": True}, status=200)


@require_http_methods(["GET", "PATCH"])
@api_login_required
def me_view(request):
    """OP-ACC-05 (GET) & OP-ACC-06 (PATCH): /api/v1/auth/me/ on request.user."""
    if request.method == "GET":
        return json_success(serialize_safe_user(request.user), status=200)

    payload, error_response = parse_json_object(request)
    if error_response is not None:
        return error_response

    form = ProfileUpdateForm(data=payload)
    if not form.is_valid():
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=form.errors.get_json_data(),
        )

    try:
        with transaction.atomic():
            request.user.first_name = form.cleaned_data["first_name"]
            request.user.last_name = form.cleaned_data["last_name"]
            request.user.save(update_fields=["first_name", "last_name"])
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(serialize_safe_user(request.user), status=200)


@require_POST
@api_login_required
def password_change_view(request):
    """OP-ACC-07: POST /api/v1/auth/password/change/ with session hash update and CSRF rotation."""
    payload, error_response = parse_json_object(request)
    if error_response is not None:
        return error_response

    form = PasswordChangeApiForm(user=request.user, data=payload)
    if not form.is_valid():
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=form.errors.get_json_data(),
        )

    try:
        with transaction.atomic():
            request.user.set_password(form.cleaned_data["new_password"])
            request.user.save(update_fields=["password"])
            update_session_auth_hash(request, request.user)
            rotate_token(request)
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success({"password_changed": True}, status=200)
