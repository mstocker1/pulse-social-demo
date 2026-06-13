"""Server-rendered messaging views."""
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import DetailView, ListView

from messaging.models import Conversation, Message


class InboxView(LoginRequiredMixin, ListView):
    """All conversations the current user belongs to."""

    template_name = "messaging/inbox.html"
    context_object_name = "conversations"

    def get_queryset(self):
        return Conversation.objects.filter(participants__user=self.request.user)


class ConversationDetailView(LoginRequiredMixin, DetailView):
    """A single conversation thread."""

    model = Conversation
    template_name = "messaging/conversation.html"
    context_object_name = "conversation"


@login_required
def send_message(request, conversation_id):
    """Post a message into a conversation."""
    conversation = get_object_or_404(Conversation, pk=conversation_id)
    Message.objects.create(
        conversation=conversation, sender=request.user, body=request.POST.get("body", "")
    )
    return redirect("messaging:conversation", pk=conversation_id)
