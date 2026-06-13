"""Direct messaging: conversations, participants, and messages."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel, UUIDModel


class Conversation(UUIDModel, TimeStampedModel):
    """A 1:1 or group direct-message thread."""

    is_group = models.BooleanField(default=False)
    title = models.CharField(max_length=120, blank=True)
    members = models.ManyToManyField(User, through="Participant", related_name="conversations")

    def __str__(self):
        return self.title or f"conversation<{self.pk}>"


class Participant(TimeStampedModel):
    """Membership of a user in a conversation, with per-user read state."""

    class Role(models.TextChoices):
        MEMBER = "member", "Member"
        ADMIN = "admin", "Admin"

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="participants")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="participations")
    role = models.CharField(max_length=8, choices=Role.choices, default=Role.MEMBER)
    last_read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("conversation", "user")


class Message(TimeStampedModel):
    """A single message within a conversation."""

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    body = models.TextField(max_length=4000)
    is_edited = models.BooleanField(default=False)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"message<{self.sender.username}>"


class MessageReaction(TimeStampedModel):
    """An emoji reaction on a direct message."""

    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name="reactions")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="message_reactions")
    emoji = models.CharField(max_length=8)

    class Meta:
        unique_together = ("message", "user", "emoji")
