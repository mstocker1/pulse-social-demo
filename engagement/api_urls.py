from rest_framework.routers import DefaultRouter

from engagement.api import BookmarkViewSet, CommentViewSet, ReactionViewSet

router = DefaultRouter()
router.register("comments", CommentViewSet, basename="comment")
router.register("reactions", ReactionViewSet, basename="reaction")
router.register("bookmarks", BookmarkViewSet, basename="bookmark")

urlpatterns = router.urls
