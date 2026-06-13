"""The core content models: posts, reposts, hashtags, mentions, media, polls."""
from django.db import models

from accounts.models import User
from core.models import SoftDeleteModel, TimeStampedModel, UUIDModel
from posts.managers import PostQuerySet, PublishedPostManager


class Post(SoftDeleteModel, UUIDModel):
    """A status update / tweet.

    A ``Post`` may be a reply (``reply_to``) and/or a repost (``repost_of``) of
    another post, which is how threads and retweets are modelled.
    """

    class Visibility(models.TextChoices):
        PUBLIC = "public", "Public"
        FOLLOWERS = "followers", "Followers only"
        PRIVATE = "private", "Only me"

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    body = models.TextField(max_length=560, blank=True)
    visibility = models.CharField(max_length=12, choices=Visibility.choices, default=Visibility.PUBLIC)
    reply_to = models.ForeignKey(
        "self", on_delete=models.SET_NULL, null=True, blank=True, related_name="replies"
    )
    repost_of = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="reposts"
    )
    hashtags = models.ManyToManyField("Hashtag", through="PostHashtag", related_name="posts", blank=True)
    like_count = models.PositiveIntegerField(default=0)
    reply_count = models.PositiveIntegerField(default=0)
    repost_count = models.PositiveIntegerField(default=0)

    objects = PostQuerySet.as_manager()
    published = PublishedPostManager()

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["author", "-created_at"])]

    def __str__(self):
        return f"post<{self.author.username}: {self.body[:24]}>"

    @property
    def is_repost(self):
        return self.repost_of_id is not None


class Hashtag(TimeStampedModel):
    """A normalized ``#tag`` that posts can be associated with."""

    tag = models.CharField(max_length=100, unique=True, db_index=True)
    use_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"#{self.tag}"


class PostHashtag(TimeStampedModel):
    """Through table linking posts to hashtags."""

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="hashtag_links")
    hashtag = models.ForeignKey(Hashtag, on_delete=models.CASCADE, related_name="post_links")

    class Meta:
        unique_together = ("post", "hashtag")


class Mention(TimeStampedModel):
    """A ``@user`` mention extracted from a post body."""

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="mentions")
    mentioned_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mentioned_in")

    class Meta:
        unique_together = ("post", "mentioned_user")


class Media(TimeStampedModel):
    """An image/video attachment on a post."""

    class Kind(models.TextChoices):
        IMAGE = "image", "Image"
        VIDEO = "video", "Video"
        GIF = "gif", "GIF"

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="media")
    file = models.FileField(upload_to="posts/")
    kind = models.CharField(max_length=8, choices=Kind.choices, default=Kind.IMAGE)
    alt_text = models.CharField(max_length=280, blank=True)


class Poll(TimeStampedModel):
    """An optional poll attached to a post."""

    post = models.OneToOneField(Post, on_delete=models.CASCADE, related_name="poll")
    question = models.CharField(max_length=200)
    closes_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"poll<{self.question[:32]}>"


class PollOption(TimeStampedModel):
    """One selectable answer in a poll."""

    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name="options")
    text = models.CharField(max_length=120)
    vote_count = models.PositiveIntegerField(default=0)
