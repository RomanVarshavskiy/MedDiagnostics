from django.test import TestCase
from django.urls import reverse

from apps.services.models import Category, Service


class ServiceAPITest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.category = Category.objects.create(name="Диагностика", slug="diagnostics")

        self.service1 = Service.objects.create(name="УЗИ", price=100, is_active=True, category=self.category)

        self.service2 = Service.objects.create(name="МРТ", price=200, is_active=True, category=self.category)

        self.inactive_service = Service.objects.create(
            name="Удалённая", price=50, is_active=False, category=self.category
        )

    def test_service_list_api(self):
        """Получение списка активных услуг"""
        url = reverse("services-api:list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

    def test_service_list_excludes_inactive(self):
        """Проверка исключения неактивных услуг"""
        url = reverse("services-api:list")
        response = self.client.get(url)

        names = [item["name"] for item in response.data]

        self.assertNotIn("Удалённая", names)

    def test_service_detail_api(self):
        """Получение деталей услуги"""
        url = reverse("services-api:detail", args=[self.service1.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "УЗИ")

    def test_service_detail_only_active(self):
        """Неактивная услуга недоступна"""
        url = reverse("services-api:detail", args=[self.inactive_service.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
