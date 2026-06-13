"""Health/diagnostic endpoints."""
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.views import APIView


class HealthCheckView(APIView):
    """Liveness probe — returns service status as JSON."""

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({"status": "ok", "service": "pulse"})


def health(request):
    """Plain Django liveness view (no DRF)."""
    return JsonResponse({"status": "ok"})
