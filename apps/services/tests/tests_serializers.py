from django.test import TestCase

from apps.services.models import Category, Service
from apps.services.serializers import CategorySerializer, ServiceSerializer


class CategorySerializerTest(TestCase):
    def setUp(self):
        """Создание тестовой категории"""
        self.category = Category.objects.create(name="Диагностика", slug="diagnostics")

    def test_category_serializer(self):
        """Проверка сериализации категории"""
        serializer = CategorySerializer(self.category)

        data = serializer.data

        self.assertEqual(data["name"], "Диагностика")
        self.assertEqual(data["slug"], "diagnostics")
        self.assertIn("id", data)


class ServiceSerializerTest(TestCase):
    def setUp(self):
        """Создание тестовой услуги"""
        self.category = Category.objects.create(name="Диагностика", slug="diagnostics")

        self.service = Service.objects.create(
            name="УЗИ", description="Описание", price=100, duration=30, category=self.category
        )

    def test_service_serializer_structure(self):
        """Проверка структуры сериализатора услуги"""
        serializer = ServiceSerializer(self.service)

        data = serializer.data

        self.assertEqual(data["name"], "УЗИ")
        self.assertEqual(data["price"], 100)
        self.assertEqual(data["category"]["name"], "Диагностика")

    def test_nested_category_serializer(self):
        """Проверка вложенного сериализатора категории"""
        serializer = ServiceSerializer(self.service)

        self.assertIn("category", serializer.data)
        self.assertIn("slug", serializer.data["category"])
