from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="courierapp_home"),
    path("history/", views.history, name="courierapp_history"),
]
