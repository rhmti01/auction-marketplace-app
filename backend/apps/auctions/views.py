from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Max
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BidForm
from .models import Auction
from .services import (
    AuctionDomainError,
    finalize_auction,
    finalize_if_due,
    get_auction_state,
    get_highest_bid,
    place_bid,
)


@login_required
@require_POST
def finalize_auction_view(request, auction_id):
    auction = get_object_or_404(
        Auction.objects.select_related("product", "product__seller"),
        pk=auction_id,
    )
    is_seller = request.user.id == auction.product.seller_id
    if not (is_seller or request.user.is_staff):
        return HttpResponseForbidden("تنها فروشنده یا مدیر می‌تواند نتیجه مزایده را نهایی کند.")

    try:
        auction, order = finalize_auction(auction_id=auction.id)
    except AuctionDomainError as exc:
        messages.error(request, str(exc))
    else:
        if order is None:
            messages.success(request, "مزایده بدون برنده نهایی شد و سفارشی ایجاد نشد.")
        else:
            messages.success(
                request,
                f"مزایده نهایی شد. سفارش #{order.pk} برای برنده ثبت شد.",
            )
    return redirect("catalog:product_detail", pk=auction.product_id)


@login_required
@require_POST
def place_bid_view(request, auction_id):
    auction = get_object_or_404(Auction.objects.select_related("product"), pk=auction_id)
    form = BidForm(request.POST)
    if not form.is_valid():
        for errors in form.errors.values():
            for err in errors:
                messages.error(request, err)
        return redirect("catalog:product_detail", pk=auction.product_id)

    try:
        place_bid(
            auction_id=auction.id,
            bidder=request.user,
            amount=form.cleaned_data["amount"],
        )
        messages.success(request, "پیشنهاد قیمت شما با موفقیت ثبت شد.")
    except AuctionDomainError as exc:
        messages.error(request, str(exc))

    return redirect("catalog:product_detail", pk=auction.product_id)


@login_required
def my_auctions_view(request):
    auctions_qs = (
        Auction.objects.filter(product__seller=request.user)
        .select_related("product", "product__category")
        .annotate(
            highest_bid=Max("bids__amount"),
            bid_count=Count("bids"),
        )
        .order_by("-end_at")
    )
    items = [
        {"auction": auction, "state": get_auction_state(auction)}
        for auction in auctions_qs
    ]
    return render(request, "auctions/my_auctions.html", {"items": items})


def auction_bids_view(request, auction_id):
    auction = get_object_or_404(
        Auction.objects.select_related("product", "product__seller", "product__order", "product__order__buyer"),
        pk=auction_id,
    )
    if (
        auction.finalized_at is None
        and get_auction_state(auction).code == "ENDED_PENDING"
    ):
        # Result pages finalize due auctions on read, mirroring the product
        # detail page.  No cron or forgotten operator step is required.
        finalize_if_due(auction)
        auction = Auction.objects.select_related(
            "product", "product__seller", "product__order", "product__order__buyer"
        ).get(pk=auction_id)
    state = get_auction_state(auction)
    highest_bid = get_highest_bid(auction)
    is_seller = request.user.is_authenticated and request.user.id == auction.product.seller_id
    is_staff = request.user.is_authenticated and request.user.is_staff

    raw_bids = auction.bids.select_related("bidder").order_by("-amount", "created_at", "id")
    bids_rows = []
    for bid in raw_bids:
        is_own_bid = request.user.is_authenticated and bid.bidder_id == request.user.id
        if is_seller or is_staff or is_own_bid:
            bidder_label = bid.bidder.username
        else:
            bidder_label = f"پیشنهاددهنده #{bid.bidder_id}"
        bids_rows.append(
            {
                "bid": bid,
                "bidder_label": bidder_label,
                "is_own_bid": is_own_bid,
            }
        )

    order = getattr(auction.product, "order", None)
    can_view_order = (
        order is not None
        and request.user.is_authenticated
        and request.user.id in {order.buyer_id, auction.product.seller_id}
    )
    can_finalize = (
        request.user.is_authenticated
        and (is_seller or is_staff)
        and state.code == "ENDED_PENDING"
    )

    return render(
        request,
        "auctions/auction_bids.html",
        {
            "auction": auction,
            "product": auction.product,
            "state": state,
            "highest_bid": highest_bid,
            "bids_rows": bids_rows,
            "is_seller": is_seller,
            "can_finalize": can_finalize,
            "order": order,
            "can_view_order": can_view_order,
        },
    )
