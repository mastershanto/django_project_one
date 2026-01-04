from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .models import Item


class ItemAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_and_list_item(self):
        url = reverse("item-list")
        data = {"name": "Test Item", "description": "A test description"}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Item.objects.count(), 1)

