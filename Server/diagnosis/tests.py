from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.utils import timezone
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from farms.models import Farm
from .models import Diagnosis
from .services import DiagnosisService

User = get_user_model()


class DiagnosisModelTests(TestCase):
    """
    Test cases for Diagnosis model creation and field validation.
    """

    def setUp(self):
        """Create test user and farm for diagnosis tests."""
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='testpass123',
            full_name='Test Farmer',
            role='farmer'
        )
        
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Test Farm',
            crop_type='Potatoes',
            farm_size=10.5,
            district='Western',
            chiefdom='Moyamba',
            latitude=8.465,
            longitude=-12.050,
            planting_date=timezone.now().date(),
            status='active'
        )

    def test_create_diagnosis(self):
        """Test creating a diagnosis record."""
        image = SimpleUploadedFile(
            "test_image.jpg",
            b"fake_image_content",
            content_type="image/jpeg"
        )
        
        diagnosis = Diagnosis.objects.create(
            farm=self.farm,
            image=image,
            disease_name='Early Blight',
            confidence_score=0.92,
            severity='high',
            recommendation='Apply fungicide immediately',
            ai_model_used='ResNet50'
        )
        
        self.assertEqual(diagnosis.disease_name, 'Early Blight')
        self.assertEqual(diagnosis.severity, 'high')
        self.assertEqual(diagnosis.confidence_score, 0.92)
        self.assertEqual(diagnosis.farm, self.farm)


class DiagnosisAPITests(APITestCase):
    """
    Test cases for Diagnosis API endpoints.
    Covers CRUD operations, filtering, searching, and permission checks.
    """

    def setUp(self):
        """Set up test users, farms, and authentication tokens."""
        self.client = APIClient()
        
        # Create test users
        self.farmer = User.objects.create_user(
            email='farmer1@test.com',
            password='testpass123',
            full_name='Farmer One',
            role='farmer'
        )
        
        self.other_farmer = User.objects.create_user(
            email='farmer2@test.com',
            password='testpass123',
            full_name='Farmer Two',
            role='farmer'
        )
        
        # Create farms for each farmer
        self.farm1 = Farm.objects.create(
            owner=self.farmer,
            farm_name='Farm One',
            crop_type='Potatoes',
            farm_size=10.5,
            district='Western',
            chiefdom='Moyamba',
            latitude=8.465,
            longitude=-12.050,
            planting_date=timezone.now().date(),
            status='active'
        )
        
        self.farm2 = Farm.objects.create(
            owner=self.other_farmer,
            farm_name='Farm Two',
            crop_type='Rice',
            farm_size=15.0,
            district='Eastern',
            chiefdom='Kailahun',
            latitude=7.950,
            longitude=-10.620,
            planting_date=timezone.now().date(),
            status='active'
        )
        
        # Create diagnoses
        image = SimpleUploadedFile(
            "test_image.jpg",
            b"fake_image_content",
            content_type="image/jpeg"
        )
        
        self.diagnosis1 = Diagnosis.objects.create(
            farm=self.farm1,
            image=image,
            disease_name='Early Blight',
            confidence_score=0.92,
            severity='high',
            recommendation='Apply fungicide immediately',
            ai_model_used='ResNet50'
        )
        
        image2 = SimpleUploadedFile(
            "test_image2.jpg",
            b"fake_image_content2",
            content_type="image/jpeg"
        )
        
        self.diagnosis2 = Diagnosis.objects.create(
            farm=self.farm1,
            image=image2,
            disease_name='Late Blight',
            confidence_score=0.88,
            severity='critical',
            recommendation='Quarantine farm',
            ai_model_used='ResNet50'
        )
        
        image3 = SimpleUploadedFile(
            "test_image3.jpg",
            b"fake_image_content3",
            content_type="image/jpeg"
        )
        
        self.diagnosis3 = Diagnosis.objects.create(
            farm=self.farm2,
            image=image3,
            disease_name='Powdery Mildew',
            confidence_score=0.75,
            severity='medium',
            recommendation='Improve air circulation',
            ai_model_used='ResNet50'
        )

        # Get JWT tokens
        refresh = RefreshToken.for_user(self.farmer)
        self.farmer_token = str(refresh.access_token)
        
        refresh = RefreshToken.for_user(self.other_farmer)
        self.other_farmer_token = str(refresh.access_token)

    def test_list_diagnoses(self):
        """Test listing diagnoses - user should only see their own farm's diagnoses."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        response = self.client.get('/api/diagnosis/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # List endpoint returns paginated response with results key
        self.assertEqual(len(response.data['results']), 2)  # Only farmer's diagnoses

    def test_create_diagnosis(self):
        """Test creating a diagnosis for a user's own farm."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        # Create a simple image for testing
        from io import BytesIO
        from PIL import Image
        
        # Generate a simple test image
        img = Image.new('RGB', (100, 100), color='red')
        img_io = BytesIO()
        img.save(img_io, format='JPEG')
        img_io.seek(0)
        
        image = SimpleUploadedFile(
            "test_diagnosis.jpg",
            img_io.getvalue(),
            content_type="image/jpeg"
        )
        
        data = {
            'farm': self.farm1.id,
            'image': image,
            'disease_name': 'Rust',
            'confidence_score': 0.85,
            'severity': 'medium',
            'recommendation': 'Apply copper fungicide',
            'ai_model_used': 'ResNet50'
        }
        
        response = self.client.post('/api/diagnosis/', data, format='multipart')
        
        if response.status_code != status.HTTP_201_CREATED:
            print(f"Error response: {response.data}")
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['disease_name'], 'Rust')

    def test_retrieve_diagnosis(self):
        """Test retrieving a specific diagnosis."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/diagnosis/{self.diagnosis1.id}/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['disease_name'], 'Early Blight')

    def test_update_diagnosis(self):
        """Test updating a diagnosis record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        data = {'recommendation': 'Updated recommendation'}
        response = self.client.patch(
            f'/api/diagnosis/{self.diagnosis1.id}/',
            data
        )
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['recommendation'], 'Updated recommendation')

    def test_delete_diagnosis(self):
        """Test deleting a diagnosis record."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.delete(f'/api/diagnosis/{self.diagnosis1.id}/')
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Diagnosis.objects.filter(id=self.diagnosis1.id).exists())

    def test_filter_by_severity(self):
        """Test filtering diagnoses by severity level."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get('/api/diagnosis/?severity=high')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['severity'], 'high')

    def test_filter_by_farm(self):
        """Test filtering diagnoses by specific farm."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/diagnosis/?farm={self.farm1.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_search_diagnoses(self):
        """Test searching diagnoses by disease name."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get('/api/diagnosis/search/?q=Blight')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Custom action endpoint returns paginated response
        self.assertEqual(len(response.data['results']), 2)  # Early Blight and Late Blight

    def test_critical_only_endpoint(self):
        """Test retrieving only critical severity diagnoses."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get('/api/diagnosis/critical_only/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Custom action endpoint returns paginated response
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['severity'], 'critical')

    def test_my_farm_diagnoses_endpoint(self):
        """Test retrieving diagnoses for specific farm."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        response = self.client.get(f'/api/diagnosis/my_farm_diagnoses/?farm_id={self.farm1.id}')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Custom action endpoint returns paginated response
        self.assertEqual(len(response.data['results']), 2)

    def test_user_cannot_edit_other_user_diagnosis(self):
        """Test that users cannot edit diagnoses from other user's farms."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.other_farmer_token}')
        
        data = {'recommendation': 'Hacked recommendation'}
        response = self.client.patch(
            f'/api/diagnosis/{self.diagnosis1.id}/',
            data
        )
        
        # Should return 404 since diagnosis is filtered from other_farmer's queryset
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_unauthenticated_access_denied(self):
        """Test that unauthenticated users cannot access diagnoses."""
        response = self.client.get('/api/diagnosis/')
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_diagnosis_for_other_farm_denied(self):
        """Test that users cannot create diagnoses for other user's farms."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.farmer_token}')
        
        from io import BytesIO
        from PIL import Image
        
        img = Image.new('RGB', (100, 100), color='red')
        img_io = BytesIO()
        img.save(img_io, format='JPEG')
        img_io.seek(0)
        
        image = SimpleUploadedFile(
            "unauthorized.jpg",
            img_io.getvalue(),
            content_type="image/jpeg"
        )
        
        data = {
            'farm': self.farm2.id,  # Other farmer's farm
            'image': image,
            'disease_name': 'Rust',
            'confidence_score': 0.85,
            'severity': 'medium',
            'recommendation': 'Apply fungicide',
            'ai_model_used': 'ResNet50'
        }
        
        response = self.client.post('/api/diagnosis/', data, format='multipart')
        
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class DiagnosisServiceTests(TestCase):
    """
    Test cases for DiagnosisService business logic methods.
    """

    def setUp(self):
        """Create test data for service tests."""
        self.user = User.objects.create_user(
            email='farmer@test.com',
            password='testpass123',
            full_name='Test Farmer',
            role='farmer'
        )
        
        self.farm = Farm.objects.create(
            owner=self.user,
            farm_name='Test Farm',
            crop_type='Potatoes',
            farm_size=10.5,
            district='Western',
            chiefdom='Moyamba',
            latitude=8.465,
            longitude=-12.050,
            planting_date=timezone.now().date(),
            status='active'
        )
        
        image = SimpleUploadedFile(
            "test.jpg",
            b"content",
            content_type="image/jpeg"
        )
        
        self.diagnosis = Diagnosis.objects.create(
            farm=self.farm,
            image=image,
            disease_name='Early Blight',
            confidence_score=0.92,
            severity='critical',  # Set to critical for testing
            ai_model_used='ResNet50'
        )

    def test_get_user_diagnoses(self):
        """Test retrieving all diagnoses for a user."""
        diagnoses = DiagnosisService.get_user_diagnoses(self.user)
        
        self.assertEqual(diagnoses.count(), 1)
        self.assertEqual(diagnoses.first().disease_name, 'Early Blight')

    def test_get_farm_diagnoses(self):
        """Test retrieving diagnoses for specific farm."""
        diagnoses = DiagnosisService.get_farm_diagnoses(self.farm)
        
        self.assertEqual(diagnoses.count(), 1)

    def test_get_critical_diagnoses(self):
        """Test retrieving only critical severity diagnoses."""
        critical = DiagnosisService.get_critical_diagnoses(self.user)
        
        self.assertEqual(critical.count(), 1)
        self.assertEqual(critical.first().severity, 'critical')

    def test_search_diagnoses(self):
        """Test searching diagnoses."""
        results = DiagnosisService.search_diagnoses(self.user, 'Blight')
        
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().disease_name, 'Early Blight')

    def test_create_diagnosis(self):
        """Test creating diagnosis via service."""
        image = SimpleUploadedFile(
            "new.jpg",
            b"content",
            content_type="image/jpeg"
        )
        
        diagnosis = DiagnosisService.create_diagnosis(
            farm=self.farm,
            image=image,
            disease_name='Rust',
            confidence_score=0.80,
            severity='medium',
            ai_model_used='ResNet50'
        )
        
        self.assertEqual(diagnosis.disease_name, 'Rust')
        self.assertTrue(Diagnosis.objects.filter(id=diagnosis.id).exists())
