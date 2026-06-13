"""Server-rendered post views."""
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView

from posts.models import Hashtag, Post


class PostListView(ListView):
    """The public timeline of recent original posts."""

    template_name = "posts/post_list.html"
    context_object_name = "posts"
    paginate_by = 25

    def get_queryset(self):
        return Post.objects.public().originals().select_related("author")


class PostDetailView(DetailView):
    """A single post with its replies."""

    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"


class PostCreateView(LoginRequiredMixin, CreateView):
    """Compose a new post (full-page form)."""

    model = Post
    fields = ["body", "visibility"]
    template_name = "posts/post_form.html"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("posts:detail", args=[self.object.pk])


class HashtagPostsView(ListView):
    """All public posts carrying a given hashtag."""

    template_name = "posts/hashtag.html"
    context_object_name = "posts"

    def get_queryset(self):
        self.hashtag = get_object_or_404(Hashtag, tag=self.kwargs["tag"])
        return self.hashtag.posts.public()


def compose(request):
    """Lightweight inline composer (function-based)."""
    if request.method == "POST":
        Post.objects.create(author=request.user, body=request.POST.get("body", ""))
        return redirect("feed:home")
    return render(request, "posts/compose.html", {})
