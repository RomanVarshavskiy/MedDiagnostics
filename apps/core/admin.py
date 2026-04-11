from django.contrib import admin

from apps.core.models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    """Админка для сообщений обратной связи."""

    list_display = (
        "id",
        "name",
        "email",
        "created_at",
    )

    list_filter = ("created_at",)

    search_fields = (
        "name",
        "email",
        "message",
    )

    ordering = ("-created_at",)

    readonly_fields = ("created_at",)

    fieldsets = (
        ("Отправитель", {
            "fields": ("name", "email")
        }),
        ("Сообщение", {
            "fields": ("message",)
        }),
        ("Служебная информация", {
            "fields": ("created_at",)
        }),
    )