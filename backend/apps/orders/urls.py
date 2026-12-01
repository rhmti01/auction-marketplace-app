from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [
    path("products/<int:product_id>/buy/", views.direct_purchase_view, name="direct_purchase"),
    path("my-purchases/", views.my_purchases_view, name="my_purchases"),
    path("my-sales/", views.my_sales_view, name="my_sales"),
    path("<int:pk>/", views.order_detail_view, name="order_detail"),
]
