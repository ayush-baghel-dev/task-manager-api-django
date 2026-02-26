from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Task


class TaskAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="test", password="1234")
        refresh = RefreshToken.for_user(self.user)
        self.token = str(refresh.access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')

    def test_create_task(self):
        data = {"title": "Test Task", "description": "Demo"}
        response = self.client.post("/api/tasks/", data)
        self.assertEqual(response.status_code, 201)

    def test_get_tasks(self):
        Task.objects.create(user=self.user, title="Task1")
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 200)