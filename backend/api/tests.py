from django.core.cache import cache
from django.core.management import call_command
from django.test import TestCase

from .models import ContactMessage, Project


class ApiTests(TestCase):
    good = {"firstname": "Sam", "email": "sam@example.com", "message": "Hello"}

    def setUp(self):
        cache.clear()

    def send(self, data):
        return self.client.post("/api/contact/", data, content_type="application/json")

    def test_message_is_saved(self):
        self.assertEqual(self.send(self.good).status_code, 201)
        self.assertEqual(ContactMessage.objects.get().name, "Sam")

    def test_bad_input_is_rejected(self):
        self.assertEqual(self.send({**self.good, "email": "nope"}).status_code, 400)
        self.assertEqual(self.send("not json").status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_rate_limit(self):
        codes = [self.send(self.good).status_code for _ in range(6)]
        self.assertEqual(codes[-1], 429)

    def test_seed_and_list(self):
        call_command("loaddata", "projects", verbosity=0)
        rows = self.client.get("/api/projects/").json()
        self.assertTrue(rows)
        self.assertEqual(Project.objects.count(), sum(("title" in r) + ("title2" in r) for r in rows))
