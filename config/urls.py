from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request): return render(request, "home.html")

urlpatterns = [path("admin/", admin.site.urls), path("", home, name="home"), path("", include("billapp.urls")), path("", include("hospitalapp.urls"))]
urlpatterns += [path("railway/", include("railwayapp.urls"))]
urlpatterns += [path("supermarket/", include("supermarketapp.urls"))]
urlpatterns += [path("employee-salary/", include("employee_salary_app.urls"))]
urlpatterns += [path("food-delivery/", include("fooddeliveryapp.urls"))]
urlpatterns += [path("recharge/", include("rechargeapp.urls"))]
urlpatterns += [path("library/", include("libraryapp.urls"))]
urlpatterns += [path("movie-booking/", include("moviebookingapp.urls"))]
urlpatterns += [path("exam/", include("examapp.urls"))]
urlpatterns += [path("atm/", include("atmapp.urls"))]
urlpatterns += [path("inventory/", include("inventoryapp.urls"))]
urlpatterns += [path("parking/", include("parkingapp.urls"))]
urlpatterns += [path("bank-analysis/", include("bankanalysisapp.urls"))]
urlpatterns += [path("cab/", include("cabapp.urls"))]
urlpatterns += [path("hotel/", include("hotelapp.urls"))]
urlpatterns += [path("loyalty/", include("loyaltyapp.urls"))]
urlpatterns += [path("courier/", include("courierapp.urls"))]
urlpatterns += [path("performance/", include("performanceapp.urls"))]
urlpatterns += [path("wallet/", include("walletapp.urls"))]
