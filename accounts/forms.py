"""HTML forms for sign-up and sign-in."""
from django import forms
from django.contrib.auth.forms import UserCreationForm

from accounts.models import User


class RegistrationForm(UserCreationForm):
    """Sign-up form backed by the custom User model."""

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "display_name")


class LoginForm(forms.Form):
    """Username + password sign-in form."""

    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
