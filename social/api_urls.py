from rest_framework.routers import DefaultRouter

from social.api import FollowViewSet, FriendRequestViewSet, FriendshipViewSet

router = DefaultRouter()
router.register("follows", FollowViewSet, basename="follow")
router.register("friend-requests", FriendRequestViewSet, basename="friend-request")
router.register("friendships", FriendshipViewSet, basename="friendship")

urlpatterns = router.urls
