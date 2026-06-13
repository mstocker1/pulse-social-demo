from rest_framework.routers import DefaultRouter

from profiles.api import BadgeViewSet, ProfileViewSet

router = DefaultRouter()
router.register("profiles", ProfileViewSet, basename="profile")
router.register("badges", BadgeViewSet, basename="badge")

urlpatterns = router.urls
