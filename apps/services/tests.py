from django.test import TestCase, Client
from django.urls import reverse

from apps.services.models import Service, Category
from django.contrib.auth import get_user_model


User = get_user_model()


class ServiceModelTests(TestCase):
    """Тест модели Service"""

    def setUp(self):
        self.category = Category.objects.create(
            name="Diagnostics",
            slug="diagnostics"
        )

    def test_create_service(self):
        service = Service.objects.create(
            name="MRI",
            description="Magnetic Resonance Imaging",
            price=500,
            duration=30,
            category=self.category,
            is_active=True
        )

        self.assertEqual(str(service), "MRI")
        self.assertEqual(service.category.name, "Diagnostics")


class ServiceListViewTests(TestCase):
    """Тест списка услуг (фильтры + поиск)"""

    def setUp(self):
        self.client = Client()

        self.category = Category.objects.create(
            name="Lab",
            slug="lab"
        )

        Service.objects.create(
            name="Blood Test",
            price=100,
            category=self.category,
            is_active=True
        )

        Service.objects.create(
            name="MRI Scan",
            price=500,
            category=self.category,
            is_active=True
        )

        Service.objects.create(
            name="Inactive Service",
            price=999,
            category=self.category,
            is_active=False
        )

    def test_only_active_services(self):
        response = self.client.get(reverse("services:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blood Test")
        self.assertContains(response, "MRI Scan")
        self.assertNotContains(response, "Inactive Service")

    def test_search_filter(self):
        response = self.client.get(reverse("services:list"), {"search": "MRI"})

        self.assertContains(response, "MRI Scan")
        self.assertNotContains(response, "Blood Test")

    def test_price_filter_min(self):
        response = self.client.get(reverse("services:list"), {"min_price": 200})

        self.assertContains(response, "MRI Scan")
        self.assertNotContains(response, "Blood Test")

    def test_price_filter_max(self):
        response = self.client.get(reverse("services:list"), {"max_price": 200})

        self.assertContains(response, "Blood Test")
        self.assertNotContains(response, "MRI Scan")


class ServiceDetailViewTests(TestCase):
    """Тест страницы услуги"""

    def setUp(self):
        self.client = Client()

        self.category = Category.objects.create(
            name="Imaging",
            slug="imaging"
        )

        self.service = Service.objects.create(
            name="CT Scan",
            price=300,
            category=self.category,
            is_active=True
        )

    def test_detail_page(self):
        url = reverse("services:detail", args=[self.service.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CT Scan")
        self.assertContains(response, "300")


class ServiceCRUDPermissionTests(TestCase):
    """Тест доступа к CRUD (только staff)"""

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            email="user@test.com",
            password="testpass123",
            is_staff=False
        )

        self.admin = User.objects.create_user(
            email="admin@test.com",
            password="testpass123",
            is_staff=True
        )

        self.category = Category.objects.create(
            name="Test",
            slug="test"
        )

    def test_non_staff_cannot_create_service(self):
        self.client.login(email="user@test.com", password="testpass123")

        url = reverse("services:create")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 403)

    def test_staff_can_create_service(self):
        self.client.login(email="admin@test.com", password="testpass123")

        url = reverse("services:create")

        response = self.client.post(url, {
            "name": "New Service",
            "description": "Test",
            "price": 100,
            "duration": 10,
            "is_active": True,
            "category": self.category.id
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Service.objects.filter(name="New Service").exists())
