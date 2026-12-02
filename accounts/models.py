
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import date


# ---------------- APPOINTMENT MODEL ----------------

class Appointment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    doctor_name = models.CharField(max_length=100)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=30, default='Pending')

    def __str__(self):
        return self.doctor_name


# ---------------- QUEUE TOKEN MODEL ----------------

class QueueToken(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    token_number = models.CharField(max_length=20)
    status = models.CharField(max_length=30, default='Waiting')
    people_ahead = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.token_number


# ---------------- MEDICINE REMINDER MODEL ----------------

class MedicineReminder(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    medicine_name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=100)
    reminder_time = models.TimeField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.medicine_name


# ---------------- MEDICAL REPORT MODEL ----------------

class MedicalReport(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    report_name = models.CharField(max_length=100)
    report_date = models.DateField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.report_name


# ---------------- MEDICAL HISTORY MODEL ----------------

class MedicalHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    doctor_name = models.CharField(max_length=100)
    visit_date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.doctor_name


# ---------------- PROFILE IMAGE VALIDATION ----------------

def validate_image_size(image):
    max_size = 2 * 1024 * 1024

    if image.size > max_size:
        raise ValidationError(
            "Image size should not exceed 2 MB."
        )


# ---------------- PATIENT PROFILE MODEL ----------------

class Profile(models.Model):

    GENDER_CHOICES = [
        ('Female', 'Female'),
        ('Male', 'Male'),
        ('Other', 'Other'),
        ('Prefer not to say', 'Prefer not to say'),
    ]

    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    patient_id = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        editable=False
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    gender = models.CharField(
        max_length=30,
        choices=GENDER_CHOICES,
        blank=True
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )

    address = models.TextField(blank=True)

    emergency_contact_name = models.CharField(
        max_length=100,
        blank=True
    )

    emergency_contact_relationship = models.CharField(
        max_length=50,
        blank=True
    )

    emergency_contact_phone = models.CharField(
        max_length=20,
        blank=True
    )

    blood_group = models.CharField(
        max_length=3,
        choices=BLOOD_GROUP_CHOICES,
        blank=True
    )

    allergies = models.TextField(blank=True)

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            ),
            validate_image_size
        ]
    )

    # Generate Patient ID automatically
    def save(self, *args, **kwargs):

        if not self.patient_id and self.user_id:
            self.patient_id = (
                f"MM{timezone.now().year}"
                f"{str(self.user_id).zfill(4)}"
            )

        super().save(*args, **kwargs)

    # Calculate patient age from date of birth
    @property
    def age(self):

        if not self.date_of_birth:
            return None

        today = date.today()

        return (
            today.year
            - self.date_of_birth.year
            - (
                (today.month, today.day)
                <
                (self.date_of_birth.month, self.date_of_birth.day)
            )
        )

    def __str__(self):
        return self.user.username
