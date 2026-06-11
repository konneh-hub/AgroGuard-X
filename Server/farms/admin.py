from django.contrib import admin

from .models import Farm


@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ('farm_name', 'owner', 'crop_type', 'status', 'created_at')
    search_fields = ('farm_name', 'owner__email', 'district', 'crop_type')
    list_filter = ('status', 'district', 'crop_type')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Owner & Name', {'fields': ('owner', 'farm_name')}),
        ('Farm Details', {'fields': ('crop_type', 'farm_size', 'planting_date', 'status')}),
        ('Location', {'fields': ('district', 'chiefdom', 'latitude', 'longitude')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
