from rest_framework import serializers

from apps.services.models import Category, Service


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор категорий услуг."""

    class Meta:
        """Настройки сериализатора категории."""

        model = Category
        fields = ["id", "name", "slug"]


class ServiceSerializer(serializers.ModelSerializer):
    """Сериализатор услуг."""

    category = CategorySerializer()
    price = serializers.IntegerField()

    class Meta:
        """Настройки сериализатора услуги."""

        model = Service
        fields = [
            "id",
            "name",
            "description",
            "price",
            "duration",
            "category",
        ]
