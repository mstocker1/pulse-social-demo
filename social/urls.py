from django.urls import path

from social.views import (
    FollowersListView,
    FollowingListView,
    FriendRequestsView,
    follow,
    unfollow,
)

app_name = "social"

urlpatterns = [
    path("requests/", FriendRequestsView.as_view(), name="friend-requests"),
    path("<str:username>/follow/", follow, name="follow"),
    path("<str:username>/unfollow/", unfollow, name="unfollow"),
    path("<str:username>/followers/", FollowersListView.as_view(), name="followers"),
    path("<str:username>/following/", FollowingListView.as_view(), name="following"),
]
