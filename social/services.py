"""Domain logic for the social graph.

Kept out of views so both the HTML views and the JSON API can share it.
"""
from accounts.models import User
from profiles.models import Profile
from social.models import Follow, Friendship, FriendRequest


def create_follow(follower: User, following: User) -> Follow:
    """Follow another account (idempotent)."""
    follow, _ = Follow.objects.get_or_create(follower=follower, following=following)
    return follow


def remove_follow(follower: User, following: User) -> None:
    Follow.objects.filter(follower=follower, following=following).delete()


def is_following(follower: User, following: User) -> bool:
    return Follow.objects.filter(follower=follower, following=following).exists()


def can_view_profile(viewer: User, profile: Profile) -> bool:
    """Private profiles are visible only to confirmed friends."""
    if not profile.is_private:
        return True
    return are_friends(viewer, profile.user)


def are_friends(user_a: User, user_b: User) -> bool:
    lo, hi = sorted([user_a, user_b], key=lambda u: u.id)
    return Friendship.objects.filter(user_a=lo, user_b=hi).exists()


def accept_friend_request(request: FriendRequest) -> Friendship:
    """Accept a pending request and materialize the symmetric friendship."""
    request.status = FriendRequest.Status.ACCEPTED
    request.save(update_fields=["status"])
    lo, hi = sorted([request.from_user, request.to_user], key=lambda u: u.id)
    friendship, _ = Friendship.objects.get_or_create(user_a=lo, user_b=hi)
    return friendship
