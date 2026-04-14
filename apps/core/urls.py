from django.urls import path

from apps.core import views
from apps.core.views import FeedbackCreateView, HomePageView

app_name = "core"

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("feedback/", FeedbackCreateView.as_view(), name="feedback"),
    path("contacts/", views.contacts, name="contacts"),
]
