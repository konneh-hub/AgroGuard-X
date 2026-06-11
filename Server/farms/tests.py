from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from datetime import date

from .models import Farm

User = get_user_model()


class FarmModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='farmer@example.com',
            password='Pass123!',
            full_name='Test Farmer'
        )

    def test_create_farm(self):
        farm = Farm.objects.create(
            owner=self.user,
            farm_name='My Farm',
            crop_type='Rice',
            farm_size=2.5,
            district='Kailahun',
            latitude=8.123,
            longitude=-10.456,
            planting_date=date(2026, 6, 1),
            status=Farm.ACTIVE
        )
        self.assertEqual(farm.farm_name, 'My Farm')
        self.assertEqual(farm.owner, self.user)
        self.assertEqual(farm.status, Farm.ACTIVE)


class FarmAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='farmer@example.com',
            password='Pass123!',
            full_name='Test Farmer'
        )
        self.other_user = User.objects.create_user(
            email='other@example.com',
            password='Pass123!',
            full_name='Other Farmer'
        )
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='My Farm',
            crop_type='Rice',
            farm_size=2.5,
            district='Kailahun',
            latitude=8.123,
            longitude=-10.456,
            planting_date=date(2026, 6, 1),
            status=Farm.ACTIVE
        )
        self.client.force_authenticate(user=self.user)

    def test_create_farm(self):
        url = reverse('farm-list')
        data = {
            'farm_name': 'New Farm',
            'crop_type': 'Cassava',
            'farm_size': 3.0,
            'district': 'Kenema',
            'latitude': 7.654,
            'longitude': -10.987,
            'planting_date': '2026-06-15',
            'status': Farm.ACTIVE
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['farm_name'], 'New Farm')

    def test_list_farms(self):
        url = reverse('farm-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Response is paginated, so access 'results'
        data = response.data['results'] if isinstance(response.data, dict) else response.data
        self.assertEqual(len(data), 1)

    def test_retrieve_farm(self):
        url = reverse('farm-detail', kwargs={'pk': self.farm.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['farm_name'], 'My Farm')

    def test_update_farm(self):
        url = reverse('farm-detail', kwargs={'pk': self.farm.id})
        data = {'farm_name': 'Updated Farm'}
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['farm_name'], 'Updated Farm')

    def test_delete_farm(self):
        url = reverse('farm-detail', kwargs={'pk': self.farm.id})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Farm.objects.filter(id=self.farm.id).exists())

    def test_my_farms_endpoint(self):
        url = reverse('farm-my-farms')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_search_farms(self):
        url = reverse('farm-search')
        response = self.client.get(url, {'q': 'My Farm'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_filter_by_status(self):
        url = reverse('farm-list')
        response = self.client.get(url, {'status': Farm.ACTIVE})
        self.assertEqual(response.status_code, 200)
        # Response is paginated, so access 'results'
        data = response.data['results'] if isinstance(response.data, dict) else response.data
        self.assertEqual(len(data), 1)

    def test_user_cannot_edit_other_user_farm(self):
        self.client.force_authenticate(user=self.other_user)
        url = reverse('farm-detail', kwargs={'pk': self.farm.id})
        data = {'farm_name': 'Hacked Farm'}
        response = self.client.patch(url, data)
        # Should return 404 since the farm is filtered out of the queryset for other_user
        self.assertEqual(response.status_code, 404)
