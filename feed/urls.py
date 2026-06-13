from django.urls import path

from feed.views import TimelineView, explore, home

app_name = "feed"

urlpatterns = [
    path("", home, name="home"),
    path("explore/", explore, name="explore"),
    path("timeline/", TimelineView.as_view(), name="timeline"),
]
