from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Count, Max
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from apps.auctions.forms import BidForm
from apps.auctions.models import Auction
from apps.auctions.services import finalize_if_due, get_auction_state, get_highest_bid

from .forms import ProductForm, ProductSearchForm
from .models import Product


def product_list_view(request):
    search_form = ProductSearchForm(request.GET or None)
    products_qs = (
        Product.objects.select_related("category", "seller", "auction", "order")
        .annotate(
            highest_bid=Max("auction__bids__amount"),
            bid_count=Count("auction__bids"),
        )
        .order_by("-created_at")
    )

    search_invalid = bool(request.GET) and not search_form.is_valid()
    raw_category = ""
    if search_invalid:
        # An invalid category must never silently drop every filter and expose
        # unrelated products.  Show the form error and an empty result set.
        raw_category = (request.GET.get("category") or "").strip()
        products_qs = products_qs.none()
    elif search_form.is_valid():
        query = (search_form.cleaned_data.get("q") or "").strip()
        category = search_form.cleaned_data.get("category")
        if query:
            products_qs = products_qs.filter(title__icontains=query)
        if category:
            products_qs = products_qs.filter(category=category)

    items = []
    for product in products_qs:
        auction_state = None
        if product.sale_type == Product.SaleType.AUCTION and hasattr(product, "auction"):
            auction_state = get_auction_state(product.auction)
        items.append({"product": product, "auction_state": auction_state})

    return render(
        request,
        "catalog/product_list.html",
        {
            "search_form": search_form,
            "items": items,
            "search_invalid": search_invalid,
            "raw_category": raw_category,
        },
    )


def product_detail_view(request, pk):
    product = get_object_or_404(
        Product.objects.select_related("category", "seller", "auction", "order"),
        pk=pk,
    )
    auction = getattr(product, "auction", None)
    if (
        auction is not None
        and auction.finalized_at is None
        and get_auction_state(auction).code == "ENDED_PENDING"
    ):
        # Finalize due auctions on read so the result and winner order appear
        # without an operator remembering to run a command.  The service is
        # idempotent and uses the same locks as bidding/editing.
        finalize_if_due(auction)
        product = Product.objects.select_related(
            "category", "seller", "auction", "order"
        ).get(pk=pk)
        auction = getattr(product, "auction", None)

    auction_state = None
    highest_bid = None
    bid_count = 0
    bid_form = None
    can_bid = False
    can_direct_purchase = False
    is_owner = request.user.is_authenticated and product.seller_id == request.user.id
    can_view_order = False

    order = getattr(product, "order", None)
    if order is not None and request.user.is_authenticated:
        can_view_order = request.user.id in {order.buyer_id, product.seller_id}

    can_finalize = False
    if product.sale_type == Product.SaleType.DIRECT:
        can_direct_purchase = (
            request.user.is_authenticated
            and not is_owner
            and product.is_available
            and order is None
        )
    elif auction is not None:
        auction_state = get_auction_state(auction)
        highest_bid = get_highest_bid(auction)
        bid_count = auction.bids.count()
        if request.user.is_authenticated and not is_owner and auction_state.code == "ACTIVE":
            can_bid = True
            bid_form = BidForm()
        can_finalize = (
            request.user.is_authenticated
            and (is_owner or request.user.is_staff)
            and auction_state.code == "ENDED_PENDING"
        )

    return render(
        request,
        "catalog/product_detail.html",
        {
            "product": product,
            "auction": auction,
            "auction_state": auction_state,
            "highest_bid": highest_bid,
            "bid_count": bid_count,
            "bid_form": bid_form,
            "can_bid": can_bid,
            "can_direct_purchase": can_direct_purchase,
            "can_finalize": can_finalize,
            "is_owner": is_owner,
            "order": order,
            "can_view_order": can_view_order,
        },
    )


@login_required
def product_create_view(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                with transaction.atomic():
                    product = form.save(commit=False)
                    product.seller = request.user
                    product.is_available = True
                    auction = None
                    if product.sale_type == Product.SaleType.AUCTION:
                        auction = Auction(
                            product=product,
                            start_at=form.parsed_start_at,
                            end_at=form.parsed_end_at,
                        )
                    form.validate_model_rules(product=product)
                    product.save()
                    if auction is not None:
                        auction.product = product
                        form.validate_model_rules(product=product, auction=auction)
                        auction.save()
                messages.success(request, "کالا با موفقیت ثبت شد.")
                return redirect("catalog:product_detail", pk=product.pk)
            except ValidationError:
                if not form.errors:
                    form.add_error(None, "ثبت کالا انجام نشد. لطفاً اطلاعات را بررسی و دوباره تلاش کنید.")
    else:
        form = ProductForm()
    return render(
        request,
        "catalog/product_form.html",
        {"form": form, "is_edit": False},
    )


@login_required
def product_edit_view(request, pk):
    product = get_object_or_404(Product.objects.select_related("auction"), pk=pk)
    if product.seller_id != request.user.id:
        return HttpResponseForbidden("شما اجازه ویرایش کالای کاربر دیگر را ندارید.")

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            bound_form = None
            try:
                with transaction.atomic():
                    locked_product = Product.objects.select_for_update().get(pk=product.pk)
                    bound_form = ProductForm(request.POST, request.FILES, instance=locked_product)
                    if not bound_form.is_valid():
                        form = bound_form
                        raise ValidationError("خطا در اعتبارسنجی فرم.")

                    updated_product = bound_form.save(commit=False)
                    updated_product.seller = request.user
                    auction = getattr(locked_product, "auction", None)

                    if updated_product.sale_type == Product.SaleType.AUCTION:
                        if auction is None:
                            auction = Auction(
                                product=updated_product,
                                start_at=bound_form.parsed_start_at,
                                end_at=bound_form.parsed_end_at,
                            )
                        else:
                            auction = Auction.objects.select_for_update().get(pk=auction.pk)
                            auction.start_at = bound_form.parsed_start_at
                            auction.end_at = bound_form.parsed_end_at

                    # Validate product conversion rules against the stored row
                    # before saving, so AUCTION -> DIRECT with bids/orders is
                    # still rejected.
                    try:
                        bound_form.validate_model_rules(product=updated_product)
                    except ValidationError:
                        form = bound_form
                        raise

                    # Then save the product inside the transaction: the
                    # Auction.product field uses limit_choices_to
                    # {"sale_type": "AUCTION"}, so validating a DIRECT -> AUCTION
                    # conversion before the row is updated would falsely reject
                    # it.  Any failure below rolls the whole block back.
                    updated_product.save()
                    if updated_product.sale_type == Product.SaleType.AUCTION and auction is not None:
                        try:
                            bound_form.validate_auction(auction)
                        except ValidationError:
                            form = bound_form
                            raise
                        auction.save()

                messages.success(request, "تغییرات کالا با موفقیت ذخیره شد.")
                return redirect("catalog:product_detail", pk=product.pk)
            except ValidationError:
                if bound_form is not None:
                    form = bound_form
                if not form.errors:
                    form.add_error(None, "ذخیره تغییرات انجام نشد. لطفاً اطلاعات را بررسی و دوباره تلاش کنید.")
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        "catalog/product_form.html",
        {"form": form, "is_edit": True, "product": product},
    )


@login_required
def my_products_view(request):
    products_qs = (
        Product.objects.filter(seller=request.user)
        .select_related("category", "auction", "order")
        .order_by("-created_at")
    )
    items = []
    for product in products_qs:
        auction_state = None
        if product.sale_type == Product.SaleType.AUCTION and hasattr(product, "auction"):
            auction_state = get_auction_state(product.auction)
        items.append({"product": product, "auction_state": auction_state})
    return render(request, "catalog/my_products.html", {"items": items})
