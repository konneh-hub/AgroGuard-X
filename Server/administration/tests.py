from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.utils import timezone
from datetime import timedelta

from accounts.models import User
from farms.models import Farm
from diagnosis.models import Diagnosis


class AdministrationApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # admin user
        self.admin = User.objects.create_user(
            email='admin@test.com',
            password='AdminPass123',
            full_name='Admin',
            role='admin',
            is_staff=True,
        )

        # normal user and farm/diagnosis
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='FarmerPass123',
            full_name='Farmer',
            role='farmer',
        )

        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Admin Farm',
            crop_type='maize',
            farm_size=3.0,
            district='Central',
            latitude=8.0,
            longitude=-11.0,
            planting_date=timezone.now().date() - timedelta(days=30),
        )

        Diagnosis.objects.create(
            farm=self.farm,
            image='diagnoses/test.jpg',
            disease_name='Blight',
            confidence_score=0.9,
            severity='high',
            recommendation='Treat',
            ai_model_used='ResNet50'
        )

    def test_admin_users_endpoint_requires_admin(self):
        # non-admin should be forbidden
        self.client.force_authenticate(user=self.user)
        resp = self.client.get('/api/admin/users/')
        self.assertIn(resp.status_code, (status.HTTP_403_FORBIDDEN, status.HTTP_401_UNAUTHORIZED))

        # admin can access
        self.client.force_authenticate(user=self.admin)
        resp = self.client.get('/api/admin/users/')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

    def test_admin_farms_and_diagnoses_endpoints(self):
        self.client.force_authenticate(user=self.admin)
        resp = self.client.get('/api/admin/farms/')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

        resp = self.client.get('/api/admin/diagnoses/')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

    def test_admin_analytics(self):
        self.client.force_authenticate(user=self.admin)
        resp = self.client.get('/api/admin/analytics/')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIn('users_count', resp.data)
