"""Public-facing profile data, kept separate from the auth ``User`` record."""
from django.db import models

from accounts.models import User
from core.models import TimeStampedModel


class Profile(TimeStampedModel):
    """One-to-one public profile attached to a ``User``."""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.CharField(max_length=280, blank=True)
    location = models.CharField(max_length=120, blank=True)
    website = models.URLField(blank=True)
    avatar = models.FileField(upload_to="avatars/", blank=True, null=True)
    cover = models.FileField(upload_to="covers/", blank=True, null=True)
    birth_date = models.DateField(null=True, blank=True)
    is_private = models.BooleanField(default=False)

    def __str__(self):
        return f"profile<{self.user.username}>"


class ProfileLink(TimeStampedModel):
    """An external link pinned to a profile (e.g. portfolio, GitHub)."""

    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="links")
    label = models.CharField(max_length=60)
    url = models.URLField()
    position = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["position"]


class Badge(TimeStampedModel):
    """An achievement/role badge that can be awarded to many profiles."""

    slug = models.SlugField(unique=True)
    label = models.CharField(max_length=60)
    description = models.CharField(max_length=200, blank=True)
    profiles = models.ManyToManyField(Profile, related_name="badges", blank=True)

    def __str__(self):
        return self.label
