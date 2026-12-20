from django.urls import path

from .views import category_list_view, product_list_create_view

app_name = "catalog"

urlpatterns = [
    path("categories/", category_list_view, name="category_list"),
    path("products/", product_list_create_view, name="product_list_create"),
]
