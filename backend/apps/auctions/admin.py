from django.contrib import admin, messages
from .models import Auction, Bid
from .services import AuctionDomainError, finalize_auction


@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    readonly_fields = ["finalized_at"]
    list_display = ["product", "start_at", "end_at", "finalized_at"]
    list_filter = ["start_at", "end_at", "finalized_at"]
    search_fields = ["product__title"]
    actions = ["finalize_selected_auctions"]

    def has_delete_permission(self, request, obj=None):
        # Deleting only the Auction row would leave an AUCTION Product without
        # its required Auction.  Remove the product through the seller flow or
        # an explicit data migration instead.
        return False

    @admin.action(description="نهایی‌سازی مزایده‌های سررسیدشده انتخاب‌شده")
    def finalize_selected_auctions(self, request, queryset):
        settled = 0
        skipped = 0
        for auction in queryset:
            try:
                _, order = finalize_auction(auction_id=auction.pk)
                settled += 1
            except AuctionDomainError:
                skipped += 1
        self.message_user(
            request,
            f"نهایی‌سازی انجام شد: {settled} مزایده نهایی/بررسی شد، {skipped} مورد سررسید نشده بود.",
            level=messages.INFO,
        )


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ["auction", "bidder", "amount", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["bidder__username", "auction__product__title"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
