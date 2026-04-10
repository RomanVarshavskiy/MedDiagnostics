from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from apps.appointments.forms import AppointmentForm, DiagnosticResultForm
from apps.appointments.models import Appointment, DiagnosticResult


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
        """Привязывает запись к текущему пользователю."""
        form.instance.user = self.request.user

        messages.success(self.request, "Вы успешно записались на приём!")
        return super().form_valid(form)


class AppointmentListView(LoginRequiredMixin, ListView):
    """
    Список записей текущего пользователя.
    """

    model = Appointment
    template_name = "appointments/appointment_list.html"
    context_object_name = "appointments"

    def get_queryset(self):
        """Возвращает только записи текущего пользователя."""
        return Appointment.objects.filter(user=self.request.user).order_by("-appointment_date", "-appointment_time")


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
        return DiagnosticResult.objects.filter(user=self.request.user).order_by("-created_at")