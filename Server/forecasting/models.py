from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

from farms.models import Farm


class YieldForecast(models.Model):
    id = models.BigAutoField(primary_key=True)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='yield_forecasts')
    predicted_yield = models.FloatField(help_text='Predicted yield in tonnes')
    confidence_score = models.FloatField(
        help_text='Forecast confidence score between 0 and 1',
        validators=[MinValueValidator(0.0), MaxValueValidator(1.0)],
    )
    model_used = models.CharField(max_length=128, default='baseline_yield_forecaster_v1')
    forecast_date = models.DateField(help_text='Date the forecast was generated for')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-forecast_date', '-created_at']
        indexes = [
            models.Index(fields=['farm', 'forecast_date']),
            models.Index(fields=['forecast_date']),
            models.Index(fields=['created_at']),
        ]
        verbose_name = 'Yield Forecast'
        verbose_name_plural = 'Yield Forecasts'

    def __str__(self):
        return f'Forecast for {self.farm.farm_name} on {self.forecast_date}'
