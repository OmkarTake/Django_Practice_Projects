from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="supermarketapp_home"),
    path("history/", views.history, name="supermarketapp_history"),
]
