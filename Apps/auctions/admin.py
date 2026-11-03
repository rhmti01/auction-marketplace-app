from django.contrib import admin
from .models import Auction, Bid


@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = ["product", "start_at", "end_at", "finalized_at"]
    list_filter = ["start_at", "end_at", "finalized_at"]
    search_fields = ["product__title"]


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ["auction", "bidder", "amount", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["bidder__username", "auction__product__title"]
