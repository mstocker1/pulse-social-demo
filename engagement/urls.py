from django.urls import path

from engagement.views import CommentListView, add_comment, toggle_reaction

app_name = "engagement"

urlpatterns = [
    path("post/<uuid:post_id>/comments/", CommentListView.as_view(), name="comments"),
    path("post/<uuid:post_id>/comment/", add_comment, name="add-comment"),
    path("post/<uuid:post_id>/react/", toggle_reaction, name="toggle-reaction"),
]
