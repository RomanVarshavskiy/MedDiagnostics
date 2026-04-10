from django.conf import settings
from django.db import models

from apps.services.models import Service


class Appointment(models.Model):
    """Запись пользователя на медицинскую услугу."""

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("canceled", "Canceled"),
        ("completed", "Completed"),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    appointment_date = models.DateField()
    appointment_time = models.TimeField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает строковое представление записи."""
        return f"{self.user} - {self.service}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["service", "appointment_date", "appointment_time"],
                name="unique_appointment_slot"
            )
        ]


class DiagnosticResult(models.Model):
    """Хранит результаты диагностики пользователя."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    file = models.FileField(upload_to="results/")
    description = models.TextField(
        blank=True, null=True, verbose_name="description", help_text="Описание результата диагностики"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает строковое представление результата диагностики."""
        return f"Result for {self.user}"


