from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="hotelapp_home"),
    path("history/", views.history, name="hotelapp_history"),
]
