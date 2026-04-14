from django.urls import path

from apps.services.views import (
    ServiceCreateView,
    ServiceDeleteView,
    ServiceDetailView,
    ServiceListView,
    ServiceUpdateView,
)

app_name = "services"

urlpatterns = [
    path("", ServiceListView.as_view(), name="list"),
    path("<int:pk>/", ServiceDetailView.as_view(), name="detail"),
    path("create/", ServiceCreateView.as_view(), name="create"),
    path("<int:pk>/update/", ServiceUpdateView.as_view(), name="update"),
    path("<int:pk>/delete/", ServiceDeleteView.as_view(), name="delete"),
]
