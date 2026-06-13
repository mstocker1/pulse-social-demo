from django.urls import path
from rest_framework.routers import DefaultRouter

from notifications.api import MarkReadView, NotificationViewSet

router = DefaultRouter()
router.register("notifications", NotificationViewSet, basename="notification")

urlpatterns = [
    path("read-all/", MarkReadView.as_view(), name="api-mark-read"),
]
urlpatterns += router.urls
