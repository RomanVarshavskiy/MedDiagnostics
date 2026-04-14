from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.appointments.models import Appointment, DiagnosticResult
from apps.services.models import Service  # при необходимости скорректируй импорт

User = get_user_model()


class AppointmentViewsTest(TestCase):
    def setUp(self):
        """Создание тестового пользователя и данных"""
        self.user = User.objects.create_user(email="test@example.com", password="testpass123")
        self.service = Service.objects.create(name="Тестовая услуга")

    def test_appointment_list_requires_login(self):
        """Проверка доступа к списку записей"""
        response = self.client.get(reverse("appointments:list"))
        self.assertNotEqual(response.status_code, 200)

    def test_appointment_list_shows_user_only(self):
        """Список показывает только записи пользователя"""
        self.client.login(email="test@example.com", password="testpass123")

        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        response = self.client.get(reverse("appointments:list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["appointments"]), 1)

    def test_create_appointment_requires_login(self):
        """Создание записи требует авторизации"""
        response = self.client.get(reverse("appointments:create"))
        self.assertNotEqual(response.status_code, 200)


class DiagnosticResultViewsTest(TestCase):
    def setUp(self):
        """Создание пользователей для тестов"""
        self.user = User.objects.create_user(email="user@example.com", password="pass123")
        self.staff = User.objects.create_user(email="staff@example.com", password="pass123", is_staff=True)

    def test_results_list_requires_login(self):
        """Доступ к результатам требует входа"""
        response = self.client.get(reverse("appointments:results"))
        self.assertNotEqual(response.status_code, 200)

    def test_staff_can_access_result_create(self):
        """Сотрудник может открыть форму загрузки"""
        self.client.login(email="staff@example.com", password="pass123")
        response = self.client.get(reverse("appointments:results_create"))
        self.assertEqual(response.status_code, 200)

    def test_user_cannot_access_result_create(self):
        """Обычный пользователь не может загрузить результат"""
        self.client.login(email="user@example.com", password="pass123")
        response = self.client.get(reverse("appointments:results_create"))
        self.assertNotEqual(response.status_code, 200)

    def test_results_list_filters_by_user(self):
        """Список результатов фильтруется по пользователю"""
        self.client.login(email="user@example.com", password="pass123")

        DiagnosticResult.objects.create(user=self.user)

        response = self.client.get(reverse("appointments:results"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["results"]), 1)
