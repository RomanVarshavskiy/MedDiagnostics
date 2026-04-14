from django.urls import path

from . import views

app_name = "about"

urlpatterns = [
    path("history/", views.history, name="history"),
    path("mission/", views.mission, name="mission"),
    path("team/", views.team, name="team"),
]
