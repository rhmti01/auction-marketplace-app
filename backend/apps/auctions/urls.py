from django.urls import path

from . import views

app_name = "auctions"

urlpatterns = [
    path("<int:auction_id>/bid/", views.place_bid_view, name="place_bid"),
    path("my-auctions/", views.my_auctions_view, name="my_auctions"),
    path("<int:auction_id>/bids/", views.auction_bids_view, name="auction_bids"),
]
