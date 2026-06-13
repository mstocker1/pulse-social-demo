"""Engagement: comments, reactions, likes, and bookmarks on posts."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel
from posts.models import Post


class Comment(TimeStampedModel):
    """A threaded comment on a post."""

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies"
    )
    body = models.TextField(max_length=1000)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"comment<{self.author.username}>"


class Reaction(TimeStampedModel):
    """A Facebook-style reaction (one per user per post)."""

    class Kind(models.TextChoices):
        LIKE = "like", "👍 Like"
        LOVE = "love", "❤️ Love"
        HAHA = "haha", "😂 Haha"
        WOW = "wow", "😮 Wow"
        SAD = "sad", "😢 Sad"
        ANGRY = "angry", "😠 Angry"

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="reactions")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reactions")
    kind = models.CharField(max_length=8, choices=Kind.choices, default=Kind.LIKE)

    class Meta:
        unique_together = ("post", "user")


class Like(TimeStampedModel):
    """A simple heart/like (Twitter-style), distinct from reactions."""

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="likes")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="likes")

    class Meta:
        unique_together = ("post", "user")


class Bookmark(TimeStampedModel):
    """A private save-for-later on a post."""

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="bookmarks")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookmarks")

    class Meta:
        unique_together = ("post", "author")
