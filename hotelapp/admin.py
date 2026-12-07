from django.contrib import admin
from .models import HotelReservation

@admin.register(HotelReservation)
class HotelReservationAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "total_amount", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title",)
