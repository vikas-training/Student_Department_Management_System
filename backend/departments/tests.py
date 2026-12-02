from datetime import date, timedelta

from rest_framework.test import APITestCase
from rest_framework import status

from students.models import Student
from .models import Department


class DepartmentApiTests(APITestCase):
    def payload(self, **extra):
        data = {
            'department_name': 'Science',
            'department_code': 'sci',
            'hod_name': 'Dr Example',
            'email': 'science@example.com',
            'contact_number': '0123456789',
            'established_date': str(date.today() - timedelta(days=365)),
            'is_active': True,
        }
        data.update(extra)
        return data

    def test_create_and_search_department(self):
        response = self.client.post(
            '/api/departments/', self.payload(department_name=' Science '), format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['department_name'], 'Science')
        self.assertEqual(response.data['department_code'], 'SCI')
        self.assertEqual(
            self.client.get('/api/departments/?search=SCI').status_code,
            status.HTTP_200_OK,
        )

    def test_duplicate_code_rejected(self):
        Department.objects.create(
            **{
                key: value
                for key, value in self.payload().items()
                if key != 'department_code'
            },
            department_code='SCI',
        )
        response = self.client.post(
            '/api/departments/',
            self.payload(department_name='Arts', email='arts@example.com'),
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('department_code', response.data)

    def test_duplicate_department_name_rejected_after_trimming(self):
        Department.objects.create(
            department_name='Science',
            department_code='SCI',
            hod_name='Dr Example',
            email='science@example.com',
            contact_number='0123456789',
            established_date=date.today() - timedelta(days=365),
        )
        response = self.client.post(
            '/api/departments/',
            self.payload(
                department_name=' Science ',
                department_code='ART',
                email='arts@example.com',
            ),
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('department_name', response.data)

    def test_future_established_date_is_rejected(self):
        response = self.client.post(
            '/api/departments/',
            self.payload(established_date=str(date.today() + timedelta(days=1))),
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('established_date', response.data)

    def test_phone_number_must_use_ascii_digits(self):
        response = self.client.post(
            '/api/departments/', self.payload(contact_number='１２３４５６７８９０'), format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('contact_number', response.data)

    def test_active_filter_and_student_count(self):
        department = Department.objects.create(
            **{
                key: value
                for key, value in self.payload().items()
                if key not in ('department_code', 'department_name', 'email')
            },
            department_name='Science',
            department_code='SCI',
            email='science@example.com',
        )
        student = Student.objects.create(
            roll_number='R001',
            first_name='Asha',
            last_name='Patel',
            email='asha@example.com',
            phone_number='0123456789',
            date_of_birth=date(2000, 1, 1),
            gender=Student.Gender.FEMALE,
            address='Mumbai',
            admission_date=date.today() - timedelta(days=10),
            course_name='BSc',
            percentage='85.50',
            student_status=Student.Status.ACTIVE,
            department=department,
        )
        self.assertIsNotNone(student.pk)
        response = self.client.get('/api/departments/?is_active=true')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['results'][0]['student_count'], 1)

    def test_department_students_endpoint(self):
        department = Department.objects.create(
            department_name='Science',
            department_code='SCI',
            hod_name='Dr Example',
            email='science@example.com',
            contact_number='0123456789',
            established_date=date.today() - timedelta(days=365),
        )
        response = self.client.get(f'/api/departments/{department.pk}/students/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])

    def test_delete_is_rejected_when_students_are_linked(self):
        department = Department.objects.create(
            department_name='Science',
            department_code='SCI',
            hod_name='Dr Example',
            email='science@example.com',
            contact_number='0123456789',
            established_date=date.today() - timedelta(days=365),
        )
        Student.objects.create(
            roll_number='R001',
            first_name='Asha',
            last_name='Patel',
            email='asha@example.com',
            phone_number='0123456789',
            date_of_birth=date(2000, 1, 1),
            gender=Student.Gender.FEMALE,
            address='Mumbai',
            admission_date=date.today() - timedelta(days=10),
            course_name='BSc',
            percentage='85.50',
            student_status=Student.Status.ACTIVE,
            department=department,
        )
        response = self.client.delete(f'/api/departments/{department.pk}/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('cannot be deleted', response.data['detail'])
