from django.urls import path
from apps.core.views import HomePageView, FeedbackCreateView

app_name = "core"

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("feedback/", FeedbackCreateView.as_view(), name="feedback"),
]