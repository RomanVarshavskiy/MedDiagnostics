from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.appointments.models import Appointment


class DashboardAPIView(APIView):
    """Личный кабинет пациента (агрегация данных)."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        appointments = Appointment.objects.filter(user=user)

        return Response(
            {
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "name": user.get_full_name(),
                },
                "stats": {
                    "appointments_total": appointments.count(),
                    "appointments_completed": appointments.filter(status="completed").count(),
                    "appointments_pending": appointments.filter(status="pending").count(),
                },
                "recent_appointments": [
                    {
                        "service": a.service.name,
                        "date": a.appointment_date,
                        "time": a.appointment_time,
                        "status": a.status,
                    }
                    for a in appointments.order_by("-created_at")[:5]
                ],
            }
        )
