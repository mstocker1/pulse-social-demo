"""Shared abstract model bases used across every Pulse app.

Concrete models inherit one of these so that timestamps, UUID identity, and
soft-deletion are consistent project-wide. Because these names end in ``Model``,
downstream models also pick up a uniform inheritance spine.
"""
import uuid

from django.db import models


class TimeStampedModel(models.Model):
    """Adds self-managing ``created_at`` / ``updated_at`` timestamps."""

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        get_latest_by = "created_at"


class UUIDModel(models.Model):
    """Uses a random UUID primary key instead of an auto-incrementing integer."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class SoftDeleteModel(TimeStampedModel):
    """A timestamped model that is hidden rather than physically deleted."""

    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True

    def soft_delete(self):
        from django.utils import timezone

        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])
