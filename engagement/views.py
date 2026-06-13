"""Server-rendered engagement views."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView

from engagement.models import Comment, Reaction
from posts.models import Post


class CommentListView(ListView):
    """All comments on a given post."""

    template_name = "engagement/comments.html"
    context_object_name = "comments"

    def get_queryset(self):
        self.post = get_object_or_404(Post, pk=self.kwargs["post_id"])
        return self.post.comments.select_related("author")


@login_required
def add_comment(request, post_id):
    """Add a comment to a post and return to it."""
    post = get_object_or_404(Post, pk=post_id)
    Comment.objects.create(post=post, author=request.user, body=request.POST.get("body", ""))
    return redirect("posts:detail", pk=post_id)


@login_required
def toggle_reaction(request, post_id):
    """Set or clear the current user's reaction on a post."""
    post = get_object_or_404(Post, pk=post_id)
    kind = request.POST.get("kind", Reaction.Kind.LIKE)
    reaction, created = Reaction.objects.get_or_create(
        post=post, user=request.user, defaults={"kind": kind}
    )
    if not created:
        reaction.delete()
    return redirect("posts:detail", pk=post_id)
