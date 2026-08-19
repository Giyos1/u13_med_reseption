import django_filters

from reception.models import Appointment, Department, Doctor, MedicalRecord, Patient


class DepartmentFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name="name", lookup_expr="icontains")

    class Meta:
        model = Department
        fields = ["name"]


class DoctorFilter(django_filters.FilterSet):
    first_name = django_filters.CharFilter(field_name="first_name", lookup_expr="icontains")
    last_name = django_filters.CharFilter(field_name="last_name", lookup_expr="icontains")
    department = django_filters.NumberFilter(field_name="department_id")

    class Meta:
        model = Doctor
        fields = ["first_name", "last_name", "department"]


class PatientFilter(django_filters.FilterSet):
    first_name = django_filters.CharFilter(field_name="first_name", lookup_expr="icontains")
    last_name = django_filters.CharFilter(field_name="last_name", lookup_expr="icontains")
    gender = django_filters.CharFilter(field_name="gender", lookup_expr="iexact")

    class Meta:
        model = Patient
        fields = ["first_name", "last_name", "gender"]


class AppointmentFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(field_name="status", lookup_expr="iexact")
    appointment_date = django_filters.DateFilter(field_name="appointment_date")
    patient = django_filters.NumberFilter(field_name="patient_id")
    doctor = django_filters.NumberFilter(field_name="doctor_id")

    class Meta:
        model = Appointment
        fields = ["status", "appointment_date", "patient", "doctor"]


class MedicalRecordFilter(django_filters.FilterSet):
    patient = django_filters.NumberFilter(field_name="patient_id")
    doctor = django_filters.NumberFilter(field_name="doctor_id")
    created_at = django_filters.DateFromToRangeFilter()

    class Meta:
        model = MedicalRecord
        fields = ["patient", "doctor", "created_at"]
