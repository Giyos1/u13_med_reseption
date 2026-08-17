from os import name

from rest_framework import serializers

from reception.models import Department, Doctor, Patient, Appointment, MedicalRecord


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name']
        extra_kwargs = {'id' : {'read_only':True}}

    def validate(self, data):
        name = data['name']
        if len(name) >= 3:
            raise serializers.ValidationError("Department name must be less than 3 characters")
        return data

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'first_name', 'last_name', 'experience', 'department']
        extra_kwargs = {'id': {'read_only':True}}

    def validate(self, data):
        first_name = data['first_name']
        last_name = data['last_name']

        if first_name == last_name:
            raise serializers.ValidationError("First name and last name cannot be same")
        return data


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['id', 'first_name', 'last_name', 'gender', 'adress', 'phone_number']
        extra_kwargs = {'id': {'read_only':True}}

    def validate(self, data):
        first_name = data['first_name']
        last_name = data['last_name']

        if first_name == last_name:
            raise serializers.ValidationError("First name and last name cannot be same")
        return data


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'doctor', 'patient', 'status', 'appointment_date', 'appointment_date', 'appointment_time', 'reason']
        extra_kwargs = {'id': {'read_only':True}}

class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = ['patient', 'doctor', 'appointment', 'diagnosis', 'created_at']
        extra_kwargs = {'id': {'read_only':True}}
