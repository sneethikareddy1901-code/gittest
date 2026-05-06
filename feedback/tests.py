from django.contrib.admin.sites import AdminSite
from django.test import TestCase
from django.urls import reverse

from .admin import FeedbackAdmin
from .models import Feedback


class FeedbackViewTests(TestCase):
    def test_feedback_form_submits_successfully(self):
        response = self.client.post(
            reverse("submit_feedback"),
            {
                "name": "Jane Doe",
                "email": "jane@example.com",
                "message": "Great website experience.",
                "rating": "5",
            },
        )

        self.assertRedirects(response, reverse("thank_you"))
        feedback = Feedback.objects.get()
        self.assertEqual(feedback.name, "Jane Doe")
        self.assertEqual(feedback.email, "jane@example.com")
        self.assertEqual(feedback.message, "Great website experience.")
        self.assertEqual(feedback.rating, 5)

    def test_feedback_form_rejects_invalid_rating(self):
        response = self.client.post(
            reverse("submit_feedback"),
            {
                "name": "Jane Doe",
                "email": "jane@example.com",
                "message": "Great website experience.",
                "rating": "6",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Select a valid choice")
        self.assertEqual(Feedback.objects.count(), 0)


class FeedbackAdminTests(TestCase):
    def test_admin_lists_feedback_fields(self):
        admin = FeedbackAdmin(Feedback, AdminSite())

        self.assertEqual(
            admin.list_display,
            ("name", "email", "message", "rating", "created_at"),
        )
