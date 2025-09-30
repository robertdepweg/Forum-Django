# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-26

from django.test import TestCase
from django.urls import reverse

from .models import Message

class MessageTestCase(TestCase):
    """"Message Model Tests"""

    @classmethod
    def setUpTestData(cls):
        """Set up any data we need for all classes
        This method will run once for all tests"""
        cls.message = Message.objects.create(
            text="This is a test!",
        )

    def test_model_content(self):
        """Test the model content"""
        self.assertEqual(self.message.text, "This is a test!")

    def test_url_exists_at_correct_location(self):
        """Test url exists at right location"""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_homepage(self):
        """Test the home page"""
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")
        self.assertContains(response, "This is a test!")