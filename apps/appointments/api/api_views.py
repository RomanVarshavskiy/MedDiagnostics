import logging

from rest_framework import permissions, viewsets

from apps.appointments.models import Appointment

from .api_serializers import AppointmentSerializer

logger = logging.getLogger(__name__)


class AppointmentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с записями на приём."""

    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Возвращает записи текущего пользователя."""
        # пользователь видит только свои записи
        if not self.request.user.is_authenticated:
            return Appointment.objects.none()

        logger.info(f"API: получение записей | пользователь={self.request.user.email}")

        return Appointment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Создаёт запись и привязывает к текущему пользователю."""

        appointment = serializer.save(user=self.request.user)

        logger.info(f"API: создана запись | id={appointment.id} | пользователь={self.request.user.email}")
