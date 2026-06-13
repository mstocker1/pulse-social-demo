"""Base serializer that every app's serializers build on."""
from rest_framework import serializers

from core.mixins import TimeStampedSerializerMixin


class BaseModelSerializer(TimeStampedSerializerMixin, serializers.ModelSerializer):
    """Project-wide serializer base.

    Marks timestamp fields read-only and provides a hook for owner-stamping on
    create. Subclassing this (rather than ``ModelSerializer`` directly) keeps
    behaviour uniform across apps.
    """

    def create(self, validated_data):
        request = self.context.get("request")
        owner_field = getattr(self.Meta, "owner_field", None)
        if owner_field and request and request.user.is_authenticated:
            validated_data.setdefault(owner_field, request.user)
        return super().create(validated_data)
