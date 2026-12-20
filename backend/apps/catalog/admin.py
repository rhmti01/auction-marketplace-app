from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    search_fields = ["name", "slug"]
    ordering = ["name"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    readonly_fields = ["is_available"]
    list_display = ["title", "seller", "sale_type", "price", "is_available", "created_at"]
    list_filter = ["sale_type", "is_available", "category", "created_at"]
    search_fields = ["title", "description", "seller__username"]
