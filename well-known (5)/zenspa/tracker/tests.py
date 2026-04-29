from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Cycle

class TrackerViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')

    def test_resources_view(self):
        response = self.client.get(reverse('tracker:resources'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'resources.html')
        self.assertContains(response, "Zimbabwe")

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('tracker:dashboard'))
        self.assertEqual(response.status_code, 302) # Redirect to login

    def test_dashboard_with_login(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('tracker:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tracker/dashboard.html')