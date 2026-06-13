"""DRF serializers for the feed."""
from core.serializers import BaseModelSerializer
from feed.models import FeedPreference, TimelineEntry
from posts.serializers import PostSerializer


class TimelineEntrySerializer(BaseModelSerializer):
    post = PostSerializer(read_only=True)

    class Meta:
        model = TimelineEntry
        fields = ("id", "post", "reason", "score", "created_at")


class FeedPreferenceSerializer(BaseModelSerializer):
    class Meta:
        model = FeedPreference
        fields = ("id", "algorithm", "show_reposts")
