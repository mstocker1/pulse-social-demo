"""DRF serializers for posts and their attachments."""
from rest_framework import serializers

from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from posts.models import Hashtag, Media, Poll, PollOption, Post


class HashtagSerializer(BaseModelSerializer):
    class Meta:
        model = Hashtag
        fields = ("id", "tag", "use_count")


class MediaSerializer(BaseModelSerializer):
    class Meta:
        model = Media
        fields = ("id", "file", "kind", "alt_text")


class PollOptionSerializer(BaseModelSerializer):
    class Meta:
        model = PollOption
        fields = ("id", "text", "vote_count")


class PollSerializer(BaseModelSerializer):
    options = PollOptionSerializer(many=True, read_only=True)

    class Meta:
        model = Poll
        fields = ("id", "question", "closes_at", "options")


class PostSerializer(BaseModelSerializer):
    """Read representation: author, attachments, and engagement counters."""

    author = PublicUserSerializer(read_only=True)
    media = MediaSerializer(many=True, read_only=True)
    poll = PollSerializer(read_only=True)
    hashtags = HashtagSerializer(many=True, read_only=True)
    is_repost = serializers.BooleanField(read_only=True)

    class Meta:
        model = Post
        fields = (
            "id", "author", "body", "visibility", "reply_to", "repost_of",
            "is_repost", "media", "poll", "hashtags",
            "like_count", "reply_count", "repost_count", "created_at",
        )


class PostCreateSerializer(serializers.ModelSerializer):
    """Write representation used for composing a new post."""

    class Meta:
        model = Post
        fields = ("id", "body", "visibility", "reply_to", "repost_of")

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        return super().create(validated_data)


class RepostSerializer(serializers.Serializer):
    """Validates a repost request (the post being shared)."""

    post_id = serializers.UUIDField()
    comment = serializers.CharField(required=False, allow_blank=True, max_length=560)
