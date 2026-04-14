from rest_framework import serializers

from apps.appointments.models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    """Сериализатор для модели записи на приём."""

    class Meta:
        """Настройки сериализатора записи."""

        model = Appointment
        fields = [
            "id",
            "service",
            "appointment_date",
            "appointment_time",
            "status",
            "notes",
        ]
        read_only_fields = ["status"]
