from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.appointments.forms import AppointmentForm, DiagnosticResultForm
from apps.appointments.models import Appointment
from apps.services.models import Service

User = get_user_model()


class AppointmentFormTest(TestCase):
    def setUp(self):
        """Создание тестовых данных"""
        self.user = User.objects.create_user(email="test@example.com", password="pass123")
        self.service = Service.objects.create(name="УЗИ")

    def test_form_valid_data(self):
        """Проверка валидных данных формы"""
        tomorrow = date.today() + timedelta(days=1)

        form = AppointmentForm(
            data={
                "service": self.service.id,
                "appointment_date": tomorrow,
                "appointment_time": "10:00",
                "notes": "Тест",
            }
        )

        self.assertTrue(form.is_valid())

    def test_past_date_invalid(self):
        """Запрет выбора прошедшей даты"""
        yesterday = date.today() - timedelta(days=1)

        form = AppointmentForm(
            data={
                "service": self.service.id,
                "appointment_date": yesterday,
                "appointment_time": "10:00",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("Нельзя выбрать прошедшую дату", str(form.errors))

    def test_time_slot_already_taken(self):
        """Проверка занятости времени"""
        tomorrow = date.today() + timedelta(days=1)

        Appointment.objects.create(
            user=self.user,
            service=self.service,
            appointment_date=tomorrow,
            appointment_time="10:00",
        )

        form = AppointmentForm(
            data={
                "service": self.service.id,
                "appointment_date": tomorrow,
                "appointment_time": "10:00",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("уже занято", str(form.errors))


class DiagnosticResultFormTest(TestCase):
    def test_form_valid(self):
        """Проверка валидной формы результата"""
        form = DiagnosticResultForm(data={"description": "Описание результата"})

        self.assertTrue(form.is_valid())

    def test_description_optional(self):
        """Описание результата не обязательно"""
        form = DiagnosticResultForm(data={})
        self.assertTrue(form.is_valid())
