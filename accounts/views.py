from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.files.storage import default_storage
from django.utils import timezone

from .models import (
    Profile,
    Appointment,
    MedicineReminder,
    QueueToken,
    MedicalReport,
    MedicalHistory
)

from .forms import (
    AppointmentForm,
    ProfileForm,
    PatientDetailsForm
)

# Signup
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


# Login
def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Invalid username or password!'

    return render(request, 'login.html', {'error': error})




# =====================================
# PATIENT DASHBOARD - DATABASE CONNECTED
# =====================================

@login_required
def dashboard_view(request):

    # Get logged-in patient's profile
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if not profile.patient_id:
        profile.save()

    # Appointments
    appointments = Appointment.objects.filter(
        user=request.user
    ).order_by(
        'appointment_date',
        'appointment_time'
    )

    # Medicine reminders
    medicines = MedicineReminder.objects.filter(
        user=request.user,
        is_active=True
    ).order_by('reminder_time')

    # Medical history
    history = MedicalHistory.objects.filter(
        user=request.user
    ).order_by('-visit_date')

    # Medical reports
    reports = MedicalReport.objects.filter(
        user=request.user
    ).order_by('-report_date')

    # Latest queue token
    latest_token = QueueToken.objects.filter(
        user=request.user
    ).order_by('-created_at').first()

    # Queue information
    if latest_token:

        current_token = latest_token.token_number
        queue_status = latest_token.status

        # Get People Ahead value entered by Admin
        people_ahead = latest_token.people_ahead

    else:

        current_token = '--'
        queue_status = 'Not Assigned'
        people_ahead = None

    # Dashboard information
    context = {

        'profile': profile,

        'patient_name': (
            request.user.get_full_name()
            or request.user.username
        ),

        'patient_id': profile.patient_id,

        'age': profile.age,

        'blood_group': profile.blood_group,

        'appointments': appointments,

        'medicines': medicines,

        'history': history,

        'reports': reports,

        'current_token': current_token,

        'queue_status': queue_status,

        'people_ahead': people_ahead,

    }

    # Display dashboard
    return render(
        request,
        'dashboard.html',
        context
    )

@login_required
def add_appointment(request):
    if request.method == 'POST':
        Appointment.objects.create(
            user=request.user,
            doctor_name=request.POST.get('doctor_name'),
            appointment_date=request.POST.get('appointment_date'),
            appointment_time=request.POST.get('appointment_time'),
            reason=request.POST.get('reason'),
        )
        return redirect('dashboard')

    return render(request, 'add_appointment.html')

@login_required
def add_medicine(request):
    if request.method == 'POST':
        MedicineReminder.objects.create(
            user=request.user,
            medicine_name=request.POST.get('medicine_name'),
            dosage=request.POST.get('dosage'),
            reminder_time=request.POST.get('reminder_time'),
        )
        return redirect('dashboard')

    return render(request, 'add_medicine.html')
@login_required
def generate_token(request):
    if request.method == 'POST':

        last_token = QueueToken.objects.order_by('-id').first()

        if last_token:
            number = last_token.id + 1
        else:
            number = 1

        QueueToken.objects.create(
            user=request.user,
            token_number=f"T-{number:03d}",
            status="Waiting"
        )

        return redirect('dashboard')

    return render(request, 'generate_token.html')

# Logout
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')

@login_required
def add_report(request):
    if request.method == 'POST':
        MedicalReport.objects.create(
            user=request.user,
            report_name=request.POST.get('report_name'),
            report_date=request.POST.get('report_date'),
            description=request.POST.get('description')
        )
        return redirect('dashboard')

    return render(request, 'add_report.html')

@login_required
def add_history(request):
    if request.method == 'POST':
        MedicalHistory.objects.create(
            user=request.user,
            doctor_name=request.POST.get('doctor_name'),
            visit_date=request.POST.get('visit_date'),
            description=request.POST.get('description')
        )
        return redirect('dashboard')

    return render(request, 'add_history.html')


# 1. View User Profile

# VIEW PATIENT PROFILE

@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    # Generate an ID for an existing profile if needed
    if not profile.patient_id:
        profile.save()

    return render(
        request,
        'profile.html',
        {
            'profile': profile,
            'patient': request.user,
        }
    )


# EDIT PERSONAL INFORMATION

@login_required
def edit_personal_details(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if not profile.patient_id:
        profile.save()

    if request.method == 'POST':

        form = PatientDetailsForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Your personal details have been updated successfully!"
            )

            return redirect('profile')

    else:

        form = PatientDetailsForm(
            instance=profile
        )

    return render(
        request,
        'edit_personal_details.html',
        {
            'form': form,
            'profile': profile,
        }
    )


# 2. Edit Profile Image

@login_required
def edit_profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        old_image_name = (
            profile.profile_image.name
            if profile.profile_image else ''
        )

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            updated_profile = form.save(commit=False)
            updated_profile.user = request.user
            updated_profile.save()

            new_image_name = (
                updated_profile.profile_image.name
                if updated_profile.profile_image else ''
            )

            # Delete old image after successful replacement
            if old_image_name and old_image_name != new_image_name:
                default_storage.delete(old_image_name)

            messages.success(
                request,
                "Profile picture updated successfully!"
            )

            return redirect('profile')

    else:

        form = ProfileForm(instance=profile)

    return render(
        request,
        'edit_profile.html',
        {
            'form': form,
            'profile': profile
        }
    )


# 3. Delete Profile Image
@login_required
def delete_profile_image(request):

    if request.method == 'POST':

        profile, created = Profile.objects.get_or_create(
            user=request.user
        )

        if profile.profile_image:

            profile.profile_image.delete(save=True)

            messages.success(
                request,
                "Profile picture deleted successfully!"
            )

    return redirect('profile')

@login_required
def appointment_list(request):

    appointments = Appointment.objects.filter(
        user=request.user
    ).order_by('-appointment_date')

    return render(
        request,
        'appointment_list.html',
        {'appointments': appointments}
    )

@login_required
def appointment_create(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()

            messages.success(
                request,
                "Appointment added successfully!"
            )

            return redirect('appointment_list')

    else:
        form = AppointmentForm()

    return render(
        request,
        'appointment_form.html',
        {'form': form}
    )

@login_required
def appointment_create(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()

            messages.success(
                request,
                "Appointment added successfully!"
            )

            return redirect('appointment_list')

    else:
        form = AppointmentForm()

    return render(
        request,
        'appointment_form.html',
        {'form': form}
    )

@login_required
def appointment_update(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = AppointmentForm(
            request.POST,
            instance=appointment
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Appointment updated successfully!"
            )

            return redirect('appointment_list')

    else:
        form = AppointmentForm(instance=appointment)

    return render(
        request,
        'appointment_form.html',
        {'form': form}
    )

@login_required
def appointment_delete(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        appointment.delete()

        messages.success(
            request,
            "Appointment deleted successfully!"
        )

        return redirect('appointment_list')

    return render(
        request,
        'appointment_confirm_delete.html',
        {'appointment': appointment}
    )
