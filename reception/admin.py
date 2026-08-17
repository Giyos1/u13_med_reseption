from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment, MedicalRecord

# 1. Admin panel sarlavhalarini sozlash
admin.site.site_header = "Med Reception Boshqaruv Paneli"
admin.site.site_title = "Med Reception Admin"
admin.site.index_title = "Klinika Qabul Bo'limi Boshqaruvi"


# 2. Inlines (Bog'langan ma'lumotlarni asosiy model ichida ko'rsatish)
class AppointmentInline(admin.TabularInline):
    model = Appointment
    extra = 0
    fields = ('doctor', 'appointment_date', 'appointment_time', 'status')


class MedicalRecordInline(admin.StackedInline):
    model = MedicalRecord
    extra = 0
    readonly_fields = ('created_at',)


# 3. ModelAdmin registratsiyalari
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'department', 'experience')
    list_display_links = ('id', 'first_name', 'last_name')
    list_filter = ('department',)
    search_fields = ('first_name', 'last_name', 'experience')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'phone_number', 'gender', 'adress')
    list_display_links = ('id', 'first_name', 'last_name')
    list_filter = ('gender',)
    search_fields = ('first_name', 'last_name', 'phone_number', 'adress')
    inlines = [AppointmentInline]


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'appointment_date', 'appointment_time', 'status')
    list_display_links = ('id', 'patient')
    list_filter = ('status', 'appointment_date', 'doctor', 'patient__gender')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__first_name', 'doctor__last_name', 'reason')
    date_hierarchy = 'appointment_date'
    inlines = [MedicalRecordInline]


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'appointment', 'created_at')
    list_filter = ('created_at', 'doctor')
    search_fields = ('patient__first_name', 'patient__last_name', 'doctor__first_name', 'doctor__last_name', 'diagnosis')
    readonly_fields = ('created_at',)