"""DRF serializers for the social graph."""
from accounts.serializers import PublicUserSerializer
from core.serializers import BaseModelSerializer
from social.models import Block, Follow, Friendship, FriendRequest


class FollowSerializer(BaseModelSerializer):
    follower = PublicUserSerializer(read_only=True)
    following = PublicUserSerializer(read_only=True)

    class Meta:
        model = Follow
        fields = ("id", "follower", "following", "created_at")


class FriendRequestSerializer(BaseModelSerializer):
    from_user = PublicUserSerializer(read_only=True)
    to_user = PublicUserSerializer(read_only=True)

    class Meta:
        model = FriendRequest
        fields = ("id", "from_user", "to_user", "status", "created_at")


class FriendshipSerializer(BaseModelSerializer):
    user_a = PublicUserSerializer(read_only=True)
    user_b = PublicUserSerializer(read_only=True)

    class Meta:
        model = Friendship
        fields = ("id", "user_a", "user_b", "created_at")


class BlockSerializer(BaseModelSerializer):
    class Meta:
        model = Block
        fields = ("id", "blocked", "created_at")
