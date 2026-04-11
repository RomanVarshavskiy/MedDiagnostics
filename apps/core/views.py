import logging

from django.contrib import messages
from django.views.generic import TemplateView

from apps.core.forms import FeedbackForm
from apps.services.models import Service
from apps.core.models import Feedback

logger = logging.getLogger(__name__)

class HomePageView(TemplateView):
    template_name = "core/home.html"

    def get(self, request, *args, **kwargs):
        query = request.GET.get("q")

        services = Service.objects.filter(is_active=True)

        if query:
            services = services.filter(name__icontains=query)

        context = self.get_context_data()
        context["services"] = services[:6]
        context["query"] = query
        context["form"] = FeedbackForm()
        return self.render_to_response(context)

    def post(self, request, *args, **kwargs):
        form = FeedbackForm(request.POST)

        if form.is_valid():
            form.save()
            logger.info(f"Обратная связь отправлена | email={form.cleaned_data['email']}")
            messages.success(request, "Сообщение успешно отправлено!")
        else:
            logger.warning("Ошибка в форме обратной связи")

        return self.get(request, *args, **kwargs)