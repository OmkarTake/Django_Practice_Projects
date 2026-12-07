from django.contrib import admin
from .models import ParkingRecord

@admin.register(ParkingRecord)
class ParkingRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "total_amount", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title",)
