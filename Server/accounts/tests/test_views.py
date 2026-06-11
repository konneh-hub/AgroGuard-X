from django.urls import reverse
from rest_framework.test import APITestCase


class AuthHealthCheckTests(APITestCase):
    def test_health_check_returns_ok(self):
        url = reverse('auth-health-check')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok', 'module': 'accounts'})
