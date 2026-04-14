from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.appointments.models import Appointment, DiagnosticResult
from apps.services.models import Service

User = get_user_model()


class AppointmentModelTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")
        self.service = Service.objects.create(name="УЗИ")

    def test_appointment_str(self):
        """Проверка строкового представления"""
        appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        expected = f"{self.user} | {self.service} | 2026-01-01 10:00:00"
        self.assertIn(str(self.service), str(appointment))
        self.assertIn("2026-01-01", str(appointment))

    def test_default_status(self):
        """Проверка статуса по умолчанию"""
        appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )
        self.assertEqual(appointment.status, "pending")

    def test_unique_constraint(self):
        """Проверка уникальности слота записи"""
        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        with self.assertRaises(Exception):
            Appointment.objects.create(
                user=self.user,
                service=self.service,
                appointment_date="2026-01-01",
                appointment_time="10:00",
            )


class DiagnosticResultModelTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")
        self.service = Service.objects.create(name="МРТ")

        self.appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

    def test_diagnostic_result_str(self):
        """Проверка строкового представления результата"""
        result = DiagnosticResult.objects.create(
            user=self.user, appointment=self.appointment, file="results/test.pdf", description="Описание"
        )

        self.assertIn(str(self.user), str(result))
        self.assertIn(str(self.appointment), str(result))

    def test_diagnostic_result_relation(self):
        """Проверка связи с записью"""
        result = DiagnosticResult.objects.create(user=self.user, appointment=self.appointment, file="results/test.pdf")

        self.assertEqual(result.appointment, self.appointment)
        self.assertEqual(result.user, self.user)
