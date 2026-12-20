from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db import DatabaseError, transaction
from django.utils import timezone
from django.views.decorators.http import require_GET, require_http_methods

from apps.core.api import api_login_required, json_error, json_success, parse_json_object

from .forms import ProductCreateForm, ProductUpdateForm
from .models import Category, Product


def compute_product_edit_locks(product: Product) -> dict:
    """Compute server-authoritative edit-lock flags (DEC-07, DEC-08, BR-11, BR-12)."""
    has_order = getattr(product, "order", None) is not None
    auction = getattr(product, "auction", None)
    has_auction = auction is not None
    has_bids = has_auction and auction.bids.exists()
    auction_started = has_auction and auction.start_at <= timezone.now()

    return {
        "sale_type_locked": has_order or has_auction,
        "price_locked": has_order or has_bids or auction_started,
        "seller_locked": True,
        "schedule_locked": has_order or has_bids or auction_started,
    }


def _serialize_category(category: Category | None) -> dict | None:
    if category is None:
        return None
    return {
        "id": category.id,
        "name": category.name,
        "slug": category.slug,
    }


def serialize_seller_product_item(product: Product) -> dict:
    """Serialize SellerProductItem for OP-CAT-04."""
    return {
        "id": product.id,
        "title": product.title,
        "price": int(product.price),
        "image_url": product.image.url if product.image else None,
        "category": _serialize_category(product.category),
        "sale_type": product.sale_type,
        "is_available": product.is_available,
        "created_at": product.created_at.isoformat(),
        "updated_at": product.updated_at.isoformat(),
        "edit_locks": compute_product_edit_locks(product),
    }


def serialize_product_card(product: Product) -> dict:
    """Serialize ProductCard for OP-CAT-02 without leaking seller PII (DEC-26)."""
    return {
        "id": product.id,
        "title": product.title,
        "price": int(product.price),
        "image_url": product.image.url if product.image else None,
        "category": _serialize_category(product.category),
        "sale_type": product.sale_type,
        "is_available": product.is_available,
        "created_at": product.created_at.isoformat(),
        "auction_summary": None,
    }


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

    return {
        "id": product.id,
        "title": product.title,
        "description": product.description,
        "price": int(product.price),
        "image_url": product.image.url if product.image else None,
        "category": _serialize_category(product.category),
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
        "edit_locks": compute_product_edit_locks(product),
        "auction": None,
    }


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


def _parse_pagination_params(request) -> tuple[int, int] | None:
    try:
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 12))
    except (TypeError, ValueError):
        return None
    if page < 1 or page_size < 1 or page_size > 48:
        return None
    return page, page_size


@require_GET
@api_login_required
def seller_products_view(request):
    """OP-CAT-04: GET /api/v1/products/mine/ filtered strictly by request.user."""
    pagination = _parse_pagination_params(request)
    if pagination is None:
        return json_error(
            code="FIELD_INVALID",
            message="Invalid pagination parameters.",
            status=400,
        )
    page_num, page_size = pagination

    try:
        queryset = (
            Product.objects.filter(seller_id=request.user.id)
            .select_related("category", "seller", "order", "auction")
            .order_by("-created_at")
        )
        paginator = Paginator(queryset, page_size)
        if page_num > paginator.num_pages and paginator.count > 0:
            items = []
        else:
            page_obj = paginator.get_page(page_num)
            items = [serialize_seller_product_item(p) for p in page_obj.object_list]
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(
        items,
        meta={
            "page": page_num,
            "page_size": page_size,
            "total_items": paginator.count,
            "total_pages": paginator.num_pages,
        },
        status=200,
    )


@require_http_methods(["GET", "POST"])
def product_list_create_view(request):
    """OP-CAT-02 (GET) & OP-CAT-03 (POST) /api/v1/products/."""
    if request.method == "GET":
        return _product_list_get(request)
    return _product_create_post(request)


def _product_list_get(request):
    """OP-CAT-02: Public GET /api/v1/products/ with search, category slug, and pagination."""
    pagination = _parse_pagination_params(request)
    if pagination is None:
        return json_error(
            code="FIELD_INVALID",
            message="Invalid pagination parameters.",
            status=400,
        )
    page_num, page_size = pagination

    search = (request.GET.get("search") or "").strip()
    category_slug = (request.GET.get("category") or "").strip()

    if len(search) > 200 or len(category_slug) > 120:
        return json_error(
            code="FIELD_INVALID",
            message="Invalid filter parameters.",
            status=400,
        )

    try:
        queryset = (
            Product.objects.filter(is_available=True)
            .select_related("category", "seller")
            .order_by("-created_at")
        )
        if search:
            queryset = queryset.filter(title__icontains=search)
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        paginator = Paginator(queryset, page_size)
        if page_num > paginator.num_pages and paginator.count > 0:
            items = []
        else:
            page_obj = paginator.get_page(page_num)
            items = [serialize_product_card(p) for p in page_obj.object_list]
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    return json_success(
        items,
        meta={
            "page": page_num,
            "page_size": page_size,
            "total_items": paginator.count,
            "total_pages": paginator.num_pages,
        },
        status=200,
    )


@api_login_required
def _product_create_post(request):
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


@require_http_methods(["GET", "PATCH", "POST"])
def product_detail_update_view(request, product_id: int):
    """OP-CAT-05 (GET) & OP-CAT-06 (PATCH/POST) /api/v1/products/{product_id}/."""
    if request.method == "GET":
        return _product_detail_get(request, product_id)
    return _product_detail_patch(request, product_id)


def _product_detail_get(request, product_id: int):
    """OP-CAT-05: Public GET /api/v1/products/{product_id}/ with safe seller DTO."""
    try:
        product = (
            Product.objects.select_related("category", "seller", "auction", "order")
            .filter(pk=product_id)
            .first()
        )
    except DatabaseError:
        return json_error(
            code="DATABASE_FAILURE",
            message="An unexpected server error occurred. Please try again.",
            status=500,
        )

    if product is None:
        return json_error(
            code="RESOURCE_NOT_FOUND",
            message="Product not found.",
            status=404,
        )

    return json_success(serialize_product_detail(product, request.user), status=200)


@api_login_required
def _product_detail_patch(request, product_id: int):
    """OP-CAT-06: PATCH/POST /api/v1/products/{product_id}/ with row-locked immutability."""
    content_type = (request.content_type or "").lower()
    if content_type.startswith("application/json"):
        payload, error_response = parse_json_object(request)
        if error_response is not None:
            return error_response
        data = payload
        files = None
    else:
        data = request.POST
        files = request.FILES

    try:
        with transaction.atomic():
            product = (
                Product.objects.select_for_update(of=("self",))
                .select_related("category", "seller")
                .filter(pk=product_id)
                .first()
            )
            if product is None:
                return json_error(
                    code="RESOURCE_NOT_FOUND",
                    message="Product not found.",
                    status=404,
                )

            if product.seller_id != request.user.id:
                return json_error(
                    code="PERMISSION_DENIED",
                    message="You do not have permission to edit this product.",
                    status=403,
                )

            form = ProductUpdateForm(product=product, data=data, files=files)
            if not form.is_valid():
                return json_error(
                    code="FIELD_INVALID",
                    message="Please correct the highlighted fields.",
                    status=400,
                    field_errors=form.errors.get_json_data(),
                )

            locks = compute_product_edit_locks(product)
            if "price" in data and form.cleaned_data["price"] != product.price and locks["price_locked"]:
                return json_error(
                    code="FIELD_INVALID",
                    message="Please correct the highlighted fields.",
                    status=400,
                    field_errors={
                        "price": [
                            {
                                "message": "پس از شروع مزایده یا ثبت پیشنهاد یا سفارش، قیمت قابل تغییر نیست.",
                                "code": "locked",
                            }
                        ]
                    },
                )

            if "title" in data:
                product.title = form.cleaned_data["title"]
            if "description" in data:
                product.description = form.cleaned_data["description"]
            if "price" in data:
                product.price = form.cleaned_data["price"]
            if "sale_type" in data:
                product.sale_type = form.cleaned_data["sale_type"]
            if "category" in data:
                product.category = form.cleaned_data["category"]
            if form.cleaned_data.get("remove_image"):
                product.image = None
            elif form.cleaned_data.get("image") is not None:
                product.image = form.cleaned_data["image"]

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

    return json_success(serialize_product_detail(product, request.user), status=200)