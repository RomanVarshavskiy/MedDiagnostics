from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.services.models import Category, Service

User = get_user_model()


class ServiceViewsTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.category = Category.objects.create(name="Диагностика", slug="diagnostics")

        self.service1 = Service.objects.create(name="УЗИ", price=100, is_active=True, category=self.category)

        self.service2 = Service.objects.create(name="МРТ", price=200, is_active=True, category=self.category)

        self.user = User.objects.create_user(email="user@test.com", password="pass123")

        self.staff = User.objects.create_user(email="staff@test.com", password="pass123", is_staff=True)

    def test_service_list_loads(self):
        """Загрузка списка услуг"""
        response = self.client.get(reverse("services:list"))
        self.assertEqual(response.status_code, 200)

    def test_service_search_filter(self):
        """Поиск услуг по названию"""
        response = self.client.get(reverse("services:list"), {"search": "УЗИ"})
        self.assertContains(response, "УЗИ")

    def test_service_price_filter(self):
        """Фильтр по цене"""
        response = self.client.get(reverse("services:list"), {"min_price": 150})
        self.assertNotContains(response, "УЗИ")

    def test_service_category_filter(self):
        """Фильтр по категории"""
        response = self.client.get(reverse("services:list"), {"category": "diagnostics"})
        self.assertEqual(response.status_code, 200)

    def test_service_detail(self):
        """Страница детали услуги"""
        response = self.client.get(reverse("services:detail", args=[self.service1.id]))
        self.assertEqual(response.status_code, 200)


class ServiceStaffViewsTest(TestCase):
    def setUp(self):
        """Создание пользователей"""
        self.user = User.objects.create_user(email="user@test.com", password="pass123")

        self.staff = User.objects.create_user(email="staff@test.com", password="pass123", is_staff=True)

    def test_create_requires_login(self):
        """Создание требует авторизации"""
        response = self.client.get(reverse("services:create"))
        self.assertNotEqual(response.status_code, 200)

    def test_staff_can_create(self):
        """Сотрудник может создать услугу"""
        self.client.login(email="staff@test.com", password="pass123")

        response = self.client.get(reverse("services:create"))
        self.assertEqual(response.status_code, 200)

    def test_user_cannot_create(self):
        """Обычный пользователь не может создавать"""
        self.client.login(email="user@test.com", password="pass123")

        response = self.client.get(reverse("services:create"))
        self.assertNotEqual(response.status_code, 200)
