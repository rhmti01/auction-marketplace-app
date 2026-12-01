from __future__ import annotations

from django.db import IntegrityError, transaction

from apps.catalog.models import Product
from apps.orders.models import Order


class OrderDomainError(Exception):
    """Domain error raised when a purchase or order transition cannot complete."""


def create_direct_purchase_order(*, product_id: int, buyer) -> Order:
    """Atomically lock the product and create a DIRECT order at server price."""
    if not buyer or not buyer.is_authenticated or not buyer.is_active:
        raise OrderDomainError("برای خرید کالا ابتدا باید وارد حساب کاربری فعال خود شوید.")

    try:
        with transaction.atomic():
            product = (
                Product.objects.select_for_update()
                .filter(pk=product_id)
                .first()
            )
            if product is None:
                raise OrderDomainError("کالای مورد نظر یافت نشد.")
            if product.seller_id == buyer.id:
                raise OrderDomainError("امکان خرید کالای متعلق به خودتان وجود ندارد.")
            if product.sale_type != Product.SaleType.DIRECT:
                raise OrderDomainError("این کالا برای فروش مستقیم عرضه نشده است.")
            if Order.objects.filter(product_id=product.id).exists():
                raise OrderDomainError("این کالا فروخته شده است.")
            if not product.is_available:
                raise OrderDomainError("این کالا دیگر برای خرید در دسترس نیست.")

            order = Order(
                buyer=buyer,
                product=product,
                order_type=Order.OrderType.DIRECT,
                status=Order.Status.REGISTERED,
                amount=product.price,
                winning_bid=None,
            )
            order.full_clean()
            order.save()

            product.is_available = False
            product.save(update_fields=["is_available", "updated_at"])
            return order
    except IntegrityError as exc:
        raise OrderDomainError("ثبت سفارش به دلیل هم‌زمانی یا محدودیت یکتایی امکان‌پذیر نشد.") from exc


def create_auction_order(*, auction, winning_bid) -> Order:
    """Internal contract called inside an active atomic lock to settle an AUCTION order."""
    order = Order(
        buyer=winning_bid.bidder,
        product=auction.product,
        order_type=Order.OrderType.AUCTION,
        status=Order.Status.REGISTERED,
        amount=winning_bid.amount,
        winning_bid=winning_bid,
    )
    order.full_clean()
    order.save()
    return order
