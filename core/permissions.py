"""Shared DRF permission classes."""
from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Allow safe methods to anyone; writes only to the object's owner."""

    owner_attr = "author_id"

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        owner_id = getattr(obj, self.owner_attr, None)
        return owner_id == getattr(request.user, "id", None)


class IsSelfOrReadOnly(permissions.BasePermission):
    """Allow safe methods to anyone; writes only to the user's own record."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj == request.user
