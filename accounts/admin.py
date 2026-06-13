from django.contrib import admin

from accounts.models import EmailVerification, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "display_name", "email", "is_verified", "is_banned")
    list_filter = ("is_verified", "is_banned", "is_staff")
    search_fields = ("username", "email", "display_name")


@admin.register(EmailVerification)
class EmailVerificationAdmin(admin.ModelAdmin):
    list_display = ("user", "token", "expires_at", "consumed_at")
