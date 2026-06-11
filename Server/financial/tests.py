from datetime import timedelta
from django.utils import timezone
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status

from accounts.models import User
from farms.models import Farm
from .models import FinancialScore


class FinancialScoreApiTests(TestCase):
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
            farm_name='Risk Farm',
            crop_type='maize',
            farm_size=10.0,
            district='Western',
            chiefdom='Gamma',
            latitude=8.0,
            longitude=-11.0,
            planting_date=timezone.now().date() - timedelta(days=90),
        )
        self.client.force_authenticate(user=self.user)

    def test_generate_financial_score(self):
        response = self.client.post('/api/financial/score/', {'farm': self.farm.id})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('score', response.data)
        self.assertIn('eligibility', response.data)
        self.assertEqual(response.data['farm'], self.farm.id)
        self.assertTrue(FinancialScore.objects.filter(farm=self.farm).exists())

    def test_financial_history(self):
        self.client.post('/api/financial/score/', {'farm': self.farm.id})
        response = self.client.get('/api/financial/history/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['farm'], self.farm.id)
