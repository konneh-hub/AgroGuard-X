from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class AuthEndpointTests(APITestCase):
    def test_register_and_login(self):
        register_url = reverse('auth-register')
        data = {
            'email': 'user1@example.com',
            'full_name': 'User One',
            'password': 'Password123!'
        }
        r = self.client.post(register_url, data)
        self.assertEqual(r.status_code, 201)
        self.assertIn('email', r.json())

        login_url = reverse('token_obtain_pair')
        r2 = self.client.post(login_url, {'email': 'user1@example.com', 'password': 'Password123!'})
        self.assertEqual(r2.status_code, 200)
        self.assertIn('access', r2.json())
        self.assertIn('refresh', r2.json())

    def test_profile_requires_auth(self):
        profile_url = reverse('auth-profile')
        r = self.client.get(profile_url)
        self.assertEqual(r.status_code, 401)

    def test_forgot_password_flow(self):
        user = User.objects.create_user(email='forgot@example.com', password='Pass123!', full_name='Forgot User')
        forgot_url = reverse('auth-forgot-password')
        r = self.client.post(forgot_url, {'email': 'forgot@example.com'})
        self.assertEqual(r.status_code, 200)