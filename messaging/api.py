"""DRF API for messaging."""
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from messaging.models import Conversation, Message
from messaging.serializers import ConversationSerializer, MessageSerializer


class ConversationViewSet(viewsets.ModelViewSet):
    """The current user's conversations."""

    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(participants__user=self.request.user).distinct()


class MessageViewSet(viewsets.ModelViewSet):
    """Messages within conversations the user participates in."""

    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Message.objects.filter(
            conversation__participants__user=self.request.user
        ).select_related("sender")

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)
