from django.contrib import admin
from .models import Auction


@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = ['product', 'start_time', 'end_time', 'finalized_at']
    list_filter = ['start_time', 'end_time', 'finalized_at']
    search_fields = ['product__title']