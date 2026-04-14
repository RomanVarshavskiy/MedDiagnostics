from rest_framework.routers import DefaultRouter

from .api_views import AppointmentViewSet

app_name = "api-appointments"

router = DefaultRouter()
router.register(r"appointments", AppointmentViewSet, basename="appointments")

urlpatterns = router.urls
