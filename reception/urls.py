from django.urls import include, path
from rest_framework.routers import DefaultRouter

from reception.api_views import (
    AppointmentViewSet,
    DepartmentViewSet,
    DoctorViewSet,
    MedicalRecordViewSet,
    PatientViewSet,
)

router = DefaultRouter()
router.register(r"departments", DepartmentViewSet, basename="department")
router.register(r"doctors", DoctorViewSet, basename="doctor")
router.register(r"patients", PatientViewSet, basename="patient")
router.register(r"appointments", AppointmentViewSet, basename="appointment")
router.register(r"medical-records", MedicalRecordViewSet, basename="medicalrecord")

urlpatterns = [
    path("", include(router.urls)),
]
