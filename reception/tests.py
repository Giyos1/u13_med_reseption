from datetime import date, time

from django.urls import reverse
from rest_framework.test import APITestCase

from reception.models import Appointment, Department, Doctor, Patient


class ApiSmokeTests(APITestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Cardiology")
        self.doctor = Doctor.objects.create(
            first_name="Aibek",
            last_name="Sadykov",
            experience="10",
            department=self.department,
        )

    def test_department_crud_list(self):
        Department.objects.create(name="Neurology")
        response = self.client.get(reverse("department-list"))

        self.assertEqual(response.status_code, 200)
        self.assertIn("results", response.data)
        self.assertEqual(response.data["count"], 2)

    def test_doctor_search_and_filter(self):
        Doctor.objects.create(
            first_name="Alisher",
            last_name="Karimov",
            experience="4",
            department=self.department,
        )

        response = self.client.get(reverse("doctor-list"), {"search": "Alisher"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 1)

        response = self.client.get(reverse("doctor-list"), {"department": self.department.id})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 2)

    def test_patient_pagination(self):
        for index in range(11):
            Patient.objects.create(
                first_name=f"Patient{index}",
                last_name="Test",
                gender="male",
                adress="Tashkent",
                phone_number=1000 + index,
            )

        response = self.client.get(reverse("patient-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 11)
        self.assertEqual(len(response.data["results"]), 10)
        self.assertIsNotNone(response.data["next"])

    def test_appointment_create(self):
        patient = Patient.objects.create(
            first_name="Bekzod",
            last_name="Aliyev",
            gender="male",
            adress="Samarkand",
            phone_number=998901234567,
        )

        response = self.client.post(
            reverse("appointment-list"),
            {
                "patient": patient.id,
                "doctor": self.doctor.id,
                "status": "pending",
                "appointment_date": date(2026, 8, 20),
                "appointment_time": time(14, 30),
                "reason": "Routine check",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Appointment.objects.count(), 1)
