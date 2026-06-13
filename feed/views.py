"""Server-rendered feed views — the app's landing surfaces."""
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView

from feed.models import TimelineEntry
from feed.services import build_home_timeline, explore_posts
from posts.models import Post


def home(request):
    """Home timeline for signed-in users; public posts for everyone else."""
    if request.user.is_authenticated:
        posts = build_home_timeline(request.user)
    else:
        posts = Post.objects.public().originals().select_related("author")[:50]
    return render(request, "feed/home.html", {"posts": posts})


def explore(request):
    """Public discovery feed of trending posts."""
    return render(request, "feed/explore.html", {"posts": explore_posts()})


class TimelineView(LoginRequiredMixin, ListView):
    """The materialized timeline entries for the current user."""

    template_name = "feed/timeline.html"
    context_object_name = "entries"

    def get_queryset(self):
        return TimelineEntry.objects.filter(owner=self.request.user).select_related("post")
