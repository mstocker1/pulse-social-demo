"""DRF API for the feed."""
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from feed.services import build_home_timeline, explore_posts
from posts.serializers import PostSerializer


class HomeFeedView(APIView):
    """The authenticated user's home timeline as JSON."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        posts = build_home_timeline(request.user)
        return Response(PostSerializer(posts, many=True).data)


class ExploreFeedView(APIView):
    """Public trending posts as JSON."""

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response(PostSerializer(explore_posts(), many=True).data)
