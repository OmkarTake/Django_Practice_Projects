from django.contrib import admin
from .models import InventoryOrder

@admin.register(InventoryOrder)
class InventoryOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "total_amount", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title",)
