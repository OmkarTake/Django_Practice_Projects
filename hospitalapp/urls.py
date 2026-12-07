
from django.urls import path
from . import views

urlpatterns = [
    path('hospital/', views.hospital_home, name='hospital'),
    path('patients/', views.show_patients, name='show_patients'),
]
