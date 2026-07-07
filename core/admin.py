from django.contrib import admin
from .models import Doctor, Appointment
from .models import DoctorAvailability



@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = [
        'name',
        'specialization',
        'experience'
    ]


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'patient',
        'doctor',
        'appointment_date',
        'appointment_time',
        'status'
    ]

    list_filter = [
        'status',
        'appointment_date'
    ]

@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):

    list_display = [
        'doctor',
        'date',
        'time_slot',
        'is_available'
    ]

    list_filter = [
        'doctor',
        'date'
    ]

