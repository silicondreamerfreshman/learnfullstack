from django.test import TestCase
from django.contrib.auth.models import User
from core.models import Event, Registration
import datetime


class EventModelTest(TestCase):
    def test_str_returns_title(self):
        e = Event.objects.create(title="Tech Talk", description="d", location="A1",
                                 date=datetime.date(2026, 12, 12), seats=30)
        self.assertEqual(str(e), "Tech Talk")


class ApiTest(TestCase):
    def test_events_endpoint_returns_json(self):
        r = self.client.get("/api/events/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("events", r.json())


class RegistrationTest(TestCase):
    def test_registration_is_unique(self):
        u = User.objects.create_user("stu", "", "pw12345!")
        e = Event.objects.create(title="T", description="d", location="L",
                                 date=datetime.date(2026, 1, 1), seats=10)
        Registration.objects.create(event=e, user=u)
        _, created = Registration.objects.get_or_create(event=e, user=u)
        self.assertFalse(created)
