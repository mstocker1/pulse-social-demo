from django.urls import path

from core.views import HealthCheckView, health

app_name = "core"

urlpatterns = [
    path("", health, name="health"),
    path("api/", HealthCheckView.as_view(), name="health-api"),
]
