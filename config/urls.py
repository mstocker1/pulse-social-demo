"""Root URL configuration for Pulse.

HTML routes live under each app's `urls.py`; the JSON API is mounted under
`/api/` where each app contributes a DRF router (see each app's `api.py`).
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", include("core.urls")),
    # --- Server-rendered HTML portal -------------------------------------
    path("", include("feed.urls")),
    path("accounts/", include("accounts.urls")),
    path("u/", include("profiles.urls")),
    path("posts/", include("posts.urls")),
    path("social/", include("social.urls")),
    path("engagement/", include("engagement.urls")),
    path("notifications/", include("notifications.urls")),
    path("messages/", include("messaging.urls")),
    # --- JSON API --------------------------------------------------------
    path("api/accounts/", include("accounts.api_urls")),
    path("api/profiles/", include("profiles.api_urls")),
    path("api/posts/", include("posts.api_urls")),
    path("api/social/", include("social.api_urls")),
    path("api/engagement/", include("engagement.api_urls")),
    path("api/feed/", include("feed.api_urls")),
    path("api/notifications/", include("notifications.api_urls")),
    path("api/messages/", include("messaging.api_urls")),
]
