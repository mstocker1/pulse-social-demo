"""DRF serializers for profiles."""
from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from profiles.models import Badge, Profile, ProfileLink


class ProfileLinkSerializer(BaseModelSerializer):
    class Meta:
        model = ProfileLink
        fields = ("id", "label", "url", "position")


class BadgeSerializer(BaseModelSerializer):
    class Meta:
        model = Badge
        fields = ("id", "slug", "label", "description")


class ProfileSerializer(BaseModelSerializer):
    """Profile with its owner and pinned links embedded."""

    user = PublicUserSerializer(read_only=True)
    links = ProfileLinkSerializer(many=True, read_only=True)
    badges = BadgeSerializer(many=True, read_only=True)

    class Meta:
        model = Profile
        fields = ("id", "user", "bio", "location", "website", "is_private", "links", "badges")
