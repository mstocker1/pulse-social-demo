"""DRF serializers for engagement."""
from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from engagement.models import Bookmark, Comment, Like, Reaction


class CommentSerializer(BaseModelSerializer):
    author = PublicUserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "post", "author", "parent", "body", "created_at")
        owner_field = "author"


class ReactionSerializer(BaseModelSerializer):
    class Meta:
        model = Reaction
        fields = ("id", "post", "user", "kind", "created_at")


class LikeSerializer(BaseModelSerializer):
    class Meta:
        model = Like
        fields = ("id", "post", "created_at")


class BookmarkSerializer(BaseModelSerializer):
    class Meta:
        model = Bookmark
        fields = ("id", "post", "created_at")
        owner_field = "author"
