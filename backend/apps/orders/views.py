from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from apps.catalog.models import Product

from .forms import DirectPurchaseConfirmForm
from .models import Order
from .services import OrderDomainError, create_direct_purchase_order


@login_required
def direct_purchase_view(request, product_id):
    product = get_object_or_404(
        Product.objects.select_related("seller", "category"),
        pk=product_id,
    )

    if request.method == "POST":
        form = DirectPurchaseConfirmForm(request.POST)
        if form.is_valid():
            try:
                order = create_direct_purchase_order(product_id=product.id, buyer=request.user)
                messages.success(request, f"سفارش #{order.pk} با موفقیت ثبت شد.")
                return redirect("orders:order_detail", pk=order.pk)
            except OrderDomainError as exc:
                messages.error(request, str(exc))
                return redirect("catalog:product_detail", pk=product.pk)
    else:
        if product.seller_id == request.user.id:
            messages.error(request, "امکان خرید کالای متعلق به خودتان وجود ندارد.")
            return redirect("catalog:product_detail", pk=product.pk)
        if hasattr(product, "order"):
            messages.error(request, "این کالا فروخته شده است.")
            return redirect("catalog:product_detail", pk=product.pk)
        if product.sale_type != Product.SaleType.DIRECT or not product.is_available:
            messages.error(request, "این کالا در حال حاضر برای خرید مستقیم در دسترس نیست.")
            return redirect("catalog:product_detail", pk=product.pk)
        form = DirectPurchaseConfirmForm()

    return render(
        request,
        "orders/direct_purchase_confirm.html",
        {"product": product, "form": form},
    )


@login_required
def my_purchases_view(request):
    orders = (
        Order.objects.filter(buyer=request.user)
        .select_related("product", "product__seller", "winning_bid")
        .order_by("-created_at")
    )
    return render(request, "orders/my_purchases.html", {"orders": orders})


@login_required
def my_sales_view(request):
    orders = (
        Order.objects.filter(product__seller=request.user)
        .select_related("product", "buyer", "winning_bid")
        .order_by("-created_at")
    )
    return render(request, "orders/my_sales.html", {"orders": orders})


@login_required
def order_detail_view(request, pk):
    order = get_object_or_404(
        Order.objects.select_related("product", "product__seller", "buyer", "winning_bid"),
        pk=pk,
    )
    if request.user.id not in {order.buyer_id, order.product.seller_id}:
        return HttpResponseForbidden("شما اجازه مشاهده جزئیات این سفارش را ندارید.")
    return render(request, "orders/order_detail.html", {"order": order})
