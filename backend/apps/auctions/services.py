from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from apps.auctions.models import Auction, Bid
from apps.catalog.models import Product
from apps.orders.models import Order
from apps.orders.services import create_auction_order


class AuctionDomainError(Exception):
    """Domain error raised on invalid bid or finalization preconditions."""


@dataclass(frozen=True)
class AuctionStateInfo:
    code: str
    label: str
    badge_class: str


def get_highest_bid(auction: Auction) -> Bid | None:
    """Return the highest valid bid deterministically (-amount, created_at, id)."""
    return auction.bids.select_related("bidder").order_by("-amount", "created_at", "id").first()


def _lock_product_and_auction(*, auction_id: int) -> tuple[Auction, Product]:
    """Lock Product first, then Auction.

    All write paths (edit, bid, finalize) use this order.  Locking the product
    row first prevents the classic deadlock where a seller edit locks
    Product -> Auction while a bid/finalize locks Auction -> Product.
    """
    product_id = (
        Auction.objects.filter(pk=auction_id)
        .values_list("product_id", flat=True)
        .first()
    )
    if product_id is None:
        raise AuctionDomainError("مزایده مورد نظر یافت نشد.")

    product = Product.objects.select_for_update().filter(pk=product_id).first()
    if product is None:
        raise AuctionDomainError("کالای مربوط به این مزایده یافت نشد.")

    auction = (
        Auction.objects.select_for_update()
        .select_related("product", "product__seller")
        .filter(pk=auction_id)
        .first()
    )
    if auction is None:
        raise AuctionDomainError("مزایده مورد نظر یافت نشد.")
    auction.product = product
    return auction, product


def get_auction_state(auction: Auction, *, now=None) -> AuctionStateInfo:
    """Compute the logical auction state dynamically from server time and DB state."""
    current_time = now or timezone.now()
    if auction.finalized_at is not None:
        has_order = Order.objects.filter(product_id=auction.product_id).exists()
        if has_order:
            return AuctionStateInfo(
                code="FINISHED_WITH_WINNER",
                label="پایان‌یافته با برنده",
                badge_class="badge-success",
            )
        return AuctionStateInfo(
            code="FINISHED_NO_WINNER",
            label="پایان‌یافته بدون برنده",
            badge_class="badge-muted",
        )
    if current_time < auction.start_at:
        return AuctionStateInfo(
            code="NOT_STARTED",
            label="شروع نشده",
            badge_class="badge-muted",
        )
    if auction.start_at <= current_time < auction.end_at and auction.product.is_available:
        return AuctionStateInfo(
            code="ACTIVE",
            label="در حال برگزاری",
            badge_class="badge-auction",
        )
    if current_time >= auction.end_at:
        return AuctionStateInfo(
            code="ENDED_PENDING",
            label="پایان مهلت (در انتظار نهایی‌سازی)",
            badge_class="badge-danger",
        )
    return AuctionStateInfo(
        code="UNAVAILABLE",
        label="غیرفعال",
        badge_class="badge-muted",
    )


def place_bid(*, auction_id: int, bidder, amount: Decimal) -> Bid:
    """Atomically lock the auction row and place a validated bid."""
    if not bidder or not bidder.is_authenticated or not bidder.is_active:
        raise AuctionDomainError("برای ثبت پیشنهاد ابتدا وارد حساب کاربری خود شوید.")

    with transaction.atomic():
        auction, product = _lock_product_and_auction(auction_id=auction_id)
        if product.sale_type != Product.SaleType.AUCTION:
            raise AuctionDomainError("این کالا برای مزایده عرضه نشده است.")
        if product.seller_id == bidder.id:
            raise AuctionDomainError("فروشنده نمی‌تواند روی کالای متعلق به خود پیشنهاد ثبت کند.")
        if auction.finalized_at is not None:
            raise AuctionDomainError("این مزایده قبلاً نهایی شده است.")
        if not product.is_available:
            raise AuctionDomainError("این کالا در حال حاضر در دسترس نیست.")

        now = timezone.now()
        if now < auction.start_at:
            raise AuctionDomainError("مزایده هنوز شروع نشده است.")
        if now >= auction.end_at:
            raise AuctionDomainError("مهلت ثبت پیشنهاد در این مزایده به پایان رسیده است.")

        highest_bid = get_highest_bid(auction)
        if highest_bid is None:
            if amount < product.price:
                raise AuctionDomainError(
                    f"مبلغ اولین پیشنهاد نمی‌تواند از قیمت پایه ({product.price}) کمتر باشد."
                )
        elif amount <= highest_bid.amount:
            raise AuctionDomainError(
                f"مبلغ پیشنهادی باید از بالاترین پیشنهاد فعلی ({highest_bid.amount}) بیشتر باشد."
            )

        bid = Bid(auction=auction, bidder=bidder, amount=amount)
        bid.full_clean()
        bid.save()
        return bid


def finalize_auction(*, auction_id: int) -> tuple[Auction, Order | None]:
    """Atomically and idempotently finalize a due auction."""
    with transaction.atomic():
        auction, product = _lock_product_and_auction(auction_id=auction_id)
        if product.sale_type != Product.SaleType.AUCTION:
            raise AuctionDomainError("این کالا از نوع مزایده نیست.")

        if auction.finalized_at is not None:
            existing_order = Order.objects.filter(product_id=product.id).first()
            return auction, existing_order

        now = timezone.now()
        if now < auction.end_at:
            raise AuctionDomainError("مزایده هنوز به زمان پایان نرسیده است.")

        existing_order = Order.objects.filter(product_id=product.id).first()
        if existing_order is not None:
            auction.finalized_at = now
            auction.save(update_fields=["finalized_at"])
            if product.is_available:
                product.is_available = False
                product.save(update_fields=["is_available", "updated_at"])
            return auction, existing_order

        highest_bid = get_highest_bid(auction)
        order = None
        if highest_bid is not None:
            order = create_auction_order(auction=auction, winning_bid=highest_bid)

        product.is_available = False
        product.save(update_fields=["is_available", "updated_at"])

        auction.finalized_at = now
        auction.save(update_fields=["finalized_at"])
        return auction, order


def finalize_if_due(auction: Auction) -> tuple[Auction, Order | None]:
    """Finalize a due auction on read, without requiring an operator step.

    Safe to call on every page view: ``finalize_auction`` is idempotent and
    serialized with the same Product -> Auction lock order as bids/edit.
    """
    if auction.finalized_at is not None:
        return auction, Order.objects.filter(product_id=auction.product_id).first()
    if get_auction_state(auction).code != "ENDED_PENDING":
        return auction, Order.objects.filter(product_id=auction.product_id).first()
    try:
        return finalize_auction(auction_id=auction.pk)
    except AuctionDomainError:
        auction.refresh_from_db(fields=["finalized_at"])
        return auction, Order.objects.filter(product_id=auction.product_id).first()


def finalize_due_auctions() -> list[tuple[Auction, Order | None]]:
    """Find and finalize all due, unfinalized auctions."""
    now = timezone.now()
    due_ids = list(
        Auction.objects.filter(finalized_at__isnull=True, end_at__lte=now)
        .order_by("end_at", "id")
        .values_list("id", flat=True)
    )
    results = []
    for auction_id in due_ids:
        results.append(finalize_auction(auction_id=auction_id))
    return results
