from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Hospital, Doctor, Appointment
from .forms import AppointmentForm


def home(request):
    hospitals = Hospital.objects.all()
    doctors   = Doctor.objects.all()
    return render(request, 'hospital_app/home.html', {
        'hospitals': hospitals,
        'doctors':   doctors,
    })


def doctors_list(request):
    doctors = Doctor.objects.select_related('hospital').all()
    return render(request, 'hospital_app/doctors.html', {'doctors': doctors})


def hospitals_list(request):
    hospitals = Hospital.objects.prefetch_related('doctors').all()
    return render(request, 'hospital_app/hospitals.html', {'hospitals': hospitals})


def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Appointment booked successfully!')
            return redirect('appointment_success')
    else:
        form = AppointmentForm()
    return render(request, 'hospital_app/book_appointment.html', {'form': form})


def appointment_success(request):
    return render(request, 'hospital_app/success.html')


def my_appointments(request):
    email = request.GET.get('email', '')
    appointments = []
    if email:
        appointments = Appointment.objects.filter(patient_email=email).select_related('doctor')
    return render(request, 'hospital_app/my_appointments.html', {
        'appointments': appointments,
        'email': email,
    })
