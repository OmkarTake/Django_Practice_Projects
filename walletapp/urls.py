from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="walletapp_home"),
    path("history/", views.history, name="walletapp_history"),
]
