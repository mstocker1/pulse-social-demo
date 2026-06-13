"""Notification creation helpers.

Reaches into the social and engagement apps to translate domain events into
``Notification`` rows. Called from ``signals`` and directly from views.
"""
from engagement.models import Comment, Reaction
from notifications.models import Notification
from social.models import Follow, FriendRequest


def notify(recipient, actor, verb, post=None, comment=None):
    """Create a notification unless the actor is notifying themselves."""
    if recipient == actor:
        return None
    return Notification.objects.create(
        recipient=recipient, actor=actor, verb=verb,
        target_post=post, target_comment=comment,
    )


def notify_new_follower(follow: Follow):
    return notify(follow.following, follow.follower, Notification.Verb.FOLLOWED)


def notify_new_comment(comment: Comment):
    return notify(
        comment.post.author, comment.author, Notification.Verb.COMMENTED,
        post=comment.post, comment=comment,
    )


def notify_new_reaction(reaction: Reaction):
    return notify(
        reaction.post.author, reaction.user, Notification.Verb.REACTED, post=reaction.post,
    )


def notify_friend_request(friend_request: FriendRequest):
    return notify(friend_request.to_user, friend_request.from_user, Notification.Verb.FRIEND_REQUEST)
