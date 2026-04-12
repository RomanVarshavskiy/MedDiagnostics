from django.contrib import admin
from django.utils.html import format_html

from apps.services.models import Service, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админка категорий медицинских услуг."""

    list_display = ("id", "name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("name",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Админка медицинских услуг."""

    list_display = (
        "id",
        "name",
        "category",
        "price",
        "duration",
        "is_active",
        "created_at",
        "image_preview",
    )

    list_filter = (
        "is_active",
        "category",
        "created_at",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = ("-created_at",)

    list_editable = (
        "price",
        "is_active",
    )

    list_select_related = ("category",)

    readonly_fields = ("created_at", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 120px; border-radius: 10px;" />',
                obj.image.url
            )
        return "Нет изображения"

    image_preview.short_description = "Превью"

    fieldsets = (
        ("Основная информация", {
            "fields": ("name", "description", "category", "image")
        }),
        ("Параметры услуги", {
            "fields": ("price", "duration", "is_active")
        }),
        ("Служебная информация", {
            "fields": ("created_at", "image_preview")
        }),
    )