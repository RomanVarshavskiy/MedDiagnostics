import pytest
from datetime import date, time

from apps.appointments.api.api_serializers import AppointmentSerializer
from apps.appointments.models import Appointment


@pytest.mark.django_db
def test_serializer_valid_data(user, service):
    """Сериализатор валиден при корректных данных"""
    data = {
        "service": service.id,
        "appointment_date": date.today(),
        "appointment_time": "10:00",
        "notes": "Тестовая запись",
    }

    serializer = AppointmentSerializer(data=data)

    assert serializer.is_valid(), serializer.errors


@pytest.mark.django_db
def test_serializer_creates_appointment(user, service):
    """Сериализатор создаёт запись"""
    data = {
        "service": service.id,
        "appointment_date": date.today(),
        "appointment_time": "11:00",
        "notes": "Создание записи",
    }

    serializer = AppointmentSerializer(data=data)
    assert serializer.is_valid()

    appointment = serializer.save(user=user)

    assert isinstance(appointment, Appointment)
    assert appointment.user == user
    assert appointment.service == service
    assert appointment.notes == "Создание записи"


@pytest.mark.django_db
def test_status_read_only(user, service):
    """Поле status доступно только для чтения"""
    data = {
        "service": service.id,
        "appointment_date": date.today(),
        "appointment_time": "12:00",
        "status": "confirmed",
    }

    serializer = AppointmentSerializer(data=data)
    assert serializer.is_valid(), serializer.errors

    appointment = serializer.save(user=user)

    # статус должен остаться по умолчанию
    assert appointment.status == "pending"


@pytest.mark.django_db
def test_serializer_missing_required_fields():
    """Ошибка при отсутствии обязательных полей"""
    serializer = AppointmentSerializer(data={})

    assert not serializer.is_valid()
    assert "service" in serializer.errors
    assert "appointment_date" in serializer.errors
    assert "appointment_time" in serializer.errors


@pytest.mark.django_db
def test_serializer_output_fields(user, service):
    """Сериализатор возвращает корректные поля"""
    appointment = Appointment.objects.create(
        user=user,
        service=service,
        appointment_date=date.today(),
        appointment_time=time(13, 0),
        notes="Проверка output",
    )

    serializer = AppointmentSerializer(instance=appointment)
    data = serializer.data

    assert "id" in data
    assert "service" in data
    assert "appointment_date" in data
    assert "appointment_time" in data
    assert "status" in data
    assert "notes" in data


@pytest.mark.django_db
def test_serializer_representation_values(user, service):
    """Сериализатор корректно возвращает значения"""
    appointment = Appointment.objects.create(
        user=user,
        service=service,
        appointment_date=date.today(),
        appointment_time=time(14, 0),
        notes="Тест значений",
    )

    serializer = AppointmentSerializer(instance=appointment)
    data = serializer.data

    assert data["service"] == service.id
    assert data["notes"] == "Тест значений"
    assert data["status"] == "pending"