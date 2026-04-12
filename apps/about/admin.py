from django.contrib import admin
from .models import AboutPage


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)

    list_per_page = 20

    fieldsets = (
        ("📄 Контент страницы", {
            "fields": ("title", "content")
        }),
    )
