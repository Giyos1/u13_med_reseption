from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from reception.filters import (
    AppointmentFilter,
    DepartmentFilter,
    DoctorFilter,
    MedicalRecordFilter,
    PatientFilter,
)
from reception.models import Appointment, Department, Doctor, MedicalRecord, Patient
from reception.serializers import (
    AppointmentSerializer,
    DepartmentSerializer,
    DoctorSerializer,
    MedicalRecordSerializer,
    PatientSerializer,
)


class BaseReadWriteViewSet(viewsets.ModelViewSet):
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]


class DepartmentViewSet(BaseReadWriteViewSet):
    queryset = Department.objects.all().order_by("id")
    serializer_class = DepartmentSerializer
    filterset_class = DepartmentFilter
    search_fields = ["name"]
    ordering_fields = ["id", "name"]


class DoctorViewSet(BaseReadWriteViewSet):
    queryset = Doctor.objects.select_related("department").all().order_by("id")
    serializer_class = DoctorSerializer
    filterset_class = DoctorFilter
    search_fields = ["first_name", "last_name", "experience", "department__name"]
    ordering_fields = ["id", "first_name", "last_name", "experience"]


class PatientViewSet(BaseReadWriteViewSet):
    queryset = Patient.objects.all().order_by("id")
    serializer_class = PatientSerializer
    filterset_class = PatientFilter
    search_fields = ["first_name", "last_name", "gender", "adress", "phone_number"]
    ordering_fields = ["id", "first_name", "last_name", "gender"]


class AppointmentViewSet(BaseReadWriteViewSet):
    queryset = Appointment.objects.select_related("patient", "doctor", "doctor__department").all().order_by("id")
    serializer_class = AppointmentSerializer
    filterset_class = AppointmentFilter
    search_fields = ["reason", "status", "patient__first_name", "patient__last_name", "doctor__first_name", "doctor__last_name"]
    ordering_fields = ["id", "appointment_date", "appointment_time", "status"]


class MedicalRecordViewSet(BaseReadWriteViewSet):
    queryset = MedicalRecord.objects.select_related("patient", "doctor", "appointment").all().order_by("id")
    serializer_class = MedicalRecordSerializer
    filterset_class = MedicalRecordFilter
    search_fields = ["diagnosis", "patient__first_name", "patient__last_name", "doctor__first_name", "doctor__last_name"]
    ordering_fields = ["id", "created_at"]
