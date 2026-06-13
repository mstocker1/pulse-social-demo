"""Materialized timeline storage for the fan-out-on-write feed."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel
from posts.models import Post


class TimelineEntry(TimeStampedModel):
    """A post placed on a specific user's home timeline."""

    class Reason(models.TextChoices):
        FOLLOW = "follow", "From someone you follow"
        FRIEND = "friend", "From a friend"
        REPOST = "repost", "Reposted by someone you follow"
        SUGGESTED = "suggested", "Suggested for you"

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="timeline")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="timeline_entries")
    reason = models.CharField(max_length=12, choices=Reason.choices, default=Reason.FOLLOW)
    score = models.FloatField(default=0.0)

    class Meta:
        ordering = ["-score", "-created_at"]
        unique_together = ("owner", "post")


class FeedPreference(TimeStampedModel):
    """Per-user feed-ranking preferences."""

    class Algorithm(models.TextChoices):
        CHRONOLOGICAL = "chrono", "Latest first"
        RANKED = "ranked", "Ranked (top posts)"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="feed_preference")
    algorithm = models.CharField(max_length=8, choices=Algorithm.choices, default=Algorithm.RANKED)
    show_reposts = models.BooleanField(default=True)
