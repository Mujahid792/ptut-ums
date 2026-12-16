from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from .models import Complaint, ComplaintCategory, ComplaintFeedback
from .forms import ComplaintForm
from .utils import generate_complaint_id
from locations.models import Department, Floor, Room


class ComplaintUtilsTest(TestCase):
    def test_generate_complaint_id_format(self):
        cid = generate_complaint_id()
        self.assertTrue(cid.startswith("PTUT-"))
        self.assertGreater(len(cid), 10)


class ComplaintModelTest(TestCase):
    """Covers __str__ methods and model logic"""

    def setUp(self):
        self.cat = ComplaintCategory.objects.create(name="Electrical", code="ELECTRICAL")
        self.dept = Department.objects.create(name="Software Engineering")
        self.floor = Floor.objects.create(department=self.dept, number="1st")
        self.room = Room.objects.create(
            floor=self.floor, name="Room 101", department=self.dept
        )
        self.student = User.objects.create_user(
            username="s1", email="s1@test.com", password="pass12345", role="STUDENT"
        )

    def test_category_str(self):
        self.assertEqual(str(self.cat), "Electrical")

    def test_department_str(self):
        self.assertEqual(str(self.dept), "Software Engineering")

    def test_complaint_str(self):
        c = Complaint.objects.create(
            complaint_id="PTUT-20261234",
            student=self.student,
            category=self.cat,
            location=self.room,
            description="Light not working",
        )
        self.assertIn("PTUT-20261234", str(c))


class ComplaintFormTest(TestCase):
    """Covers ComplaintForm validation"""

    def setUp(self):
        self.cat = ComplaintCategory.objects.create(name="Plumbing", code="PLUMBING")

    def test_form_valid(self):
        form = ComplaintForm(
            data={
                "category": self.cat.id,
                "description": "Leaking tap in hostel block",
                "priority": "HIGH",
                "location": "",
            }
        )
        self.assertTrue(form.is_valid())

    def test_form_invalid_no_description(self):
        form = ComplaintForm(data={"category": self.cat.id, "priority": "LOW"})
        self.assertFalse(form.is_valid())
        self.assertIn("description", form.errors)


class ComplaintFlowTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.student = User.objects.create_user(
            username="teststudent",
            email="test@student.com",
            password="testpass123",
            role="STUDENT",
        )
        self.admin = User.objects.create_user(
            username="testadmin",
            email="admin@test.com",
            password="adminpass123",
            role="AUTHORITY",
            is_superuser=True,
        )
        self.category = ComplaintCategory.objects.create(
            name="Electrical", code="ELECTRICAL"
        )
        self.dept = Department.objects.create(name="Software Engineering")
        self.floor = Floor.objects.create(department=self.dept, number="1st")
        self.room = Room.objects.create(
            floor=self.floor, name="Room 101", department=self.dept
        )
        self.complaint = Complaint.objects.create(
            complaint_id="PTUT-20269999",
            student=self.student,
            category=self.category,
            location=self.room,
            description="Fan not working",
            status="RESOLVED",
        )

    def test_login_redirects_to_dashboard(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "teststudent", "password": "testpass123"},
        )
        self.assertEqual(response.status_code, 302)

    def test_complaint_list_requires_login(self):
        response = self.client.get(reverse("complaints:list"))
        self.assertEqual(response.status_code, 302)

    def test_student_can_view_complaints(self):
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.get(reverse("complaints:list"))
        self.assertEqual(response.status_code, 200)

    def test_role_required_blocks_student_from_admin(self):
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.get(reverse("management:dashboard"))
        self.assertEqual(response.status_code, 403)

    def test_submit_complaint_get(self):
        """Covers the GET branch of submit_complaint view"""
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.get(reverse("complaints:submit"))
        self.assertEqual(response.status_code, 200)

    def test_complaint_detail_view(self):
        """Covers complaint_detail view"""
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.get(
            reverse("complaints:detail", args=[self.complaint.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "PTUT-20269999")

    def test_track_complaint_found(self):
        """Covers track_complaint when found"""
        response = self.client.get(
            reverse("complaints:track"), {"complaint_id": "PTUT-20269999"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "PTUT-20269999")

    def test_track_complaint_not_found(self):
        """Covers track_complaint when not found"""
        response = self.client.get(
            reverse("complaints:track"), {"complaint_id": "PTUT-00000000"}
        )
        self.assertEqual(response.status_code, 200)

    def test_give_feedback_view(self):
        """Covers feedback flow"""
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.get(
            reverse("complaints:feedback", args=[self.complaint.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_post_feedback_saves(self):
        """Covers POST branch of feedback"""
        self.client.login(username="teststudent", password="testpass123")
        response = self.client.post(
            reverse("complaints:feedback", args=[self.complaint.pk]),
            {"rating": 5, "comment": "Fixed fast"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            ComplaintFeedback.objects.filter(complaint=self.complaint).exists()
        )