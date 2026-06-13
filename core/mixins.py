"""Reusable view and serializer mixins shared across apps."""
from django.contrib.auth.mixins import AccessMixin
from django.http import JsonResponse


class OwnerScopedQuerysetMixin:
    """Restrict a DRF/Django queryset to objects owned by the current user.

    Views set ``owner_field`` (default ``"author"``) to name the FK back to the
    requesting user.
    """

    owner_field = "author"

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if not user.is_authenticated:
            return qs.none()
        return qs.filter(**{self.owner_field: user})


class AuthorRequiredMixin(AccessMixin):
    """Deny access unless the current user authored the object being edited."""

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if getattr(obj, "author_id", None) != request.user.id:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)


class LoginRequiredJSONMixin:
    """Return a 401 JSON body (not a redirect) for unauthenticated requests."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"detail": "Authentication required."}, status=401)
        return super().dispatch(request, *args, **kwargs)


class TimeStampedSerializerMixin:
    """Expose read-only ``created_at`` / ``updated_at`` on a serializer."""

    timestamp_fields = ("created_at", "updated_at")
