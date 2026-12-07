from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="performanceapp_home"),
    path("history/", views.history, name="performanceapp_history"),
]
