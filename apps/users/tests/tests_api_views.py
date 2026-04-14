from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

User = get_user_model()


class UserAPITest(APITestCase):
    def setUp(self):
        """Создание тестовых пользователей"""
        self.user = User.objects.create_user(email="user@example.com", password="pass123")

        self.other_user = User.objects.create_user(email="other@example.com", password="pass123")

        self.admin = User.objects.create_superuser(email="admin@example.com", password="pass123")

    def test_user_create_api(self):
        """Создание пользователя через API"""
        url = reverse("users-api:create")

        response = self.client.post(
            url,
            {
                "email": "new@example.com",
                "password": "StrongPass123",
            },
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(email="new@example.com").exists())

    def test_user_list_api(self):
        """Получение списка пользователей"""
        url = reverse("users-api:list")

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    def test_user_retrieve_public(self):
        """Просмотр чужого профиля (публичный сериализатор)"""
        url = reverse("users-api:detail", args=[self.other_user.id])

        self.client.force_authenticate(user=self.user)
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertIn("email", response.data)

    def test_user_retrieve_self_private(self):
        """Просмотр своего профиля (приватный сериализатор)"""
        url = reverse("users-api:detail", args=[self.user.id])

        self.client.force_authenticate(user=self.user)
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertIn("date_of_birth", response.data)

    def test_user_update_self(self):
        """Обновление собственного профиля"""
        url = reverse("users-api:update", args=[self.user.id])

        self.client.force_authenticate(user=self.user)

        response = self.client.put(
            url,
            {
                "email": "updated@example.com",
                "phone": "123456789",
            },
        )

        self.assertEqual(response.status_code, 200)

    def test_user_update_forbidden(self):
        """Запрет обновления чужого профиля"""
        url = reverse("users-api:update", args=[self.other_user.id])

        self.client.force_authenticate(user=self.user)

        response = self.client.put(
            url,
            {
                "email": "hack@example.com",
            },
        )

        self.assertIn(response.status_code, [403, 404])

    def test_user_delete_self(self):
        """Удаление собственного аккаунта"""
        url = reverse("users-api:delete", args=[self.user.id])

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(url)

        self.assertEqual(response.status_code, 204)

    def test_user_delete_forbidden(self):
        """Запрет удаления чужого пользователя"""
        url = reverse("users-api:delete", args=[self.other_user.id])

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(url)

        self.assertIn(response.status_code, [403, 404])

