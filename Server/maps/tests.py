from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.utils import timezone
from datetime import timedelta

from accounts.models import User
from farms.models import Farm
from diagnosis.models import Diagnosis


class MapsApiTests(TestCase):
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
            farm_name='Map Farm',
            crop_type='rice',
            farm_size=4.0,
            district='Kailahun',
            chiefdom='Delta',
            latitude=8.5,
            longitude=-10.0,
            planting_date=timezone.now().date() - timedelta(days=60),
        )
        Diagnosis.objects.create(
            farm=self.farm,
            image='diagnoses/test.jpg',
            disease_name='Blight',
            confidence_score=0.92,
            severity='high',
            recommendation='Apply fungicide',
            ai_model_used='ResNet50',
        )
        Diagnosis.objects.create(
            farm=self.farm,
            image='diagnoses/test2.jpg',
            disease_name='Rust',
            confidence_score=0.88,
            severity='medium',
            recommendation='Monitor moisture',
            ai_model_used='ResNet50',
        )
        self.client.force_authenticate(user=self.user)

    def test_disease_distribution(self):
        response = self.client.get('/api/maps/disease-distribution/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('distribution', response.data)
        self.assertGreaterEqual(len(response.data['distribution']), 1)

    def test_outbreaks(self):
        response = self.client.get('/api/maps/outbreaks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('outbreaks', response.data)
        self.assertGreaterEqual(len(response.data['outbreaks']), 1)
