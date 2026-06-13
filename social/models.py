"""The social graph: directional follows and bidirectional friendships."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel


class Follow(TimeStampedModel):
    """A directional follow edge (Twitter-style)."""

    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name="following_set")
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name="followers_set")

    class Meta:
        unique_together = ("follower", "following")
        indexes = [models.Index(fields=["following", "-created_at"])]

    def __str__(self):
        return f"{self.follower.username} → {self.following.username}"


class FriendRequest(TimeStampedModel):
    """A pending/accepted/declined friendship request (Facebook-style)."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        DECLINED = "declined", "Declined"

    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="friend_requests_sent")
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="friend_requests_received")
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)

    class Meta:
        unique_together = ("from_user", "to_user")


class Friendship(TimeStampedModel):
    """A symmetric friendship; stored once with ``user_a.id < user_b.id``."""

    user_a = models.ForeignKey(User, on_delete=models.CASCADE, related_name="friendships_initiated")
    user_b = models.ForeignKey(User, on_delete=models.CASCADE, related_name="friendships_received")

    class Meta:
        unique_together = ("user_a", "user_b")


class Block(TimeStampedModel):
    """One user blocking another."""

    blocker = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blocks_made")
    blocked = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blocks_received")

    class Meta:
        unique_together = ("blocker", "blocked")
