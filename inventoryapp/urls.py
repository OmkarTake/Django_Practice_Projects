from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="inventoryapp_home"),
    path("history/", views.history, name="inventoryapp_history"),
]
