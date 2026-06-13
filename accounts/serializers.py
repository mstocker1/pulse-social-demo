"""DRF serializers for accounts."""
from rest_framework import serializers

from accounts.models import User
from core.serializers import BaseModelSerializer


class UserSerializer(BaseModelSerializer):
    """Full account representation for the owner's own record."""

    handle = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = (
            "id", "username", "handle", "email", "display_name",
            "is_verified", "date_joined", "last_active_at",
        )
        read_only_fields = ("is_verified", "date_joined")


class PublicUserSerializer(BaseModelSerializer):
    """Trimmed, embeddable representation used when nesting an author."""

    handle = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "handle", "display_name", "is_verified")


class RegisterSerializer(serializers.Serializer):
    """Validates and creates a new account."""

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    display_name = serializers.CharField(max_length=80, required=False, allow_blank=True)

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
