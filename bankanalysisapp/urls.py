from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="bankanalysisapp_home"),
    path("history/", views.history, name="bankanalysisapp_history"),
]
