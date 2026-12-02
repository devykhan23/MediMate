
from django.contrib import admin

from .models import (
    Profile,
    Appointment,
    QueueToken,
    MedicineReminder,
    MedicalReport,
    MedicalHistory
)


# =====================================
# PATIENT PROFILE MANAGEMENT
# =====================================

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'patient_id',
        'user',
        'phone_number',
        'blood_group',
        'gender'
    )

    search_fields = (
        'patient_id',
        'user__username',
        'user__first_name',
        'phone_number'
    )

    list_filter = (
        'blood_group',
        'gender'
    )


# =====================================
# APPOINTMENT MANAGEMENT
# =====================================

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'doctor_name',
        'user',
        'appointment_date',
        'appointment_time',
        'status'
    )

    search_fields = (
        'doctor_name',
        'user__username'
    )

    list_filter = (
        'status',
        'appointment_date'
    )


# =====================================
# SMART QUEUE MANAGEMENT
# =====================================


@admin.register(QueueToken)
class QueueTokenAdmin(admin.ModelAdmin):

    list_display = (
        'token_number',
        'user',
        'status',
        'people_ahead',
        'created_at'
    )

    search_fields = (
        'token_number',
        'user__username'
    )

    list_filter = (
        'status',
    )



# =====================================
# MEDICINE MANAGEMENT
# =====================================

@admin.register(MedicineReminder)
class MedicineReminderAdmin(admin.ModelAdmin):

    list_display = (
        'medicine_name',
        'user',
        'dosage',
        'reminder_time',
        'is_active'
    )

    search_fields = (
        'medicine_name',
        'user__username'
    )

    list_filter = (
        'is_active',
    )


# =====================================
# MEDICAL REPORT MANAGEMENT
# =====================================

@admin.register(MedicalReport)
class MedicalReportAdmin(admin.ModelAdmin):

    list_display = (
        'report_name',
        'user',
        'report_date'
    )

    search_fields = (
        'report_name',
        'user__username'
    )


# =====================================
# MEDICAL HISTORY MANAGEMENT
# =====================================

@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'doctor_name',
        'user',
        'visit_date'
    )

    search_fields = (
        'doctor_name',
        'user__username'
    )
