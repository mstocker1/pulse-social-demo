"""DRF serializers for messaging."""
from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from messaging.models import Conversation, Message, Participant


class MessageSerializer(BaseModelSerializer):
    sender = PublicUserSerializer(read_only=True)

    class Meta:
        model = Message
        fields = ("id", "conversation", "sender", "body", "is_edited", "created_at")


class ParticipantSerializer(BaseModelSerializer):
    user = PublicUserSerializer(read_only=True)

    class Meta:
        model = Participant
        fields = ("id", "user", "role", "last_read_at")


class ConversationSerializer(BaseModelSerializer):
    participants = ParticipantSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = ("id", "is_group", "title", "participants", "created_at")
