from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from apps.users.models import EmailConfirmation

User = get_user_model()


class RegisterViewTest(TestCase):
    def test_register_user_created(self):
        """Регистрация создаёт пользователя"""
        response = self.client.post(
            reverse("users:register"),
            {
                "email": "test@example.com",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(email="test@example.com").exists())

    def test_user_is_inactive_after_register(self):
        """Пользователь создаётся неактивным"""
        self.client.post(
            reverse("users:register"),
            {
                "email": "test2@example.com",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )

        user = User.objects.get(email="test2@example.com")
        self.assertFalse(user.is_active)

    def test_user_added_to_group(self):
        """Пользователь добавляется в группу"""
        self.client.post(
            reverse("users:register"),
            {
                "email": "test3@example.com",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )

        user = User.objects.get(email="test3@example.com")
        self.assertTrue(Group.objects.filter(user=user, name="Users").exists())


class EmailVerificationTest(TestCase):
    def setUp(self):
        """Создание пользователя и токена"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123", is_active=False)
        self.confirm = EmailConfirmation.objects.create(user=self.user, token="abc123")

    def test_email_verification_activates_user(self):
        """Подтверждение email активирует пользователя"""
        url = reverse("users:email_confirm", args=["abc123"])
        response = self.client.get(url)

        self.user.refresh_from_db()
        self.confirm.refresh_from_db()

        self.assertTrue(self.user.is_active)
        self.assertTrue(self.confirm.is_used)
        self.assertEqual(response.status_code, 302)


class ProfileUpdateViewTest(TestCase):
    def setUp(self):
        """Создание пользователя"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")

    def test_profile_update_requires_login(self):
        """Редактирование профиля требует входа"""
        response = self.client.get(reverse("users:profile_edit"))
        self.assertNotEqual(response.status_code, 200)

    def test_profile_update_success(self):
        """Профиль обновляется успешно"""
        self.client.login(email="test@example.com", password="pass123")

        response = self.client.post(
            reverse("users:profile_edit"),
            {
                "email": "new@example.com",
            },
        )

        self.assertEqual(response.status_code, 302)


class UserListViewTest(TestCase):
    def setUp(self):
        """Создание пользователей"""
        self.staff = User.objects.create_user(email="staff@example.com", password="pass123", is_staff=True)

        self.user = User.objects.create_user(email="user@example.com", password="pass123")

    def test_user_list_requires_permission(self):
        """Список пользователей требует права"""
        self.client.login(email="user@example.com", password="pass123")

        response = self.client.get(reverse("users:users_list"))
        self.assertNotEqual(response.status_code, 200)


class BlockUnblockUserTest(TestCase):
    def setUp(self):
        """Создание пользователей"""
        self.admin = User.objects.create_user(email="admin@example.com", password="pass123", is_staff=True)

        self.user = User.objects.create_user(email="user@example.com", password="pass123")

    def test_block_user(self):
        """Блокировка пользователя"""
        self.client.login(email="admin@example.com", password="pass123")

        response = self.client.post(reverse("users:block", args=[self.user.id]))

        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)

    def test_unblock_user(self):
        """Разблокировка пользователя"""
        self.user.is_active = False
        self.user.save()

        self.client.login(email="admin@example.com", password="pass123")

        response = self.client.post(reverse("users:unblock", args=[self.user.id]))

        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
