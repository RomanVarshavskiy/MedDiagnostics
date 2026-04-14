import pytest
from apps.appointments.models import Appointment
from apps.users.models import User
from django.urls import reverse
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user1(db):
    return User.objects.create_user(email="user1@test.com", password="pass")


@pytest.fixture
def user2(db):
    return User.objects.create_user(email="user2@test.com", password="pass")


@pytest.mark.django_db
def test_appointment_list_requires_auth(api_client):
    """Проверка: список записей недоступен без авторизации"""

    url = reverse("appointment-list")
    response = api_client.get(url)

    assert response.status_code == 401


@pytest.mark.django_db
def test_user_sees_only_own_appointments(api_client, user1, user2):
    """Проверка: пользователь видит только свои записи"""

    Appointment.objects.create(user=user1)
    Appointment.objects.create(user=user2)

    api_client.force_authenticate(user=user1)

    url = reverse("appointment-list")
    response = api_client.get(url)

    assert response.status_code == 200
    assert len(response.data) == 1

    assert response.data[0]["user"] == user1.id


@pytest.mark.django_db
def test_create_appointment_sets_user(api_client, user1):
    """Проверка: при создании запись привязывается к пользователю"""

    api_client.force_authenticate(user=user1)

    url = reverse("appointment-list")
    response = api_client.post(url, data={})

    assert response.status_code == 201

    appointment = Appointment.objects.first()
    assert appointment is not None
    assert appointment.user == user1


@pytest.mark.django_db
def test_cannot_create_for_another_user(api_client, user1, user2):
    """Проверка: нельзя создать запись от имени другого пользователя"""

    api_client.force_authenticate(user=user1)

    url = reverse("appointment-list")

    response = api_client.post(
        url,
        data={"user": user2.id},  # попытка подмены
    )

    assert response.status_code == 201

    appointment = Appointment.objects.first()
    assert appointment.user == user1


@pytest.mark.django_db
def test_user_cannot_access_foreign_appointment(api_client, user1, user2):
    """Проверка: нельзя получить чужую запись"""

    appt = Appointment.objects.create(user=user2)

    api_client.force_authenticate(user=user1)

    url = reverse("appointment-detail", args=[appt.id])
    response = api_client.get(url)

    assert response.status_code == 404
