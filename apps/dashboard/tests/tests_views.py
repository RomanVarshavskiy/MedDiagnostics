from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.appointments.models import Appointment, DiagnosticResult
from apps.services.models import Service

User = get_user_model()


class DashboardViewTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")
        self.service = Service.objects.create(name="УЗИ")

    def test_dashboard_requires_login(self):
        """Доступ требует авторизации"""
        response = self.client.get(reverse("dashboard:home"))
        self.assertNotEqual(response.status_code, 200)

    def test_dashboard_loads(self):
        """Загрузка личного кабинета"""
        self.client.login(email="test@example.com", password="pass123")
        response = self.client.get(reverse("dashboard:home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "dashboard/dashboard.html")

    def test_context_contains_appointments(self):
        """Контекст содержит записи пользователя"""
        self.client.login(email="test@example.com", password="pass123")

        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
            status="pending",
        )

        response = self.client.get(reverse("dashboard:home"))

        self.assertIn("appointments", response.context)
        self.assertLessEqual(len(response.context["appointments"]), 5)

    def test_context_contains_results(self):
        """Контекст содержит результаты диагностики"""
        self.client.login(email="test@example.com", password="pass123")

        appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        DiagnosticResult.objects.create(user=self.user, appointment=appointment, file="results/test.pdf")

        response = self.client.get(reverse("dashboard:home"))

        self.assertIn("results", response.context)
        self.assertLessEqual(len(response.context["results"]), 5)

    def test_stats_calculation(self):
        """Проверка расчёта статистики"""
        self.client.login(email="test@example.com", password="pass123")

        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
            status="pending",
        )

        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-02",
            appointment_time="11:00",
            status="confirmed",
        )

        response = self.client.get(reverse("dashboard:home"))

        stats = response.context["stats"]

        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["pending"], 1)
        self.assertEqual(stats["confirmed"], 1)
