from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # Сайт (HTML views)
    path("users/", include("apps.users.urls", namespace="users")),
    path("appointments/", include("apps.appointments.urls", namespace="appointments")),
    path("core/", include("apps.core.urls", namespace="core")),
    path("services/", include("apps.services.urls", namespace="services")),
    path("dashboard/", include("apps.dashboard.urls", namespace="dashboard")),
    path("about/", include("apps.about.urls", namespace="about")),

    # DRF API
    path('api/users/', include('apps.users.api.api_urls', namespace='api-users')),
    path('api/appointments/', include('apps.appointments.api.api_urls')),
    path("api/services/", include("apps.services.api.api_urls", namespace="api-services")),
    path("api/dashboard/", include("apps.dashboard.api.api_urls", namespace="api-dashboard")),

    # Документация API
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # JWT login
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
