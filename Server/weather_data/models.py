from django.db import models
from farms.models import Farm


class WeatherRecord(models.Model):
    """Model for storing weather data records for farms."""
    
    WEATHER_CONDITION_CHOICES = [
        ('sunny', 'Sunny'),
        ('cloudy', 'Cloudy'),
        ('rainy', 'Rainy'),
        ('stormy', 'Stormy'),
        ('foggy', 'Foggy'),
        ('snowy', 'Snowy'),
        ('partly_cloudy', 'Partly Cloudy'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='weather_records')
    temperature = models.FloatField(help_text='Temperature in Celsius')
    humidity = models.FloatField(help_text='Humidity percentage (0-100)')
    rainfall = models.FloatField(help_text='Rainfall in mm', default=0)
    wind_speed = models.FloatField(help_text='Wind speed in km/h', default=0)
    weather_condition = models.CharField(max_length=20, choices=WEATHER_CONDITION_CHOICES, default='sunny')
    forecast_date = models.DateField()
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'weather_data_weatherrecord'
        ordering = ['-forecast_date']
        indexes = [
            models.Index(fields=['farm', 'forecast_date']),
            models.Index(fields=['forecast_date']),
            models.Index(fields=['created_at']),
        ]
        unique_together = [['farm', 'forecast_date']]
        verbose_name = 'Weather Record'
        verbose_name_plural = 'Weather Records'
    
    def __str__(self):
        return f"Weather for {self.farm.farm_name} on {self.forecast_date}"
    
    def is_extreme_weather(self):
        """Check if weather conditions are extreme."""
        return (
            self.temperature > 35 or 
            self.temperature < 5 or 
            self.wind_speed > 40 or 
            self.rainfall > 50 or
            self.humidity > 90
        )
    
    def get_weather_impact(self):
        """Get impact level based on weather conditions."""
        impact_score = 0
        
        if self.temperature > 32:
            impact_score += 3
        elif self.temperature < 10:
            impact_score += 2
        
        if self.humidity > 80:
            impact_score += 2
        
        if self.rainfall > 30:
            impact_score += 2
        elif self.rainfall > 10:
            impact_score += 1
        
        if self.wind_speed > 30:
            impact_score += 2
        
        if impact_score >= 5:
            return 'high'
        elif impact_score >= 3:
            return 'medium'
        else:
            return 'low'
