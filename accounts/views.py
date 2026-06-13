"""Server-rendered authentication views."""
from django.contrib.auth import login, logout
from django.contrib.auth import authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import UpdateView

from accounts.forms import LoginForm, RegistrationForm
from accounts.models import User


def register(request):
    """Render and process the sign-up form."""
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("feed:home")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    """Render and process the sign-in form."""
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password"],
        )
        if user is not None:
            login(request, user)
            return redirect("feed:home")
        form.add_error(None, "Invalid username or password.")
    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    """Log the current user out and return to the public feed."""
    logout(request)
    return redirect("feed:home")


class AccountSettingsView(LoginRequiredMixin, UpdateView):
    """Let a signed-in user edit their own account fields."""

    model = User
    fields = ["display_name", "email"]
    template_name = "accounts/settings.html"
    success_url = reverse_lazy("accounts:settings")

    def get_object(self, queryset=None):
        return self.request.user
