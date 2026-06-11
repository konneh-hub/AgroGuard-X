from django.test import TestCase
from django.contrib.auth import get_user_model


User = get_user_model()


class UserModelTests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            email='farmer@example.com',
            password='Password123!',
            full_name='Test Farmer',
        )
        self.assertEqual(user.email, 'farmer@example.com')
        self.assertTrue(user.check_password('Password123!'))
        self.assertEqual(user.role, 'farmer')
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_superuser(self):
        admin_user = User.objects.create_superuser(
            email='admin@example.com',
            password='AdminPass123!',
            full_name='Admin User',
        )
        self.assertTrue(admin_user.is_staff)
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_verified)
