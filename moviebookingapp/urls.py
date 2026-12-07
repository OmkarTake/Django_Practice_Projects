from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="moviebookingapp_home"),
    path("history/", views.history, name="moviebookingapp_history"),
]
