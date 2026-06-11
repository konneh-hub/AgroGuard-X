from django.contrib import admin
from .models import WeatherRecord


@admin.register(WeatherRecord)
class WeatherRecordAdmin(admin.ModelAdmin):
    """Admin interface for WeatherRecord model."""
    
    list_display = (
        'id',
        'farm',
        'forecast_date',
        'temperature',
        'humidity',
        'rainfall',
        'wind_speed',
        'weather_condition',
        'created_at',
    )
    
    list_filter = (
        'weather_condition',
        'forecast_date',
        'created_at',
        'farm',
    )
    
    search_fields = (
        'farm__farm_name',
        'weather_condition',
    )
    
    readonly_fields = (
        'created_at',
        'updated_at',
        'id',
    )
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'farm', 'forecast_date')
        }),
        ('Weather Conditions', {
            'fields': ('temperature', 'humidity', 'rainfall', 'wind_speed', 'weather_condition'),
            'description': 'Current or forecasted weather conditions'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
            'description': 'Record creation and modification times'
        }),
    )
    
    ordering = ('-forecast_date', '-created_at')
    
    def get_readonly_fields(self, request, obj=None):
        """Make farm and forecast_date read-only after creation."""
        if obj:  # Editing an existing record
            return self.readonly_fields + ('farm', 'forecast_date')
        return self.readonly_fields
