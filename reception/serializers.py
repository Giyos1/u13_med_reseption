from rest_framework import serializers

from reception.models import Appointment, Department, Doctor, MedicalRecord, Patient


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name"]


class DoctorSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = Doctor
        fields = ["id", "first_name", "last_name", "experience", "department", "department_name"]


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ["id", "first_name", "last_name", "gender", "adress", "phone_number"]


class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    doctor_name = serializers.SerializerMethodField()
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient",
            "patient_name",
            "doctor",
            "doctor_name",
            "status",
            "status_display",
            "appointment_date",
            "appointment_time",
            "reason",
        ]

    def get_doctor_name(self, obj):
        if obj.doctor is None:
            return None
        return f"{obj.doctor.first_name} {obj.doctor.last_name}"

    def get_patient_name(self, obj):
        if obj.patient is None:
            return None
        return str(obj.patient)


class MedicalRecordSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    doctor_name = serializers.SerializerMethodField()

    class Meta:
        model = MedicalRecord
        fields = [
            "id",
            "patient",
            "patient_name",
            "doctor",
            "doctor_name",
            "appointment",
            "diagnosis",
            "created_at",
        ]

    def get_doctor_name(self, obj):
        if obj.doctor is None:
            return None
        return f"{obj.doctor.first_name} {obj.doctor.last_name}"

    def get_patient_name(self, obj):
        if obj.patient is None:
            return None
        return str(obj.patient)
