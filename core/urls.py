from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('register/', views.register, name='register'),
    path('login/', views.patient_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.patient_logout, name='logout'),
    path('my-appointments/',views.my_appointments,name='my_appointments'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('availability/',views.doctor_availability,name='doctor_availability'),
    path('contact/',views.contact,name='contact'),
    path('about/',views.about,name='about'),
    path('cancel-appointment/<int:appointment_id>/',views.cancel_appointment,name='cancel_appointment'),
    path('doctor/<int:doctor_id>/',views.doctor_profile,name='doctor_profile'),
    path('receipt/<int:appointment_id>/',views.download_receipt,name='download_receipt'),

]