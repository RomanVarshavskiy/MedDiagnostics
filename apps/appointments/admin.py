from django.contrib import admin
from django.utils.html import format_html

from apps.appointments.models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """Админка для записей на приём с цветными статусами."""

    list_display = (
        "id",
        "user",
        "service",
        "appointment_date",
        "appointment_time",
        "colored_status",  # 🔥 вместо status
        "created_at",
    )

    list_filter = ("status", "appointment_date", "service")
    search_fields = ("user__email", "user__username", "service__name")

    ordering = ("-appointment_date", "-appointment_time")

    readonly_fields = ("created_at",)

    list_select_related = ("user", "service")
    date_hierarchy = "appointment_date"

    # 🔥 Цветной статус
    def colored_status(self, obj):
        """Отображает статус с цветом."""

        colors = {
            "pending": "#ffc107",     # желтый
            "confirmed": "#28a745",   # зеленый
            "canceled": "#dc3545",    # красный
            "completed": "#0d6efd",   # синий
        }

        color = colors.get(obj.status, "black")

        return format_html(
            '<span style="color: white; background-color: {}; padding: 4px 8px; border-radius: 5px;">{}</span>',
            color,
            obj.get_status_display(),
        )

    colored_status.short_description = "Статус"