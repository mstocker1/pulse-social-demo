"""Custom managers for the User model."""
from django.db import models


class ActiveUserManager(models.Manager):
    """Returns only users who are active and not banned."""

    def get_queryset(self):
        return super().get_queryset().filter(is_active=True, is_banned=False)
