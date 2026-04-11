from rest_framework.generics import ListAPIView, RetrieveAPIView
from apps.services.models import Service
from apps.services.serializers import ServiceSerializer


class ServiceListAPI(ListAPIView):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer


class ServiceDetailAPI(RetrieveAPIView):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    