from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.users.forms import CustomUserCreationForm, CustomUserLoginForm, ProfileUpdateForm

User = get_user_model()


class CustomUserCreationFormTest(TestCase):
    def test_valid_form(self):
        """Валидная регистрационная форма"""
        form = CustomUserCreationForm(
            data={
                "email": "test@example.com",
                "phone": "+380501112233",
                "date_of_birth": "2000-01-01",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            }
        )

        self.assertTrue(form.is_valid())

    def test_password_mismatch(self):
        """Несовпадение паролей"""
        form = CustomUserCreationForm(
            data={
                "email": "test@example.com",
                "password1": "12345678",
                "password2": "different",
            }
        )

        self.assertFalse(form.is_valid())

    def test_email_required(self):
        """Email обязателен"""
        form = CustomUserCreationForm(
            data={
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            }
        )

        self.assertFalse(form.is_valid())


class CustomUserLoginFormTest(TestCase):
    def test_login_form_valid(self):
        """Валидная форма входа"""
        form = CustomUserLoginForm(
            data={
                "username": "test@example.com",
                "password": "pass123",
            }
        )

        self.assertTrue(form.is_valid())

    def test_login_missing_fields(self):
        """Пустые поля входа"""
        form = CustomUserLoginForm(data={})

        self.assertFalse(form.is_valid())


class ProfileUpdateFormTest(TestCase):
    def setUp(self):
        """Создание пользователя"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")

    def test_profile_update_valid(self):
        """Валидное обновление профиля"""
        form = ProfileUpdateForm(
            data={
                "email": "new@example.com",
                "phone": "+380501112233",
                "date_of_birth": "2000-01-01",
            },
            instance=self.user,
        )

        self.assertTrue(form.is_valid())

    def test_profile_update_partial(self):
        """Частичное обновление профиля"""
        form = ProfileUpdateForm(
            data={
                "email": "new@example.com",
            },
            instance=self.user,
        )

        self.assertTrue(form.is_valid())

    def test_profile_update_widgets(self):
        """Проверка CSS классов"""
        form = ProfileUpdateForm(instance=self.user)

        self.assertIn("form-control", form.fields["email"].widget.attrs.get("class", ""))
        self.assertIn("form-control", form.fields["phone"].widget.attrs.get("class", ""))
