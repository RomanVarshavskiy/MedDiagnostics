from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.users.serializers import PrivateUserSerializer, PublicUserSerializer

User = get_user_model()


class PublicUserSerializerTest(TestCase):
    def setUp(self):
        """Создание тестового пользователя"""
        self.user = User.objects.create_user(
            email="test@example.com",
            password="pass123",
            phone="+380501112233",
        )

    def test_public_serializer_fields(self):
        """Проверка публичных полей"""
        serializer = PublicUserSerializer(self.user)

        data = serializer.data

        self.assertIn("id", data)
        self.assertIn("email", data)
        self.assertIn("phone", data)
        self.assertNotIn("date_of_birth", data)
        self.assertNotIn("avatar", data)


class PrivateUserSerializerTest(TestCase):
    def setUp(self):
        """Создание тестового пользователя"""
        self.user = User.objects.create_user(
            email="test@example.com",
            password="pass123",
            phone="+380501112233",
            date_of_birth="2000-01-01",
        )

    def test_private_serializer_fields(self):
        """Проверка приватных полей"""
        serializer = PrivateUserSerializer(self.user)

        data = serializer.data

        self.assertIn("id", data)
        self.assertIn("email", data)
        self.assertIn("phone", data)
        self.assertIn("date_of_birth", data)

    def test_private_serializer_structure(self):
        """Проверка структуры приватного сериализатора"""
        serializer = PrivateUserSerializer(self.user)

        self.assertEqual(serializer.data["email"], "test@example.com")
        self.assertEqual(serializer.data["phone"], "+380501112233")
