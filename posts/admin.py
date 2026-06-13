from django.contrib import admin

from posts.models import Hashtag, Media, Mention, Poll, PollOption, Post


class MediaInline(admin.TabularInline):
    model = Media
    extra = 0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "author", "visibility", "like_count", "created_at")
    list_filter = ("visibility", "is_deleted")
    search_fields = ("body", "author__username")
    inlines = [MediaInline]


@admin.register(Hashtag)
class HashtagAdmin(admin.ModelAdmin):
    list_display = ("tag", "use_count")
    search_fields = ("tag",)


admin.site.register(Poll)
admin.site.register(PollOption)
admin.site.register(Mention)
