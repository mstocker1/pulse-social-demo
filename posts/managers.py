"""Query helpers for posts."""
from django.db import models


class PostQuerySet(models.QuerySet):
    """Chainable filters used across views, the API, and the feed builder."""

    def visible(self):
        return self.filter(is_deleted=False)

    def public(self):
        return self.visible().filter(visibility="public")

    def by_author(self, user):
        return self.visible().filter(author=user)

    def originals(self):
        """Exclude reposts (rows that merely point at another post)."""
        return self.visible().filter(repost_of__isnull=True)


class PublishedPostManager(models.Manager):
    """Default-to-public manager used by anonymous-facing surfaces."""

    def get_queryset(self):
        return PostQuerySet(self.model, using=self._db).public()
