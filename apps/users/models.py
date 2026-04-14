from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


class UserManager(BaseUserManager):
    """Менеджер модели пользователя с авторизацией по email."""

    def create_user(self, email, password=None, **extra_fields):
        """Создаёт обычного пользователя."""
        if not email:
            raise ValueError("Email must be provided")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Создаёт суперпользователя."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True")

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    """Пользователь с авторизацией по email."""

    username = None

    email = models.EmailField(unique=True, verbose_name="email", help_text="Email address")

    phone = models.CharField(max_length=11, blank=True, null=True, verbose_name="phone", help_text="Phone number")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="date_of_birth")
    avatar = models.ImageField(
        upload_to="users/avatars", blank=True, null=True, verbose_name="avatar", help_text="Avatar"
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        """Строковое представление пользователя."""
        return self.email


class EmailConfirmation(models.Model):
    """Модель подтверждения email."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="email_confirmations")
    token = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        """Возвращает email и токен."""

        return f"{self.user.email} - {self.token}"
