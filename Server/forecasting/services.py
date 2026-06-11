from datetime import date
from django.utils import timezone

from farms.models import Farm
from .models import YieldForecast


class ForecastingService:
    @staticmethod
    def get_user_forecasts(user):
        return YieldForecast.objects.filter(farm__owner=user).select_related('farm').order_by('-forecast_date', '-created_at')

    @staticmethod
    def get_forecast_by_id(forecast_id):
        return YieldForecast.objects.select_related('farm').get(id=forecast_id)

    @staticmethod
    def generate_yield_forecast(farm: Farm, forecast_date: date | None = None):
        if forecast_date is None:
            forecast_date = timezone.now().date()

        predicted_yield = ForecastingService._calculate_predicted_yield(farm, forecast_date)
        confidence_score = ForecastingService._calculate_confidence_score(farm, forecast_date)

        return YieldForecast.objects.create(
            farm=farm,
            predicted_yield=round(predicted_yield, 2),
            confidence_score=round(confidence_score, 2),
            model_used='baseline_yield_forecaster_v1',
            forecast_date=forecast_date,
        )

    @staticmethod
    def _calculate_predicted_yield(farm: Farm, forecast_date: date):
        base_yield_per_hectare = 2.2
        crop_factors = {
            'maize': 1.2,
            'rice': 1.1,
            'cassava': 0.9,
            'soybean': 1.0,
            'tomato': 1.3,
            'potato': 1.1,
        }
        crop_type = (farm.crop_type or '').strip().lower()
        crop_factor = crop_factors.get(crop_type, 1.0)

        age_days = (forecast_date - farm.planting_date).days
        if age_days < 0:
            age_factor = 0.8
        elif age_days < 30:
            age_factor = 0.85
        elif age_days < 90:
            age_factor = 1.0
        elif age_days < 150:
            age_factor = 1.05
        else:
            age_factor = 0.95

        predicted = farm.farm_size * base_yield_per_hectare * crop_factor * age_factor
        return max(predicted, 0.1)

    @staticmethod
    def _calculate_confidence_score(farm: Farm, forecast_date: date):
        age_days = abs((forecast_date - farm.planting_date).days)
        confidence = 0.75

        if age_days < 30:
            confidence -= 0.15
        elif age_days <= 120:
            confidence += 0.1
        elif age_days <= 240:
            confidence += 0.05
        else:
            confidence -= 0.05

        confidence = min(max(confidence, 0.5), 0.98)
        return confidence
