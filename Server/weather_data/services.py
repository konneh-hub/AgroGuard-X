from django.db.models import Q
from .models import WeatherRecord


class WeatherService:
    """Service layer for weather data operations."""
    
    @staticmethod
    def get_user_weather_records(user):
        """Get all weather records for farms owned by user."""
        return WeatherRecord.objects.filter(farm__owner=user).select_related('farm')
    
    @staticmethod
    def get_farm_weather_records(farm):
        """Get all weather records for a specific farm."""
        return WeatherRecord.objects.filter(farm=farm).select_related('farm')
    
    @staticmethod
    def get_current_weather(farm):
        """Get the most recent weather record for a farm."""
        return WeatherRecord.objects.filter(farm=farm).order_by('-forecast_date').first()
    
    @staticmethod
    def get_weather_forecast(farm, days=7):
        """Get weather forecast for next N days for a farm."""
        return WeatherRecord.objects.filter(
            farm=farm,
            forecast_date__gte=farm.planting_date
        ).order_by('forecast_date')[:days]
    
    @staticmethod
    def get_weather_history(farm, days=30):
        """Get weather history for last N days for a farm."""
        from datetime import timedelta
        from django.utils import timezone
        
        start_date = timezone.now().date() - timedelta(days=days)
        return WeatherRecord.objects.filter(
            farm=farm,
            forecast_date__gte=start_date
        ).order_by('-forecast_date')
    
    @staticmethod
    def get_extreme_weather_records(user):
        """Get all extreme weather records for user's farms."""
        return WeatherRecord.objects.filter(farm__owner=user).select_related('farm')
    
    @staticmethod
    def search_weather(user, query):
        """Search weather records by farm name or condition."""
        return WeatherRecord.objects.filter(
            Q(farm__owner=user) & (
                Q(farm__farm_name__icontains=query) | 
                Q(weather_condition__icontains=query)
            )
        ).select_related('farm')
    
    @staticmethod
    def create_weather_record(**data):
        """Create a new weather record."""
        return WeatherRecord.objects.create(**data)
    
    @staticmethod
    def update_weather_record(record, **data):
        """Update an existing weather record."""
        for field, value in data.items():
            setattr(record, field, value)
        record.save()
        return record
    
    @staticmethod
    def delete_weather_record(record):
        """Delete a weather record."""
        record.delete()
    
    @staticmethod
    def generate_weather_recommendation(weather_record):
        """Generate farming recommendations based on weather conditions."""
        impact = weather_record.get_weather_impact()
        condition = weather_record.weather_condition
        
        recommendations = []
        
        # Temperature recommendations
        if weather_record.temperature > 35:
            recommendations.append('⚠️ High Temperature: Increase irrigation frequency. Ensure crops have adequate water supply.')
        elif weather_record.temperature < 10:
            recommendations.append('❄️ Low Temperature: Reduce irrigation. Monitor for frost damage on sensitive crops.')
        
        # Humidity recommendations
        if weather_record.humidity > 80:
            recommendations.append('💧 High Humidity: Risk of fungal diseases. Ensure proper ventilation and spacing between plants.')
        elif weather_record.humidity < 30:
            recommendations.append('🌞 Low Humidity: Increase irrigation. Monitor for pest infestations.')
        
        # Rainfall recommendations
        if weather_record.rainfall > 50:
            recommendations.append('🌧️ Heavy Rainfall: Ensure proper drainage. Risk of waterlogging and root rot.')
        elif weather_record.rainfall > 10:
            recommendations.append('☔ Moderate Rainfall: Good for crops. Monitor soil moisture to avoid overwatering.')
        else:
            recommendations.append('☀️ Low Rainfall: Manual irrigation may be needed. Monitor soil moisture levels.')
        
        # Wind recommendations
        if weather_record.wind_speed > 30:
            recommendations.append('💨 Strong Wind: Risk of crop damage. Provide support to tall plants.')
        
        # Condition-specific recommendations
        if condition == 'stormy':
            recommendations.append('⛈️ Stormy Conditions: Protect delicate plants. Harvest mature produce if possible.')
        elif condition == 'foggy':
            recommendations.append('🌫️ Foggy Conditions: Increased humidity. Monitor for leaf diseases.')
        
        if impact == 'high':
            recommendations.append('🔴 High Impact Weather: Consider protective measures. Monitor crops closely.')
        elif impact == 'medium':
            recommendations.append('🟡 Moderate Impact Weather: Standard precautions recommended.')
        
        return recommendations if recommendations else ['✅ Favorable weather conditions. Standard farm management practices.']
    
    @staticmethod
    def get_weather_alerts(farm):
        """Get active weather alerts for a farm."""
        record = WeatherService.get_current_weather(farm)
        if not record:
            return []
        
        alerts = []
        
        if record.is_extreme_weather():
            alerts.append({
                'level': 'critical',
                'message': 'Extreme weather detected',
                'details': record.get_weather_impact()
            })
        
        if record.weather_condition in ['stormy', 'foggy']:
            alerts.append({
                'level': 'warning',
                'message': f'{record.weather_condition.title()} conditions',
                'details': f'Conditions may affect crops'
            })
        
        return alerts
