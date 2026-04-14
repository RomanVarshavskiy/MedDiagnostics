from django.urls import path

from apps.appointments.views import AppointmentCreateView, AppointmentListView

from .views import DiagnosticResultCreateView, DiagnosticResultListView

app_name = "appointments"

urlpatterns = [
    path("create/", AppointmentCreateView.as_view(), name="create"),
    path("", AppointmentListView.as_view(), name="list"),
    path("results/", DiagnosticResultListView.as_view(), name="results"),
    path("results/upload/", DiagnosticResultCreateView.as_view(), name="results_create")
]
