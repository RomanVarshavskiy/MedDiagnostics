from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .services import send_appointment_confirmation, create_appointment

from apps.appointments.forms import AppointmentForm, DiagnosticResultForm
from apps.appointments.models import Appointment, DiagnosticResult
import logging

logger = logging.getLogger(__name__)

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    """
    Создание записи на медицинскую услугу.
    Доступно только авторизованным пользователям.
    """

    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment_form.html"
    success_url = reverse_lazy("appointments:list")

    def form_valid(self, form):
        form.instance.user = self.request.user

        logger.info(
            f"Создание записи | пользователь={self.request.user.email} | "
            f"услуга={form.cleaned_data['service']} | "
            f"дата={form.cleaned_data['appointment_date']} | "
            f"время={form.cleaned_data['appointment_time']}"
        )

        response = super().form_valid(form)

        try:
            send_appointment_confirmation(self.object)
            logger.info(f"Письмо подтверждения отправлено | запись_id={self.object.id}")
        except Exception as e:
            logger.error(
                f"Ошибка отправки письма | запись_id={self.object.id} | ошибка={e}"
            )

        return response


class AppointmentListView(LoginRequiredMixin, ListView):
    """
    Список записей текущего пользователя.
    """

    model = Appointment
    template_name = "appointments/appointment_list.html"
    context_object_name = "appointments"

    def get_queryset(self):
        """Возвращает только записи текущего пользователя."""

        logger.info(f"Получение списка записей | пользователь={self.request.user.email}")

        return (
            Appointment.objects
            .select_related("service")
            .filter(user=self.request.user)
            .order_by("-appointment_date", "-appointment_time")
        )

class DiagnosticResultCreateView(UserPassesTestMixin, CreateView):
    """
    Загрузка результата диагностики (только для персонала).
    """

    model = DiagnosticResult
    form_class = DiagnosticResultForm
    template_name = "appointments/result_form.html"
    success_url = reverse_lazy("appointments:results")

    def test_func(self):
        """Только администратор или врач."""
        return self.request.user.is_staff

    def form_valid(self, form):
        form.instance.user = self.request.user

        logger.info(
            f"Загрузка результата диагностики | пользователь={self.request.user.email}"
        )

        messages.success(self.request, "Результат успешно загружен")
        return super().form_valid(form)


class DiagnosticResultListView(LoginRequiredMixin, ListView):
    """
    Список результатов текущего пользователя.
    """

    model = DiagnosticResult
    template_name = "appointments/result_list.html"
    context_object_name = "results"

    def get_queryset(self):
        return (
            DiagnosticResult.objects
            .select_related("appointment")
            .filter(user=self.request.user)
            .order_by("-created_at")
        )