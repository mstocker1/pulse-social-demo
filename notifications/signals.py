"""Signal receivers that turn engagement/social events into notifications."""
from django.db.models.signals import post_save
from django.dispatch import receiver

from engagement.models import Comment, Reaction
from notifications.services import (
    notify_new_comment,
    notify_new_follower,
    notify_new_reaction,
)
from social.models import Follow


@receiver(post_save, sender=Comment)
def on_comment_created(sender, instance, created, **kwargs):
    if created:
        notify_new_comment(instance)


@receiver(post_save, sender=Reaction)
def on_reaction_created(sender, instance, created, **kwargs):
    if created:
        notify_new_reaction(instance)


@receiver(post_save, sender=Follow)
def on_follow_created(sender, instance, created, **kwargs):
    if created:
        notify_new_follower(instance)
