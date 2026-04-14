from django.test import TestCase

from apps.services.models import Category, Service


class CategoryModelTest(TestCase):
    def setUp(self):
        """Создание тестовой категории"""
        self.category = Category.objects.create(name="Диагностика", slug="diagnostics")

    def test_category_str(self):
        """Проверка строкового представления категории"""
        self.assertEqual(str(self.category), "Диагностика")

    def test_category_fields(self):
        """Проверка сохранения полей категории"""
        self.assertEqual(self.category.name, "Диагностика")
        self.assertEqual(self.category.slug, "diagnostics")


class ServiceModelTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.category = Category.objects.create(name="Анализы", slug="analyses")

        self.service = Service.objects.create(
            name="УЗИ", description="Описание", price=100, duration=30, category=self.category, is_active=True
        )

    def test_service_str(self):
        """Проверка строкового представления услуги"""
        self.assertEqual(str(self.service), "УЗИ")

    def test_service_fields(self):
        """Проверка сохранения полей услуги"""
        self.assertEqual(self.service.name, "УЗИ")
        self.assertEqual(self.service.price, 100)
        self.assertEqual(self.service.duration, 30)
        self.assertTrue(self.service.is_active)

    def test_service_category_relation(self):
        """Проверка связи с категорией"""
        self.assertEqual(self.service.category, self.category)

    def test_service_optional_fields(self):
        """Проверка необязательных полей"""
        service = Service.objects.create(name="МРТ", price=200)

        self.assertIsNone(service.description)
        self.assertIsNone(service.duration)
