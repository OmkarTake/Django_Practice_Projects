from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="railwayapp_home"),
    path("history/", views.history, name="railwayapp_history"),
]
