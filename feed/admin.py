from django.contrib import admin

from feed.models import FeedPreference, TimelineEntry

admin.site.register(TimelineEntry)
admin.site.register(FeedPreference)
