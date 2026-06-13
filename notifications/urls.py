from django.urls import path

from notifications.views import NotificationListView, mark_all_read

app_name = "notifications"

urlpatterns = [
    path("", NotificationListView.as_view(), name="list"),
    path("read/", mark_all_read, name="mark-read"),
]
