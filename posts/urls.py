from django.urls import path

from posts.views import (
    HashtagPostsView,
    PostCreateView,
    PostDetailView,
    PostListView,
    compose,
)

app_name = "posts"

urlpatterns = [
    path("", PostListView.as_view(), name="list"),
    path("new/", PostCreateView.as_view(), name="create"),
    path("compose/", compose, name="compose"),
    path("tag/<str:tag>/", HashtagPostsView.as_view(), name="hashtag"),
    path("<uuid:pk>/", PostDetailView.as_view(), name="detail"),
]
