from django.urls import path
from apps.core.views import HomePageView, FeedbackCreateView, BasePreviewView

app_name = "core"

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("feedback/", FeedbackCreateView.as_view(), name="feedback"),


    path("base/", BasePreviewView.as_view(), name="base_preview"),
]