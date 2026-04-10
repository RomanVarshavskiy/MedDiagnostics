from django.contrib import messages
from django.views.generic import TemplateView
from apps.services.models import Service
from apps.core.models import Feedback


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
        return self.render_to_response(context)

    def post(self, request, *args, **kwargs):
        # обработка формы обратной связи
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        if name and email and message:
            Feedback.objects.create(
                name=name,
                email=email,
                message=message
            )
            messages.success(request, "Сообщение успешно отправлено!")

        return self.get(request, *args, **kwargs)
