from datetime import date, timedelta

from rest_framework.test import APITestCase

from .models import Student
from departments.models import Department


class StudentApiTests(APITestCase):
    def setUp(self):
        self.department = Department.objects.create(
            department_name='Science',
            department_code='SCI',
            hod_name='Dr X',
            email='sci@example.com',
            contact_number='1234567890',
            established_date=date.today() - timedelta(days=100),
        )

    def payload(self, **extra):
        data = {
            'roll_number': 'R001',
            'first_name': 'Asha',
            'last_name': 'Patel',
            'email': 'asha@example.com',
            'phone_number': '9876543210',
            'date_of_birth': '2000-01-01',
            'gender': 'Female',
            'address': 'Mumbai',
            'admission_date': str(date.today() - timedelta(days=10)),
            'course_name': 'BSc',
            'percentage': '85.50',
            'student_status': 'Active',
            'department': self.department.id,
        }
        data.update(extra)
        return data

    def test_student_create_and_filter(self):
        response = self.client.post('/api/students/', self.payload(), format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            self.client.get('/api/students/?search=R001').status_code, 200
        )
        self.assertEqual(
            self.client.get('/api/students/?status=Active').status_code, 200
        )
        self.assertEqual(
            self.client.get('/api/students/?department=' + str(self.department.pk)).status_code,
            200,
        )

    def test_duplicate_student_email_is_rejected(self):
        self.client.post('/api/students/', self.payload(), format='json')
        response = self.client.post(
            '/api/students/',
            self.payload(roll_number='R002'),
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.data)

    def test_inactive_department_rejected(self):
        self.department.is_active = False
        self.department.save()
        response = self.client.post('/api/students/', self.payload(), format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('department', response.data)

    def test_percentage_rejected(self):
        response = self.client.post(
            '/api/students/', self.payload(percentage='101'), format='json'
        )
        self.assertEqual(response.status_code, 400)

    def test_age_under_16_and_future_admission_are_rejected(self):
        young_dob = date.today() - timedelta(days=15 * 365)
        response = self.client.post(
            '/api/students/',
            self.payload(date_of_birth=young_dob.isoformat()),
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('date_of_birth', response.data)

        response = self.client.post(
            '/api/students/',
            self.payload(
                roll_number='R002',
                email='other@example.com',
                admission_date=str(date.today() + timedelta(days=1)),
            ),
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('admission_date', response.data)

    def test_status_is_required(self):
        payload = self.payload()
        del payload['student_status']
        response = self.client.post('/api/students/', payload, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('student_status', response.data)

    def test_transfer_requires_an_active_department(self):
        response = self.client.post('/api/students/', self.payload(), format='json')
        student_id = response.data['id']
        inactive_department = Department.objects.create(
            department_name='Arts',
            department_code='ART',
            hod_name='Dr Y',
            email='arts@example.com',
            contact_number='0123456789',
            established_date=date.today() - timedelta(days=100),
            is_active=False,
        )
        response = self.client.patch(
            f'/api/students/{student_id}/',
            {'department': inactive_department.pk},
            format='json',
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('department', response.data)

    def test_dashboard_summary(self):
        response = self.client.get('/api/dashboard/summary/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['total_departments'], 1)
        self.assertEqual(response.data['total_students'], 0)
