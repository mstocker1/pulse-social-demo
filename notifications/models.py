"""Activity notifications and per-user delivery preferences."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel
from engagement.models import Comment
from posts.models import Post


class Notification(TimeStampedModel):
    """A single activity notification delivered to ``recipient``."""

    class Verb(models.TextChoices):
        FOLLOWED = "followed_you", "followed you"
        COMMENTED = "commented", "commented on your post"
        REACTED = "reacted", "reacted to your post"
        MENTIONED = "mentioned", "mentioned you"
        FRIEND_REQUEST = "friend_request", "sent you a friend request"

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
    actor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="actions_triggered")
    verb = models.CharField(max_length=20, choices=Verb.choices)
    target_post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True)
    target_comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    is_read = models.BooleanField(default=False, db_index=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.actor.username} {self.get_verb_display()}"


class NotificationPreference(TimeStampedModel):
    """Which notification types a user wants, and by which channel."""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="notification_preference")
    email_on_follow = models.BooleanField(default=True)
    email_on_comment = models.BooleanField(default=True)
    email_on_reaction = models.BooleanField(default=False)
    push_enabled = models.BooleanField(default=True)
