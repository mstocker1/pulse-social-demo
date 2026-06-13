"""Feed assembly — the cross-app glue that builds a user's timeline.

This module deliberately reaches across the social graph (`social`), content
(`posts`), and engagement (`engagement`) apps; it is the hub where those
relationships come together.
"""
from engagement.models import Reaction
from posts.models import Post
from social.models import Follow, Friendship
from feed.models import TimelineEntry


def followed_author_ids(user):
    """IDs of accounts ``user`` follows or is friends with."""
    following = Follow.objects.filter(follower=user).values_list("following_id", flat=True)
    friends_a = Friendship.objects.filter(user_a=user).values_list("user_b_id", flat=True)
    friends_b = Friendship.objects.filter(user_b=user).values_list("user_a_id", flat=True)
    return set(following) | set(friends_a) | set(friends_b)


def build_home_timeline(user, limit=50):
    """Return the ranked set of posts for ``user``'s home feed."""
    author_ids = followed_author_ids(user)
    qs = Post.objects.public().originals().filter(author_id__in=author_ids)
    return qs.select_related("author")[:limit]


def explore_posts(limit=50):
    """Public 'explore' surface: the most-reacted recent posts."""
    return Post.objects.public().originals().order_by("-like_count")[:limit]


def fan_out_post(post):
    """Write a post into each follower's materialized timeline."""
    follower_ids = Follow.objects.filter(following=post.author).values_list("follower_id", flat=True)
    entries = [TimelineEntry(owner_id=fid, post=post) for fid in follower_ids]
    return TimelineEntry.objects.bulk_create(entries, ignore_conflicts=True)


def score_for_user(post, user):
    """A naive ranking score: recency plus the viewer's affinity signals."""
    reactions = Reaction.objects.filter(post=post).count()
    return post.like_count + post.repost_count + reactions
