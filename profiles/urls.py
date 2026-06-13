from django.urls import path

from profiles.views import ProfileDetailView, ProfileEditView

app_name = "profiles"

urlpatterns = [
    path("settings/profile/", ProfileEditView.as_view(), name="edit"),
    path("<str:username>/", ProfileDetailView.as_view(), name="detail"),
]
