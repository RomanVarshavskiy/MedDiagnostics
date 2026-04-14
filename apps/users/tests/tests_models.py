from django.test import TestCase

from apps.users.models import EmailConfirmation, User


class UserManagerTest(TestCase):
    def test_create_user_success(self):
        """Создание обычного пользователя"""
        user = User.objects.create_user(email="test@example.com", password="pass123")

        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.check_password("pass123"))
        self.assertFalse(user.is_staff)

    def test_create_user_without_email(self):
        """Ошибка при отсутствии email"""
        with self.assertRaises(ValueError):
            User.objects.create_user(email=None)

    def test_create_superuser_success(self):
        """Создание суперпользователя"""
        admin = User.objects.create_superuser(email="admin@example.com", password="pass123")

        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.is_active)

    def test_create_superuser_invalid_flags(self):
        """Ошибка при неправильных флагах"""
        with self.assertRaises(ValueError):
            User.objects.create_superuser(email="admin@example.com", password="pass123", is_staff=False)


class UserModelTest(TestCase):
    def test_user_str(self):
        """Строковое представление пользователя"""
        user = User.objects.create_user(email="test@example.com", password="pass123")

        self.assertEqual(str(user), "test@example.com")


class EmailConfirmationTest(TestCase):
    def setUp(self):
        """Создание пользователя"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")

    def test_email_confirmation_str(self):
        """Строковое представление токена"""
        confirm = EmailConfirmation.objects.create(user=self.user, token="abc123")

        self.assertIn("test@example.com", str(confirm))
        self.assertIn("abc123", str(confirm))

    def test_email_confirmation_fields(self):
        """Проверка полей модели"""
        confirm = EmailConfirmation.objects.create(user=self.user, token="abc123")

        self.assertFalse(confirm.is_used)
        self.assertIsNotNone(confirm.created_at)
