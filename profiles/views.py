"""Server-rendered profile views."""
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.generic import DetailView, UpdateView

from profiles.models import Profile


class ProfileDetailView(DetailView):
    """Public profile page, looked up by the owner's username."""

    model = Profile
    slug_field = "user__username"
    slug_url_kwarg = "username"
    context_object_name = "profile"
    template_name = "profiles/profile_detail.html"


class ProfileEditView(LoginRequiredMixin, UpdateView):
    """Let the owner edit their profile."""

    model = Profile
    fields = ["bio", "location", "website", "avatar", "cover", "is_private"]
    template_name = "profiles/profile_edit.html"

    def get_object(self, queryset=None):
        return self.request.user.profile

    def get_success_url(self):
        return reverse("profiles:detail", args=[self.request.user.username])


def profile_by_username(request, username):
    """Alternative function-based profile page (same template)."""
    profile = get_object_or_404(Profile, user__username=username)
    return render(request, "profiles/profile_detail.html", {"profile": profile})
