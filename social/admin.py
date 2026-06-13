from django.contrib import admin

from social.models import Block, Follow, Friendship, FriendRequest

admin.site.register(Follow)
admin.site.register(FriendRequest)
admin.site.register(Friendship)
admin.site.register(Block)
