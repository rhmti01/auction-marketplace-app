from django.db import DatabaseError
from django.views.decorators.http import require_GET

from apps.core.api import json_error, json_success

from .models import Category


@require_GET
def category_list_view(request):
    """OP-CAT-01: Public read-only GET /api/v1/categories/ ordered by name."""
    try:
        categories = list(
            Category.objects.order_by("name").values("id", "name", "slug")
        )
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(categories, status=200)
