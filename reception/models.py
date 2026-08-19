from django.db import models
from django.db.models.deletion import SET_NULL

#departament klinika bolimlari(kardealogiya stamatologiya ...)
class Department(models.Model):
    name = models.CharField(max_length=100)
    class Meta:
        db_table = 'department'
    def __str__(self):
        return self.name

class Doctor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    department=models.ForeignKey(Department, SET_NULL, blank=True, null=True)
    class Meta:
        db_table = 'doctor'

#patient bemor
class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    adress = models.CharField(max_length=100)
    phone_number=models.IntegerField()
    def __str__(self):
        return self.first_name + " " + self.last_name
    class Meta:
        db_table = 'patient'

#qabul holatini belgilaydi
class Status(models.TextChoices):
    PENDING = 'pending', 'Pending'
    CONFIRMED = 'confirmed', 'Confirmed'
    COMPLETED = 'completed', 'Completed'
    CANCELED = 'canceled', 'Canceled'

#qabul jarayoni qabulni belgilaydi
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, SET_NULL, blank=True, null=True)
    doctor = models.ForeignKey(Doctor, SET_NULL, blank=True, null=True)
    status = models.CharField(choices=Status.choices, default=Status.PENDING, max_length=100)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    reason = models.TextField()
    class Meta:
        db_table = 'appointment'

#tashxis
class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, SET_NULL, blank=True, null=True)
    doctor = models.ForeignKey(Doctor, SET_NULL, blank=True, null=True)
    appointment= models.OneToOneField(Appointment, SET_NULL, blank=True, null=True)
    diagnosis = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = 'medical_record'







