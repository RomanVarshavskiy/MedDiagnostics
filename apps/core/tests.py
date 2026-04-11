from django.test import TestCase, Client
from django.urls import reverse

from apps.core.models import Feedback
from apps.services.models import Service


class HomePageTests(TestCase):
    """Тест главной страницы"""

    def setUp(self):
        self.client = Client()

        Service.objects.create(
            name="MRI",
            description="Magnetic Resonance Imaging",
            price=500,
            is_active=True
        )

        Service.objects.create(
            name="CT Scan",
            description="Computed Tomography",
            price=300,
            is_active=True
        )

    def test_home_page_status(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)

    def test_services_displayed(self):
        response = self.client.get(reverse("core:home"))

        self.assertContains(response, "MRI")
        self.assertContains(response, "CT Scan")

    def test_search_filter(self):
        response = self.client.get(reverse("core:home"), {"q": "MRI"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "MRI")
        self.assertNotContains(response, "CT Scan")


class FeedbackTests(TestCase):
    """Тест формы обратной связи"""

    def setUp(self):
        self.client = Client()

    def test_feedback_create_success(self):
        response = self.client.post(reverse("core:home"), {
            "name": "John Doe",
            "email": "john@test.com",
            "message": "Hello!"
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Feedback.objects.count(), 1)

        feedback = Feedback.objects.first()
        self.assertEqual(feedback.name, "John Doe")
        self.assertEqual(feedback.email, "john@test.com")
        self.assertEqual(feedback.message, "Hello!")

    def test_feedback_empty_post(self):
        response = self.client.post(reverse("core:home"), {
            "name": "",
            "email": "",
            "message": ""
        })

        # не должно создаться
        self.assertEqual(Feedback.objects.count(), 0)


class CoreModelTests(TestCase):
    """Тест модели Feedback"""

    def test_feedback_str(self):
        feedback = Feedback.objects.create(
            name="Alice",
            email="alice@test.com",
            message="Test message"
        )

        self.assertEqual(str(feedback), "Alice (alice@test.com)")