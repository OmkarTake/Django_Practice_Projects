from django.urls import path
from . views import electricity_bill
urlpatterns = [
    path('electricity/', electricity_bill, name="electricity_bill")
]
