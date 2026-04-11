from django.urls import path
from .api_views import ServiceListAPI, ServiceDetailAPI

app_name = "services_api"

urlpatterns = [
    path("", ServiceListAPI.as_view(), name="list"),
    path("<int:pk>/", ServiceDetailAPI.as_view(), name="detail"),
]
