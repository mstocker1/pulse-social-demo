from django.urls import path
from rest_framework.routers import DefaultRouter

from accounts.api import CurrentUserView, RegisterView, UserViewSet

router = DefaultRouter()
router.register("users", UserViewSet, basename="user")

urlpatterns = [
    path("register/", RegisterView.as_view(), name="api-register"),
    path("me/", CurrentUserView.as_view(), name="api-me"),
]
urlpatterns += router.urls
