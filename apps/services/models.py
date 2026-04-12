from django.db import models


class Service(models.Model):
    """Медицинская услуга, предоставляемая компанией."""

    category = models.ForeignKey(
        "services.Category",
        on_delete=models.SET_NULL,
        null=True,
        related_name="services"
    )

    name = models.CharField(max_length=255, verbose_name="name", help_text="Название услуги")
    description = models.TextField(blank=True, null=True, verbose_name="description", help_text="Укажите описание")
    price = models.DecimalField(max_digits=10, decimal_places=2)

    duration = models.PositiveIntegerField(
        blank=True, null=True, verbose_name="duration", help_text="Продолжительность в минутах"
    )
    image = models.ImageField(
        upload_to='services/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает название услуги."""
        return self.name


class Category(models.Model):
    """Категория медицинских услуг (УЗИ, анализы, МРТ и т.д.)."""

    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

