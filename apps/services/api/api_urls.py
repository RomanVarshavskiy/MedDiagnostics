from django.urls import path

from .api_views import ServiceDetailAPI, ServiceListAPI

app_name = "services-api"

urlpatterns = [
    path("", ServiceListAPI.as_view(), name="list"),
    path("<int:pk>/", ServiceDetailAPI.as_view(), name="detail"),
]
