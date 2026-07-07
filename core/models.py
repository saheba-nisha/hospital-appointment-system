from django.db import models
from django import forms
from django.contrib.auth.models import User

    
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField(default=0)
    qualification = models.CharField(max_length=200, default="")

    doctor_image = models.ImageField(
        upload_to='doctors/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name
    

class Appointment(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    appointment_date = models.DateField()
    appointment_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"{self.patient.username} - {self.doctor.name}"

class DoctorAvailability(models.Model):

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    time_slot = models.CharField(
        max_length=20
    )

    is_available = models.BooleanField(
        default=True
    )

    def __str__(self):
        return f"{self.doctor.name} - {self.date} - {self.time_slot}"




class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder':'Enter Password'
            }
        )
    )

    first_name = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder':'Enter Full Name'
            }
        )
    )

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder':'Choose Username'
            }
        )
    )

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'placeholder':'Enter Email Address'
            }
        )
    )

    class Meta:
        model = User
        fields = [
            'first_name',
            'username',
            'email',
            'password'
        ]



class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'doctor',
            'appointment_date',
            'appointment_time'
        ]

        widgets = {
            'appointment_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),

            'appointment_time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            )
        }


