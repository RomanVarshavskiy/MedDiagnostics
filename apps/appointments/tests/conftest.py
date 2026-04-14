import pytest
from django.contrib.auth import get_user_model
from apps.services.models import Service

User = get_user_model()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="test",
        email="test@test.com",
        password="password123"
    )


@pytest.fixture
def service(db):
    return Service.objects.create(name="Тестовая услуга", price=100)
