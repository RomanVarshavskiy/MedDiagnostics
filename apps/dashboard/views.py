from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from apps.appointments.models import Appointment, DiagnosticResult


class DashboardView(LoginRequiredMixin, TemplateView):
    """Личный кабинет пользователя."""

    template_name = "dashboard/dashboard.html"

    def get_context_data(self, **kwargs):
        """Формирование данных для дашборда."""

        context = super().get_context_data(**kwargs)

        user = self.request.user

        appointments = Appointment.objects.filter(user=user).select_related("service")

        context["appointments"] = appointments.order_by("-created_at")[:5]
        context["results"] = DiagnosticResult.objects.filter(user=user).order_by("-created_at")[:5]

        context["stats"] = {
            "total": appointments.count(),
            "pending": appointments.filter(status="pending").count(),
            "confirmed": appointments.filter(status="confirmed").count(),
            "completed": appointments.filter(status="completed").count(),
        }

        return context
