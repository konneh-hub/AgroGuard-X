from datetime import timedelta
from django.utils import timezone
from django.db.models import Count, Q

from farms.models import Farm
from diagnosis.models import Diagnosis
from weather_data.models import WeatherRecord
from .models import FinancialScore


class FinancialService:
    @staticmethod
    def get_user_financial_scores(user):
        return FinancialScore.objects.filter(farm__owner=user).select_related('farm')

    @staticmethod
    def generate_financial_score(farm: Farm):
        today = timezone.now().date()

        score = 70.0
        crop_risk = {
            'maize': 1.0,
            'rice': 1.0,
            'cassava': 0.9,
            'soybean': 0.95,
            'tomato': 1.1,
            'potato': 1.0,
            'groundnut': 1.05,
        }
        status_factor = 1.0 if farm.status == Farm.ACTIVE else 0.85
        score *= status_factor

        score *= crop_risk.get(farm.crop_type.lower(), 1.0)

        age_days = (today - farm.planting_date).days
        if age_days < 0:
            age_days = 0
        if age_days < 30:
            score -= 8
        elif age_days <= 90:
            score += 4
        elif age_days <= 180:
            score += 2

        recent_diagnoses = Diagnosis.objects.filter(
            farm=farm,
            created_at__gte=timezone.now() - timedelta(days=60)
        )
        severity_weights = {'low': 1, 'medium': 3, 'high': 5, 'critical': 8}
        diagnosis_penalty = sum(severity_weights.get(d.severity, 2) for d in recent_diagnoses)
        score -= min(diagnosis_penalty, 25)

        extreme_weather_count = WeatherRecord.objects.filter(
            farm=farm,
            forecast_date__gte=today - timedelta(days=30),
        ).filter(
            Q(temperature__gt=35) | Q(temperature__lt=5) | Q(wind_speed__gt=40) | Q(rainfall__gt=50) | Q(humidity__gt=90)
        ).count()
        score -= min(extreme_weather_count * 2.5, 15)

        score = max(min(score, 100), 0)
        eligibility = score >= 60 and farm.status == Farm.ACTIVE

        return FinancialScore.objects.create(
            farm=farm,
            score=round(score, 2),
            eligibility=eligibility,
        )
