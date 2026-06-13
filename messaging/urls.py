from django.urls import path

from messaging.views import ConversationDetailView, InboxView, send_message

app_name = "messaging"

urlpatterns = [
    path("", InboxView.as_view(), name="inbox"),
    path("<uuid:pk>/", ConversationDetailView.as_view(), name="conversation"),
    path("<uuid:conversation_id>/send/", send_message, name="send"),
]
