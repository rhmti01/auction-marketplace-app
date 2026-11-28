from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "product", "buyer", "order_type", "amount", "status", "created_at"]
    list_filter = ["order_type", "status", "created_at"]
    search_fields = ["product__title", "buyer__username"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
