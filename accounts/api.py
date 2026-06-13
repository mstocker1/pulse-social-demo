"""DRF API for accounts."""
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from accounts.serializers import (
    PublicUserSerializer,
    RegisterSerializer,
    UserSerializer,
)
from core.permissions import IsSelfOrReadOnly


class UserViewSet(viewsets.ModelViewSet):
    """List / retrieve / update user accounts."""

    queryset = User.objects.all()
    serializer_class = PublicUserSerializer
    permission_classes = [IsSelfOrReadOnly]
    lookup_field = "username"


class RegisterView(generics.CreateAPIView):
    """Create a new account from the JSON API."""

    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    authentication_classes = []
    permission_classes = []


class CurrentUserView(APIView):
    """Return the authenticated user's own record."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)
