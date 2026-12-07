from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="employee_salary_app_home"),
    path("history/", views.history, name="employee_salary_app_history"),
]
