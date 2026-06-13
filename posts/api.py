"""DRF API for posts."""
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from core.permissions import IsOwnerOrReadOnly
from posts.models import Hashtag, Post
from posts.serializers import (
    HashtagSerializer,
    PostCreateSerializer,
    PostSerializer,
    RepostSerializer,
)


class PostViewSet(viewsets.ModelViewSet):
    """CRUD for posts, plus a `like` action."""

    queryset = Post.objects.visible().select_related("author")
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return PostCreateSerializer
        return PostSerializer

    @action(detail=True, methods=["post"])
    def like(self, request, pk=None):
        post = self.get_object()
        post.like_count += 1
        post.save(update_fields=["like_count"])
        return Response({"like_count": post.like_count})


class HashtagViewSet(viewsets.ReadOnlyModelViewSet):
    """Browse trending hashtags."""

    queryset = Hashtag.objects.order_by("-use_count")
    serializer_class = HashtagSerializer
    lookup_field = "tag"


class RepostView(APIView):
    """Create a repost of an existing post."""

    permission_classes = [IsAuthenticatedOrReadOnly]

    def post(self, request):
        serializer = RepostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        original = Post.objects.get(pk=serializer.validated_data["post_id"])
        repost = Post.objects.create(
            author=request.user,
            repost_of=original,
            body=serializer.validated_data.get("comment", ""),
        )
        return Response(PostSerializer(repost).data, status=status.HTTP_201_CREATED)
