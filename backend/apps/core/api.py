import json
from functools import wraps

from django.http import JsonResponse
from django.views.csrf import csrf_failure as default_csrf_failure


def json_success(data, *, meta=None, status: int = 200) -> JsonResponse:
    """Build standard success JsonResponse envelope (DEC-31)."""
    return JsonResponse(
        {
            "data": data,
            "meta": meta,
            "error": None,
        },
        status=status,
    )


def json_error(
    code: str,
    message: str,
    *,
    status: int,
    field_errors: dict | None = None,
) -> JsonResponse:
    """Build standard ErrorEnvelope JsonResponse (DEC-14 / DEC-31)."""
    return JsonResponse(
        {
            "data": None,
            "error": {"code": code, "message": message},
            "field_errors": field_errors or {},
        },
        status=status,
    )


def parse_json_object(request):
    """Parse a UTF-8 JSON request body and ensure it is a JSON object."""
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, json_error(
            code="FIELD_INVALID",
            message="Invalid JSON request body.",
            status=400,
        )

    if not isinstance(payload, dict):
        return None, json_error(
            code="FIELD_INVALID",
            message="JSON request body must be an object.",
            status=400,
        )

    return payload, None


def api_login_required(view_func):
    """Require an authenticated active user and return JSON 401 instead of HTML 302."""

    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        user = getattr(request, "user", None)
        if not (user is not None and user.is_authenticated and user.is_active):
            return json_error(
                code="AUTH_REQUIRED",
                message="Authentication credentials were not provided.",
                status=401,
            )
        return view_func(request, *args, **kwargs)

    return _wrapped


def api_csrf_failure(request, reason=""):
    """Return JSON 403 PERMISSION_DENIED for /api/ routes; preserve default /admin/ HTML."""
    if request.path.startswith("/api/"):
        return json_error(
            code="PERMISSION_DENIED",
            message="CSRF verification failed or permission denied.",
            status=403,
        )
    return default_csrf_failure(request, reason=reason)
