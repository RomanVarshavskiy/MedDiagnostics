from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.core.models import Feedback
from apps.services.models import Service

User = get_user_model()


class HomePageViewTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        Service.objects.create(name="УЗИ", price=1000, is_active=True)
        Service.objects.create(name="МРТ", price=1000, is_active=True)

    def test_home_page_loads(self):
        """Проверка загрузки главной страницы"""
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/home.html")

    def test_services_limit(self):
        """Проверка ограничения количества услуг"""
        response = self.client.get(reverse("core:home"))
        self.assertLessEqual(len(response.context["services"]), 6)

    def test_search_filter(self):
        """Проверка поиска услуг"""
        response = self.client.get(reverse("core:home"), {"q": "УЗИ"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "УЗИ")


class FeedbackViewTest(TestCase):
    def test_feedback_create_success(self):
        """Успешная отправка обратной связи"""
        response = self.client.post(
            reverse("core:feedback"),
            {
                "name": "Тест",
                "email": "test@example.com",
                "message": "Привет",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Feedback.objects.count(), 1)

    def test_feedback_invalid_form(self):
        """Ошибка при некорректной форме"""
        response = self.client.post(
            reverse("core:feedback"),
            {
                "name": "",
                "email": "",
                "message": "",
            },
        )

        self.assertEqual(response.status_code, 200)


class ContactsViewTest(TestCase):
    def test_contacts_page_loads(self):
        """Проверка страницы контактов"""
        response = self.client.get(reverse("core:contacts"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/contacts.html")

    def test_contacts_has_form(self ):
        """Проверка наличия формы обратной связи"""
        response = self.client.get(reverse("core:contacts"))
        self.assertIn("feedback_form", response.context)
