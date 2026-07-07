from django.shortcuts import render, redirect,get_object_or_404
from .models import Doctor, Appointment
from django.contrib.auth.models import User
from .models import RegisterForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from datetime import date
from .models import AppointmentForm
from .models import DoctorAvailability
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime


def home(request):
    return render(request, 'home.html')

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            user.set_password(user.password)
            user.save()

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def patient_login(request):

    message = ""

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("dashboard")

        else:

            message = "Invalid Username or Password"

    return render(
        request,
        "login.html",
        {
            "message": message
        }
    )

@login_required
def dashboard(request):

    appointments = Appointment.objects.filter(
        patient=request.user
    ).order_by('-appointment_date')[:5]

    context = {
        'total_appointments':
        Appointment.objects.filter(
            patient=request.user
        ).count(),

        'upcoming_appointments':
        Appointment.objects.filter(
            patient=request.user,
            status='Pending'
        ).count(),

        'total_doctors':
        Doctor.objects.count(),

        'appointments':
        appointments,
    }

    return render(
        request,
        'dashboard.html',
        context
    )

def patient_logout(request):
    logout(request)
    return redirect('login')



@login_required(login_url='login')
def my_appointments(request):

    appointments = Appointment.objects.filter(
        patient=request.user
    ).order_by('-appointment_date')

    return render(
        request,
        'my_appointments.html',
        {
            'appointments': appointments
        }
    )
def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')



def doctor_availability(request):

    availability = DoctorAvailability.objects.all()

    return render(
        request,
        'doctor_availability.html',
        {
            'availability': availability
        }
    )

@login_required
def book_appointment(request):

    doctors = Doctor.objects.all()
    message = ""

    if request.method == "POST":

        doctor_id = request.POST.get("doctor")
        appointment_date = request.POST.get("appointment_date")
        appointment_time = request.POST.get("appointment_time")

        doctor = Doctor.objects.get(id=doctor_id)

        already_booked = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        ).exists()

        if already_booked:
            message = "This slot is already booked."

        else:
            Appointment.objects.create(
                patient=request.user,
                doctor=doctor,
                appointment_date=appointment_date,
                appointment_time=appointment_time
            )

            return redirect('my_appointments')

    return render(
        request,
        'book_appointment.html',
        {
            'doctors': doctors,
            'message': message
        }
    )

@login_required
def cancel_appointment(request, appointment_id):

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=request.user
    )

    if appointment.status == 'Pending':
        appointment.status = 'Cancelled'
        appointment.save()

    return redirect('my_appointments')

def doctor_profile(request, doctor_id):

    doctor = get_object_or_404(
        Doctor,
        id=doctor_id
    )

    return render(
        request,
        'doctor_profile.html',
        {
            'doctor': doctor
        }
    )


def download_receipt(request, appointment_id):

    appointment = Appointment.objects.get(id=appointment_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = (
        f'attachment; filename="Appointment_{appointment.id}.pdf"'
    )

    p = canvas.Canvas(response)

    # Header
    p.setFillColor(colors.HexColor("#0ea5e9"))
    p.rect(0, 760, 600, 80, fill=1)

    p.setFillColor(colors.white)
    p.setFont("Helvetica-Bold", 22)
    p.drawString(170, 790, "MEDICARE HOSPITAL")

    p.setFont("Helvetica", 12)
    p.drawString(205, 770, "Appointment Receipt")

    # Hospital Details
    p.setFillColor(colors.black)

    p.setFont("Helvetica", 11)

    p.drawString(
        50,
        730,
        "Address: Hospital Road, Bhubaneswar, Odisha"
    )

    p.drawString(
        50,
        710,
        "Phone: +91 9876543210"
    )

    p.drawString(
        300,
        710,
        "Email: hospital@gmail.com"
    )

    # Receipt Information

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 670, "Appointment Details")

    p.line(50, 665, 550, 665)

    y = 630

    details = [
        ("Receipt ID", appointment.id),
        ("Patient Name", appointment.patient.username),
        ("Doctor Name", appointment.doctor.name),
        ("Specialization", appointment.doctor.specialization),
        ("Appointment Date", appointment.appointment_date),
        ("Appointment Time", appointment.appointment_time),
        ("Status", appointment.status),
        ("Generated On", datetime.now().strftime("%d-%m-%Y %I:%M %p"))
    ]

    p.setFont("Helvetica", 12)

    for label, value in details:
        p.drawString(60, y, f"{label}:")
        p.drawString(220, y, str(value))
        y -= 35

    # Approval Stamp

    p.setFillColor(colors.HexColor("#16a34a"))
    p.circle(450, 330, 45, fill=1)

    p.setFillColor(colors.white)
    p.setFont("Helvetica-Bold", 10)

    p.drawCentredString(
        450,
        335,
        "APPROVED"
    )

    p.drawCentredString(
        450,
        320,
        "HOSPITAL"
    )

    # Signature Section

    p.setFillColor(colors.black)

    p.line(60, 250, 220, 250)

    p.drawString(
        90,
        230,
        "Doctor Signature"
    )

    p.line(330, 250, 500, 250)

    p.drawString(
        350,
        230,
        "Administrator"
    )

    # Footer

    p.line(50, 180, 550, 180)

    p.setFont("Helvetica-Oblique", 11)

    p.drawString(
        100,
        150,
        "Thank you for choosing City Care Hospital."
    )

    p.drawString(
        80,
        130,
        "Please arrive 15 minutes before your appointment."
    )

    p.drawString(
        190,
        100,
        "Get Well Soon!"
    )

    p.save()

    return response