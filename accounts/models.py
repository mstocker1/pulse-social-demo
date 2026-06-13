"""The Pulse user account model.

``User`` extends Django's ``AbstractUser`` (so authentication, permissions, and
the admin keep working) and ``core.TimeStampedModel`` (so every account carries
created/updated timestamps like the rest of the data model).
"""
from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models

from accounts.managers import ActiveUserManager
from core.models import TimeStampedModel


class User(AbstractUser, TimeStampedModel):
    """A Pulse account. ``username`` is the public handle (e.g. ``@ada``)."""

    display_name = models.CharField(max_length=80, blank=True)
    is_verified = models.BooleanField(default=False, help_text="Blue-check style verification.")
    is_banned = models.BooleanField(default=False)
    last_active_at = models.DateTimeField(null=True, blank=True)

    objects = UserManager()
    active = ActiveUserManager()

    class Meta:
        ordering = ["username"]

    def __str__(self):
        return f"@{self.username}"

    @property
    def handle(self):
        return f"@{self.username}"


class EmailVerification(TimeStampedModel):
    """A one-time token used to confirm a user's email address."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="email_verifications")
    token = models.CharField(max_length=64, unique=True)
    expires_at = models.DateTimeField()
    consumed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"verification<{self.user.username}>"
