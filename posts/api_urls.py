from django.urls import path
from rest_framework.routers import DefaultRouter

from posts.api import HashtagViewSet, PostViewSet, RepostView

router = DefaultRouter()
router.register("posts", PostViewSet, basename="post")
router.register("hashtags", HashtagViewSet, basename="hashtag")

urlpatterns = [
    path("repost/", RepostView.as_view(), name="api-repost"),
]
urlpatterns += router.urls
