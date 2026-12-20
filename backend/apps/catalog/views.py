from django.core.exceptions import ValidationError
from django.db import DatabaseError, transaction
from django.views.decorators.http import require_GET, require_POST

from apps.core.api import api_login_required, json_error, json_success, parse_json_object

from .forms import ProductCreateForm
from .models import Category, Product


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


def serialize_product_detail(product: Product, request_user=None) -> dict:
    """Serialize ProductDetail matching docs/contracts/openapi.yaml."""
    is_owner = bool(
        request_user is not None
        and getattr(request_user, "is_authenticated", False)
        and product.seller_id == request_user.id
    )
    can_direct_purchase = bool(
        product.sale_type == Product.SaleType.DIRECT
        and product.is_available
        and not is_owner
    )

    category_payload = (
        {
            "id": product.category.id,
            "name": product.category.name,
            "slug": product.category.slug,
        }
        if product.category is not None
        else None
    )

    return {
        "id": product.id,
        "title": product.title,
        "description": product.description,
        "price": int(product.price),
        "image_url": product.image.url if product.image else None,
        "category": category_payload,
        "sale_type": product.sale_type,
        "is_available": product.is_available,
        "created_at": product.created_at.isoformat(),
        "updated_at": product.updated_at.isoformat(),
        "seller": {
            "id": product.seller.id,
            "first_name": product.seller.first_name,
            "last_name": product.seller.last_name,
        },
        "capabilities": {
            "is_owner": is_owner,
            "can_edit": is_owner and product.is_available,
            "can_direct_purchase": can_direct_purchase,
            "can_bid": False,
        },
        "edit_locks": {
            "sale_type_locked": False,
            "price_locked": False,
            "seller_locked": True,
            "schedule_locked": False,
        },
        "auction": None,
    }


@require_POST
@api_login_required
def product_list_create_view(request):
    """OP-CAT-03: POST /api/v1/products/ with multipart/form-data or JSON."""
    content_type = (request.content_type or "").lower()
    if content_type.startswith("application/json"):
        payload, error_response = parse_json_object(request)
        if error_response is not None:
            return error_response
        form = ProductCreateForm(data=payload)
    else:
        form = ProductCreateForm(data=request.POST, files=request.FILES)

    if not form.is_valid():
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=form.errors.get_json_data(),
        )

    try:
        with transaction.atomic():
            product = form.save(commit=False)
            product.seller = request.user
            product.is_available = True
            product.full_clean()
            product.save()
    except ValidationError as exc:
        return json_error(
            code="FIELD_INVALID",
            message="Please correct the highlighted fields.",
            status=400,
            field_errors=exc.message_dict if hasattr(exc, "message_dict") else {},
        )
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(serialize_product_detail(product, request.user), status=201)
