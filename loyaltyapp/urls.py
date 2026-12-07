from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="loyaltyapp_home"),
    path("history/", views.history, name="loyaltyapp_history"),
]
