from django.contrib import admin

from engagement.models import Bookmark, Comment, Like, Reaction

admin.site.register(Comment)
admin.site.register(Reaction)
admin.site.register(Like)
admin.site.register(Bookmark)
