from django.contrib import admin

from profiles.models import Badge, Profile, ProfileLink


class ProfileLinkInline(admin.TabularInline):
    model = ProfileLink
    extra = 0


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "location", "is_private")
    search_fields = ("user__username", "location")
    inlines = [ProfileLinkInline]


admin.site.register(Badge)
