from django.urls import path

from feed.api import ExploreFeedView, HomeFeedView

urlpatterns = [
    path("home/", HomeFeedView.as_view(), name="api-home-feed"),
    path("explore/", ExploreFeedView.as_view(), name="api-explore-feed"),
]
