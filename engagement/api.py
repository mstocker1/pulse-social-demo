"""DRF API for engagement."""
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from core.mixins import OwnerScopedQuerysetMixin
from core.permissions import IsOwnerOrReadOnly
from engagement.models import Bookmark, Comment, Reaction
from engagement.serializers import (
    BookmarkSerializer,
    CommentSerializer,
    ReactionSerializer,
)


class CommentViewSet(viewsets.ModelViewSet):
    """CRUD for comments; writes restricted to the author."""

    queryset = Comment.objects.select_related("author", "post")
    serializer_class = CommentSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ReactionViewSet(viewsets.ModelViewSet):
    """Manage the current user's reactions."""

    serializer_class = ReactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Reaction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookmarkViewSet(OwnerScopedQuerysetMixin, viewsets.ModelViewSet):
    """The current user's private bookmarks (scoped via the shared mixin)."""

    queryset = Bookmark.objects.all()
    serializer_class = BookmarkSerializer
    permission_classes = [IsAuthenticated]
    owner_field = "author"

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
