"""DRF API for profiles."""
from rest_framework import viewsets

from core.permissions import IsSelfOrReadOnly
from profiles.models import Badge, Profile
from profiles.serializers import BadgeSerializer, ProfileSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    """Read/update public profiles, keyed by username."""

    queryset = Profile.objects.select_related("user").all()
    serializer_class = ProfileSerializer
    permission_classes = [IsSelfOrReadOnly]
    lookup_field = "user__username"
    lookup_url_kwarg = "username"


class BadgeViewSet(viewsets.ReadOnlyModelViewSet):
    """Browse the catalogue of award badges."""

    queryset = Badge.objects.all()
    serializer_class = BadgeSerializer
