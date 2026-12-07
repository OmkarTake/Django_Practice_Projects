from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="atmapp_home"),
    path("history/", views.history, name="atmapp_history"),
]
