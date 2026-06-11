from django.contrib import admin

from .models import YieldForecast


@admin.register(YieldForecast)
class YieldForecastAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'farm',
        'farm_name',
        'predicted_yield',
        'confidence_score',
        'model_used',
        'forecast_date',
        'created_at',
    )
    list_filter = ('model_used', 'forecast_date')
    search_fields = ('farm__farm_name', 'farm__owner__email', 'model_used')
    readonly_fields = ('created_at', 'updated_at')

    def farm_name(self, obj):
        return obj.farm.farm_name
    farm_name.short_description = 'Farm Name'
