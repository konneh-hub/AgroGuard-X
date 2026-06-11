from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status

from accounts.models import User
from farms.models import Farm
from .models import WeatherRecord
from .services import WeatherService


class WeatherRecordModelTests(TestCase):
    """Tests for WeatherRecord model."""
    
    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='testpass123'
        )
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Test Farm',
            crop_type='Maize',
            farm_size=10.5,
            district='Test District',
            chiefdom='Test Chiefdom',
            latitude=0.123,
            longitude=32.456,
            planting_date=timezone.now().date()
        )
    
    def test_create_weather_record(self):
        """Test creating a weather record."""
        record = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=25.5,
            humidity=65.0,
            rainfall=10.0,
            wind_speed=5.0,
            weather_condition='sunny',
            forecast_date=timezone.now().date()
        )
        
        self.assertEqual(record.farm.id, self.farm.id)
        self.assertEqual(record.temperature, 25.5)
        self.assertEqual(record.humidity, 65.0)
        self.assertTrue(hasattr(record, 'created_at'))
        self.assertTrue(hasattr(record, 'updated_at'))
    
    def test_is_extreme_weather(self):
        """Test extreme weather detection."""
        extreme_record = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=40.0,
            humidity=95.0,
            rainfall=60.0,
            wind_speed=50.0,
            weather_condition='stormy',
            forecast_date=(timezone.now() - timezone.timedelta(days=2)).date()
        )
        
        normal_record = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=25.0,
            humidity=60.0,
            rainfall=5.0,
            wind_speed=10.0,
            weather_condition='sunny',
            forecast_date=timezone.now().date()
        )
        
        self.assertTrue(extreme_record.is_extreme_weather())
        self.assertFalse(normal_record.is_extreme_weather())
    
    def test_get_weather_impact(self):
        """Test weather impact calculation."""
        high_impact = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=35.0,
            humidity=85.0,
            rainfall=40.0,
            wind_speed=20.0,
            weather_condition='rainy',
            forecast_date=(timezone.now() - timezone.timedelta(days=1)).date()
        )
        
        low_impact = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=22.0,
            humidity=60.0,
            rainfall=2.0,
            wind_speed=5.0,
            weather_condition='sunny',
            forecast_date=timezone.now().date()
        )
        
        self.assertEqual(high_impact.get_weather_impact(), 'high')
        self.assertEqual(low_impact.get_weather_impact(), 'low')


class WeatherRecordAPITests(APITestCase):
    """Tests for WeatherRecord API endpoints."""
    
    def setUp(self):
        """Set up test data."""
        self.farmer = User.objects.create_user(
            email='farmer@test.com',
            password='testpass123'
        )
        self.farmer_token = str(RefreshToken.for_user(self.farmer).access_token)
        
        self.other_farmer = User.objects.create_user(
            email='other@test.com',
            password='testpass123'
        )
        self.other_token = str(RefreshToken.for_user(self.other_farmer).access_token)
        
        self.farm1 = Farm.objects.create(
            owner=self.farmer,
            farm_name='Farm One',
            crop_type='Maize',
            farm_size=10.0,
            district='Location One',
            chiefdom='Chiefdom One',
            latitude=0.123,
            longitude=32.456,
            planting_date=timezone.now().date()
        )
        
        self.farm2 = Farm.objects.create(
            owner=self.other_farmer,
            farm_name='Farm Two',
            crop_type='Rice',
            farm_size=20.0,
            district='Location Two',
            chiefdom='Chiefdom Two',
            latitude=0.234,
            longitude=33.567,
            planting_date=timezone.now().date()
        )
        
        # Create weather records
        self.weather1 = WeatherRecord.objects.create(
            farm=self.farm1,
            temperature=25.0,
            humidity=65.0,
            rainfall=10.0,
            wind_speed=5.0,
            weather_condition='sunny',
            forecast_date=(timezone.now() - timezone.timedelta(days=1)).date()
        )
        
        self.weather2 = WeatherRecord.objects.create(
            farm=self.farm1,
            temperature=28.0,
            humidity=70.0,
            rainfall=0.0,
            wind_speed=3.0,
            weather_condition='cloudy',
            forecast_date=(timezone.now() - timezone.timedelta(days=2)).date()
        )
        
        self.weather3 = WeatherRecord.objects.create(
            farm=self.farm2,
            temperature=20.0,
            humidity=55.0,
            rainfall=15.0,
            wind_speed=8.0,
            weather_condition='rainy',
            forecast_date=(timezone.now() - timezone.timedelta(days=1)).date()
        )
    
    def test_list_weather_records(self):
        """Test listing weather records - user sees only own farm records."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get('/api/weather_data/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)  # Paginated response
    
    def test_create_weather_record(self):
        """Test creating a weather record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        data = {
            'farm': self.farm1.id,
            'temperature': 30.0,
            'humidity': 75.0,
            'rainfall': 5.0,
            'wind_speed': 10.0,
            'weather_condition': 'partly_cloudy',
            'forecast_date': (timezone.now() + timezone.timedelta(days=1)).date().isoformat(),
        }
        
        response = self.client.post('/api/weather_data/', data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['temperature'], 30.0)
    
    def test_create_weather_for_other_farm_denied(self):
        """Test that users cannot create weather records for other farms."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        data = {
            'farm': self.farm2.id,
            'temperature': 25.0,
            'humidity': 65.0,
            'rainfall': 10.0,
            'wind_speed': 5.0,
            'weather_condition': 'sunny',
            'forecast_date': (timezone.now() + timezone.timedelta(days=1)).date().isoformat(),
        }
        
        response = self.client.post('/api/weather_data/', data)
        
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_retrieve_weather_record(self):
        """Test retrieving a specific weather record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/{self.weather1.id}/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['temperature'], 25.0)
    
    def test_update_weather_record(self):
        """Test updating a weather record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        data = {
            'farm': self.farm1.id,
            'temperature': 26.0,
            'humidity': 68.0,
            'rainfall': 12.0,
            'wind_speed': 6.0,
            'weather_condition': 'cloudy',
            'forecast_date': self.weather1.forecast_date.isoformat(),
        }
        
        response = self.client.put(f'/api/weather_data/{self.weather1.id}/', data)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['temperature'], 26.0)
    
    def test_delete_weather_record(self):
        """Test deleting a weather record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.delete(f'/api/weather_data/{self.weather1.id}/')
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(WeatherRecord.objects.filter(id=self.weather1.id).exists())
    
    def test_filter_by_weather_condition(self):
        """Test filtering weather records by condition."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get('/api/weather_data/?weather_condition=sunny')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_unauthenticated_access_denied(self):
        """Test that unauthenticated users cannot access weather records."""
        response = self.client.get('/api/weather_data/')
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_current_weather_endpoint(self):
        """Test fetching current weather."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/current/?farm_id={self.farm1.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['weather_condition'], 'sunny')
    
    def test_forecast_endpoint(self):
        """Test fetching weather forecast."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/forecast/?farm_id={self.farm1.id}&days=7')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Should return list
        self.assertIsInstance(response.data, list)
    
    def test_history_endpoint(self):
        """Test fetching weather history."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/history/?farm_id={self.farm1.id}&days=30')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
    
    def test_recommendations_endpoint(self):
        """Test getting weather-based recommendations."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/recommendations/?farm_id={self.farm1.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('recommendations', response.data)
        self.assertIsInstance(response.data['recommendations'], list)
    
    def test_alerts_endpoint(self):
        """Test getting weather alerts."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/weather_data/alerts/?farm_id={self.farm1.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('alerts', response.data)
        self.assertIsInstance(response.data['alerts'], list)


class WeatherRecordServiceTests(TestCase):
    """Tests for WeatherRecord service layer."""
    
    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='testpass123'
        )
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Test Farm',
            crop_type='Maize',
            farm_size=10.0,
            district='Test District',
            chiefdom='Test Chiefdom',
            latitude=0.123,
            longitude=32.456,
            planting_date=timezone.now().date()
        )
        
        self.weather1 = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=25.0,
            humidity=65.0,
            rainfall=10.0,
            wind_speed=5.0,
            weather_condition='sunny',
            forecast_date=timezone.now().date()
        )
        
        self.weather2 = WeatherRecord.objects.create(
            farm=self.farm,
            temperature=35.0,
            humidity=80.0,
            rainfall=0.0,
            wind_speed=15.0,
            weather_condition='cloudy',
            forecast_date=(timezone.now() - timezone.timedelta(days=1)).date()
        )
    
    def test_get_user_weather_records(self):
        """Test retrieving weather records for a user."""
        records = WeatherService.get_user_weather_records(self.user)
        
        self.assertEqual(records.count(), 2)
    
    def test_get_farm_weather_records(self):
        """Test retrieving weather records for a farm."""
        records = WeatherService.get_farm_weather_records(self.farm)
        
        self.assertEqual(records.count(), 2)
    
    def test_get_current_weather(self):
        """Test retrieving current weather."""
        current = WeatherService.get_current_weather(self.farm)
        
        self.assertEqual(current.id, self.weather1.id)
        self.assertEqual(current.temperature, 25.0)
    
    def test_create_weather_record(self):
        """Test creating weather record via service."""
        record = WeatherService.create_weather_record(
            farm=self.farm,
            temperature=22.0,
            humidity=60.0,
            rainfall=5.0,
            wind_speed=3.0,
            weather_condition='sunny',
            forecast_date=(timezone.now() + timezone.timedelta(days=1)).date()
        )
        
        self.assertTrue(WeatherRecord.objects.filter(id=record.id).exists())
        self.assertEqual(record.temperature, 22.0)
    
    def test_generate_weather_recommendation(self):
        """Test generating weather recommendations."""
        recommendations = WeatherService.generate_weather_recommendation(self.weather1)
        
        self.assertIsInstance(recommendations, list)
        self.assertTrue(len(recommendations) > 0)
    
    def test_search_weather(self):
        """Test searching weather records."""
        results = WeatherService.search_weather(self.user, 'sunny')
        
        self.assertEqual(results.count(), 1)
