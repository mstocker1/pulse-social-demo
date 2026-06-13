"""DRF API for the social graph."""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from social.models import Follow, Friendship, FriendRequest
from social.serializers import (
    FollowSerializer,
    FriendRequestSerializer,
    FriendshipSerializer,
)
from social.services import accept_friend_request, create_follow


class FollowViewSet(viewsets.ModelViewSet):
    """Manage the authenticated user's follow edges."""

    serializer_class = FollowSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Follow.objects.filter(follower=self.request.user)

    def perform_create(self, serializer):
        create_follow(self.request.user, serializer.validated_data["following"])


class FriendRequestViewSet(viewsets.ModelViewSet):
    """Send, list, and accept friend requests."""

    serializer_class = FriendRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FriendRequest.objects.filter(to_user=self.request.user)

    @action(detail=True, methods=["post"])
    def accept(self, request, pk=None):
        friendship = accept_friend_request(self.get_object())
        return Response(FriendshipSerializer(friendship).data)


class FriendshipViewSet(viewsets.ReadOnlyModelViewSet):
    """List confirmed friendships for the current user."""

    serializer_class = FriendshipSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Friendship.objects.filter(user_a=user) | Friendship.objects.filter(user_b=user)
