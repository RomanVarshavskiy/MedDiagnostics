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

    appointment_date = models.DateField(db_index=True)
    appointment_time = models.TimeField(db_index=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает строковое представление записи."""
        return f"{self.user} | {self.service} | {self.appointment_date} {self.appointment_time}"

    class Meta:
        indexes = [
            models.Index(fields=["appointment_date", "appointment_time"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["service", "appointment_date", "appointment_time"],
                name="unique_appointment_slot"
            )
        ]
        ordering = ["-appointment_date", "-appointment_time"]
        verbose_name = "Запись"
        verbose_name_plural = "Записи"


class DiagnosticResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    appointment = models.ForeignKey(
        Appointment,
        on_delete=models.CASCADE,
        related_name="results"
    )

    file = models.FileField(upload_to="results/")
    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="diagnostic_results"
    )

    def __str__(self):
        """Возвращает строковое представление результата диагностики."""
        return f"{self.user} - {self.appointment} ({self.created_at.date()})"


