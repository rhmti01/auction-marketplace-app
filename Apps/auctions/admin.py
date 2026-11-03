from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'sale_type', 'base_price', 'status', 'created_at']
    list_filter = ['sale_type', 'status', 'category', 'created_at']
    search_fields = ['title', 'description', 'seller__username']