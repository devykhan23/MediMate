
from django import forms
from django.core.files.uploadedfile import UploadedFile
from PIL import Image
from django import forms
from django.core.files.uploadedfile import UploadedFile
from PIL import Image
from .models import Profile, Appointment
from django import forms
from .models import Profile, Appointment


# =====================================
# APPOINTMENT FORM
# =====================================

class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'doctor_name',
            'appointment_date',
            'appointment_time',
            'reason'
        ]


# =====================================
# PROFILE IMAGE FORM
# =====================================

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = ['profile_image']

        widgets = {
            'profile_image': forms.ClearableFileInput(
                attrs={
                    'accept': 'image/jpeg,image/png'
                }
            )
        }

    def clean_profile_image(self):

        image = self.cleaned_data.get('profile_image')

        if not image:
            return image

        # Validate newly uploaded images
        if isinstance(image, UploadedFile):

            # Maximum size: 2 MB
            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image size must not exceed 2 MB."
                )

            try:
                image.seek(0)

                with Image.open(image) as img:
                    img.verify()

            except Exception:
                raise forms.ValidationError(
                    "Please upload a valid JPG or PNG image."
                )

            finally:
                image.seek(0)

        return image

# =====================================
# PATIENT PERSONAL DETAILS FORM
# =====================================


class PatientDetailsForm(forms.ModelForm):

    first_name = forms.CharField(
        max_length=150,
        required=False
    )

    last_name = forms.CharField(
        max_length=150,
        required=False
    )

    email = forms.EmailField(
        required=False
    )

    class Meta:
        model = Profile

        fields = [
            'first_name',
            'last_name',
            'date_of_birth',
            'gender',
            'phone_number',
            'address',
            'emergency_contact_name',
            'emergency_contact_relationship',
            'emergency_contact_phone',
            'blood_group',
            'allergies',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'address': forms.Textarea(
                attrs={'rows': 3}
            ),

            'blood_group': forms.Select(),

            'allergies': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Enter known allergies or write None'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:

            self.fields['first_name'].initial = (
                self.instance.user.first_name
            )

            self.fields['last_name'].initial = (
                self.instance.user.last_name
            )

            self.fields['email'].initial = (
                self.instance.user.email
            )

    def save(self, commit=True):

        profile = super().save(commit=False)

        user = profile.user

        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            profile.save()

        return profile
