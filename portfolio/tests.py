import json

from django.test import TestCase

from .models import ContactMessage, Project


class PortfolioTests(TestCase):
    def test_home_shows_projects_from_database(self):
        Project.objects.create(title="Demo Project", description="Desc", tech_stack="Python, Django")
        Project.objects.create(title="Hidden Project", description="x", tech_stack="x", is_visible=False)
        response = self.client.get("/")
        self.assertContains(response, "Demo Project")
        self.assertContains(response, "Django")
        self.assertNotContains(response, "Hidden Project")

    def test_contact_saves_message(self):
        payload = {"name": "Ravi", "email": "ravi@example.com", "message": "Hello"}
        response = self.client.post("/api/contact/", json.dumps(payload), content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_rejects_bad_email(self):
        payload = {"name": "Ravi", "email": "not-an-email", "message": "Hello"}
        response = self.client.post("/api/contact/", json.dumps(payload), content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_rejects_get(self):
        self.assertEqual(self.client.get("/api/contact/").status_code, 405)
