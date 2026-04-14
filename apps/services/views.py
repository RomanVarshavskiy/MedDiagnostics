import logging

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from apps.services.forms import ServiceForm
from apps.services.models import Service

logger = logging.getLogger(__name__)


class ServiceListView(ListView):
    """Список услуг с фильтрацией."""

    model = Service
    template_name = "services/service_list.html"
    context_object_name = "services"

    def get_queryset(self):
        """Фильтрация списка услуг."""

        logger.info("Просмотр списка услуг")

        queryset = Service.objects.filter(is_active=True)

        search = self.request.GET.get("search")
        if search:
            logger.info(f"Поиск услуг: {search}")

            queryset = queryset.filter(name__icontains=search)

        category = self.request.GET.get("category")
        if category:
            queryset = queryset.filter(category__slug=category)

        min_price = self.request.GET.get("min_price")
        max_price = self.request.GET.get("max_price")

        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset


class ServiceDetailView(DetailView):
    """Детальная страница услуги."""

    model = Service
    template_name = "services/service_detail.html"
    context_object_name = "service"


class StaffRequiredMixin(UserPassesTestMixin):
    """Доступ только для сотрудников."""

    def test_func(self):
        """Проверка staff-доступа."""

        return self.request.user.is_staff


class ServiceCreateView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    """Создание услуги."""

    model = Service
    form_class = ServiceForm
    template_name = "services/service_form.html"
    success_url = reverse_lazy("services:list")


class ServiceUpdateView(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    """Редактирование услуги."""

    model = Service
    form_class = ServiceForm
    template_name = "services/service_form.html"
    success_url = reverse_lazy("services:list")


class ServiceDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    """Удаление услуги."""

    model = Service
    template_name = "services/service_confirm_delete.html"
    success_url = reverse_lazy("services:list")
