from django.urls import path

from .views import (
    category_list_view,
    product_detail_update_view,
    product_list_create_view,
    seller_products_view,
)

app_name = "catalog"

urlpatterns = [
    path("categories/", category_list_view, name="category_list"),
    path("products/", product_list_create_view, name="product_list_create"),
    path("products/mine/", seller_products_view, name="seller_products"),
    path("products/<int:product_id>/", product_detail_update_view, name="product_detail_update"),
]