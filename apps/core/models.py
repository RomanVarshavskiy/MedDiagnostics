from django.db import models


class Feedback(models.Model):
    """Хранит сообщения обратной связи, отправленные пользователями через формы сайта."""

    name = models.CharField(max_length=255)
    email = models.EmailField(verbose_name="email", help_text="Email address")

    message = models.TextField(verbose_name="message", help_text="Текст сообщения")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Возвращает имя отправителя и его email."""
        return f"{self.name} ({self.email})"
