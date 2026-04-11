from django.contrib import admin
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

    readonly_fields = ("created_at",)

    fieldsets = (
        ("Основная информация", {
            "fields": ("name", "description", "category")
        }),
        ("Параметры услуги", {
            "fields": ("price", "duration", "is_active")
        }),
        ("Служебная информация", {
            "fields": ("created_at",)
        }),
    )
