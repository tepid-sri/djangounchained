from django.test import TestCase

class HomeTests(TestCase):
    def test_home(self):
        response = self.client.get("/")
        self.assertContains(response, "My to-do app")