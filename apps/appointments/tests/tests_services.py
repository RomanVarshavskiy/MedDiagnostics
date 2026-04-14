from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.appointments.models import Appointment
from apps.appointments.services import create_appointment, send_appointment_confirmation
from apps.services.models import Service

User = get_user_model()


class AppointmentServiceTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")
        self.service = Service.objects.create(name="Тестовая услуга")

        self.cleaned_data = {
            "service": self.service,
            "appointment_date": "2026-01-01",
            "appointment_time": "10:00",
            "notes": "Тестовая заметка",
        }

    @patch("apps.appointments.services.send_mail")
    def test_send_appointment_confirmation_success(self, mock_send_mail):
        """Успешная отправка email подтверждения"""
        appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        send_appointment_confirmation(appointment)

        mock_send_mail.assert_called_once()

    @patch("apps.appointments.services.send_mail", side_effect=Exception("SMTP error"))
    def test_send_appointment_confirmation_error(self, mock_send_mail):
        """Ошибка при отправке email обрабатывается"""
        appointment = Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date="2026-01-01",
            appointment_time="10:00",
        )

        # не должно падать с исключением
        send_appointment_confirmation(appointment)

        mock_send_mail.assert_called_once()

    @patch("apps.appointments.services.send_appointment_confirmation")
    def test_create_appointment_success(self, mock_send_email):
        """Создание записи вызывает отправку письма"""
        appointment = create_appointment(self.user, self.cleaned_data)

        self.assertIsInstance(appointment, Appointment)
        self.assertEqual(appointment.user, self.user)

        mock_send_email.assert_called_once()

    @patch("apps.appointments.services.send_appointment_confirmation")
    def test_create_appointment_fields(self, mock_send_email):
        """Проверка корректного создания записи"""
        appointment = create_appointment(self.user, self.cleaned_data)

        self.assertEqual(appointment.service, self.service)
        self.assertEqual(str(appointment.appointment_date), "2026-01-01")
        self.assertEqual(str(appointment.appointment_time), "10:00")
        self.assertEqual(appointment.notes, "Тестовая заметка")
