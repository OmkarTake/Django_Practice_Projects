from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="rechargeapp_home"),
    path("history/", views.history, name="rechargeapp_history"),
]
