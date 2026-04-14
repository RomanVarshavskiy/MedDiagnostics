from rest_framework.generics import ListAPIView, RetrieveAPIView

from apps.services.models import Service
from apps.services.serializers import ServiceSerializer


class ServiceListAPI(ListAPIView):
    """API список активных услуг."""

    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_active=True).order_by("id")


class ServiceDetailAPI(RetrieveAPIView):
    """API детальная информация об услуге."""

    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(is_active=True)