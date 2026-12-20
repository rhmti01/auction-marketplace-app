from django.urls import path

from .views import product_list_create_view

app_name = "catalog"

urlpatterns = [
    path("products/", product_list_create_view, name="product_list_create"),
]
