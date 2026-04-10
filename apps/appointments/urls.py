from django.urls import path
from . import views

app_name = "appointments"

urlpatterns = [
    path("create/", AppointmentCreateView.as_view(), name="create"),
]