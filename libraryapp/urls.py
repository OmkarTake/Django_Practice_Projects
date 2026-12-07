from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="libraryapp_home"),
    path("history/", views.history, name="libraryapp_history"),
]
