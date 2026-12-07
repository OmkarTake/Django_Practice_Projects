from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="parkingapp_home"),
    path("history/", views.history, name="parkingapp_history"),
]
