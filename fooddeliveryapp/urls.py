from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="fooddeliveryapp_home"),
    path("history/", views.history, name="fooddeliveryapp_history"),
]
