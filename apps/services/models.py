from django.db import models


class Service(models.Model):
    """Представляет медицинскую услугу, предоставляемую компанией."""

    name = models.CharField(max_length=255, verbose_name="name", help_text="Название услуги")
    description = models.TextField(blank=True, null=True, verbose_name="description", help_text="Укажите описание")
    price = models.DecimalField(max_digits=10, decimal_places=2)

    duration = models.PositiveIntegerField(
        blank=True, null=True, verbose_name="duration", help_text="Продолжительность в минутах"
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает название услуги."""
        return self.name
