import logging

from rest_framework import viewsets, permissions
from apps.appointments.models import Appointment
from .api_serializers import AppointmentSerializer

logger = logging.getLogger(__name__)

class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # 🔐 пользователь видит только свои записи
        logger.info(f"API: получение записей | пользователь={self.request.user.email}")

        return Appointment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        appointment = serializer.save(user=self.request.user)

        logger.info(
            f"API: создана запись | id={appointment.id} | пользователь={self.request.user.email}"
        )