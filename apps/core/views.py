import logging

from django.contrib import messages
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from apps.core.forms import FeedbackForm
from apps.core.models import Feedback
from apps.services.models import Service

logger = logging.getLogger(__name__)


class HomePageView(TemplateView):
    """Главная страница сайта."""

    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        """Формирование контекста главной страницы."""

        context = super().get_context_data(**kwargs)

        query = self.request.GET.get("q")

        services = Service.objects.filter(is_active=True)

        if query:
            services = services.filter(name__icontains=query)
            logger.info(f"Поиск услуг выполнен: запрос='{query}'")

        context["services"] = services[:6]
        context["query"] = query
        context["feedback_form"] = FeedbackForm()

        logger.info("Открыта главная страница сайта")

        return context


class FeedbackCreateView(CreateView):
    """Отдельная view для обработки формы обратной связи"""

    model = Feedback
    form_class = FeedbackForm
    template_name = "core/contacts.html"
    success_url = reverse_lazy("core:home")

    def form_valid(self, form):
        """Успешная отправка формы."""

        feedback = form.save()

        logger.info(f"Новое сообщение обратной связи от {feedback.email} (ID={feedback.id})")

        messages.success(self.request, "Сообщение успешно отправлено!")
        return super().form_valid(form)

    def form_invalid(self, form):
        """Обработка ошибки отправки формы."""

        logger.warning(f"Ошибка отправки формы обратной связи: {form.errors}")

        messages.error(self.request, "Ошибка при отправке сообщения")
        return super().form_invalid(form)


def contacts(request):
    """Страница контактов с формой обратной связи."""

    form = FeedbackForm()

    return render(request, "core/contacts.html", {"feedback_form": form})
