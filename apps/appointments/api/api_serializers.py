from rest_framework import serializers
from apps.appointments.models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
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
        