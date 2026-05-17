from django.db import models

class Hospital(models.Model):
    name        = models.CharField(max_length=200)
    address     = models.TextField()
    phone       = models.CharField(max_length=20)
    email       = models.EmailField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    SPECIALIZATION_CHOICES = [
        ('Cardiology',      'Cardiology'),
        ('Dermatology',     'Dermatology'),
        ('General',         'General Medicine'),
        ('Neurology',       'Neurology'),
        ('Orthopedics',     'Orthopedics'),
        ('Pediatrics',      'Pediatrics'),
        ('Psychiatry',      'Psychiatry'),
        ('Radiology',       'Radiology'),
    ]

    hospital       = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='doctors')
    name           = models.CharField(max_length=200)
    specialization = models.CharField(max_length=100, choices=SPECIALIZATION_CHOICES)
    phone          = models.CharField(max_length=20)
    email          = models.EmailField()
    experience     = models.PositiveIntegerField(help_text='Years of experience')
    available_days = models.CharField(max_length=200, default='Mon-Fri')

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending',   'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    # Patient info
    patient_name  = models.CharField(max_length=200)
    patient_email = models.EmailField()
    patient_phone = models.CharField(max_length=20)
    patient_age   = models.PositiveIntegerField()
    problem       = models.TextField(help_text='Describe your symptoms / reason for visit')

    # Booking info
    doctor          = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status          = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    booked_at       = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} → Dr. {self.doctor.name} on {self.appointment_date}"
