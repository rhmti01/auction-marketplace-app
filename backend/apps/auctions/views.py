from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Max
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BidForm
from .models import Auction
from .services import AuctionDomainError, get_auction_state, get_highest_bid, place_bid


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
            "order": order,
            "can_view_order": can_view_order,
        },
    )
