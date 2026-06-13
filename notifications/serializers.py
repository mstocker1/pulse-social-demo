"""DRF serializers for notifications."""
from rest_framework import serializers

from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from notifications.models import Notification, NotificationPreference


class NotificationSerializer(BaseModelSerializer):
    actor = PublicUserSerializer(read_only=True)
    verb_display = serializers.CharField(source="get_verb_display", read_only=True)

    class Meta:
        model = Notification
        fields = ("id", "actor", "verb", "verb_display", "target_post", "is_read", "created_at")


class NotificationPreferenceSerializer(BaseModelSerializer):
    class Meta:
        model = NotificationPreference
        fields = ("id", "email_on_follow", "email_on_comment", "email_on_reaction", "push_enabled")
