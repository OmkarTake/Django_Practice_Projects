from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="cabapp_home"),
    path("history/", views.history, name="cabapp_history"),
]
