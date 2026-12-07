from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="examapp_home"),
    path("history/", views.history, name="examapp_history"),
]
