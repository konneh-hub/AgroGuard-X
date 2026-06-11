from datetime import timedelta
from django.utils import timezone
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status

from accounts.models import User
from farms.models import Farm
from .models import YieldForecast
from .services import ForecastingService


class ForecastingApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='TestPassword123',
            full_name='Test Farmer',
            role='farmer',
        )
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Test Farm',
            crop_type='maize',
            farm_size=5.0,
            district='Central',
            chiefdom='Alpha',
            latitude=10.0,
            longitude=20.0,
            planting_date=timezone.now().date() - timedelta(days=45),
        )
        self.client.force_authenticate(user=self.user)

    def test_generate_forecast(self):
        response = self.client.post('/api/forecasts/generate/', {'farm': self.farm.id})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('predicted_yield', response.data)
        self.assertIn('confidence_score', response.data)
        self.assertIn('model_used', response.data)
        self.assertEqual(response.data['farm'], self.farm.id)

        forecast = YieldForecast.objects.get(id=response.data['id'])
        self.assertEqual(forecast.farm, self.farm)

    def test_list_forecasts(self):
        ForecastingService.generate_yield_forecast(self.farm)
        response = self.client.get('/api/forecasts/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['farm'], self.farm.id)

    def test_get_forecast_detail(self):
        forecast = ForecastingService.generate_yield_forecast(self.farm)
        response = self.client.get(f'/api/forecasts/{forecast.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['id'], forecast.id)
        self.assertEqual(response.data['farm'], self.farm.id)
