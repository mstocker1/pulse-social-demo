from django.contrib import admin

from messaging.models import Conversation, Message, MessageReaction, Participant


class ParticipantInline(admin.TabularInline):
    model = Participant
    extra = 0


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "is_group", "created_at")
    inlines = [ParticipantInline]


admin.site.register(Message)
admin.site.register(MessageReaction)
