"""Server-rendered social-graph views."""
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView

from accounts.models import User
from social.models import Follow, FriendRequest
from social.services import create_follow, remove_follow


@login_required
def follow(request, username):
    """Follow a user, then return to their profile."""
    target = get_object_or_404(User, username=username)
    create_follow(request.user, target)
    return redirect("profiles:detail", username=username)


@login_required
def unfollow(request, username):
    """Unfollow a user, then return to their profile."""
    target = get_object_or_404(User, username=username)
    remove_follow(request.user, target)
    return redirect("profiles:detail", username=username)


class FollowersListView(ListView):
    """People who follow ``<username>``."""

    template_name = "social/followers.html"
    context_object_name = "follows"

    def get_queryset(self):
        return Follow.objects.filter(following__username=self.kwargs["username"]).select_related("follower")


class FollowingListView(ListView):
    """People ``<username>`` follows."""

    template_name = "social/following.html"
    context_object_name = "follows"

    def get_queryset(self):
        return Follow.objects.filter(follower__username=self.kwargs["username"]).select_related("following")


class FriendRequestsView(LoginRequiredMixin, ListView):
    """Incoming friend requests for the current user."""

    template_name = "social/friend_requests.html"
    context_object_name = "requests"

    def get_queryset(self):
        return FriendRequest.objects.filter(
            to_user=self.request.user, status=FriendRequest.Status.PENDING
        )
