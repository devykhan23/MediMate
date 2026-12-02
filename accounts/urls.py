
from django.urls import path
from . import views

urlpatterns = [
    # Experiment 6 - Authentication
    path('', views.signup_view, name='signup'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    # Existing MediMate Features
    path('add-appointment/', views.add_appointment, name='add_appointment'),
    path('add-medicine/', views.add_medicine, name='add_medicine'),
    path('generate-token/', views.generate_token, name='generate_token'),
    path('add-report/', views.add_report, name='add_report'),
    path('add-history/', views.add_history, name='add_history'),

    # Experiment 7 - Profile Management
    path('profile/', views.profile_view, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('delete-profile-image/', views.delete_profile_image, name='delete_profile_image'),


    # Experiment 5 - CRUD Operations
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/add/', views.appointment_create, name='appointment_create'),
    path('appointments/edit/<int:pk>/', views.appointment_update, name='appointment_update'),
    path('appointments/delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),
    path(
    'edit-personal-details/',
    views.edit_personal_details,
    name='edit_personal_details'
),
]
