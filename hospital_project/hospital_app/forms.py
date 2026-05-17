from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )
    appointment_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'})
    )

    class Meta:
        model  = Appointment
        fields = [
            'patient_name', 'patient_email', 'patient_phone',
            'patient_age', 'problem', 'doctor',
            'appointment_date', 'appointment_time',
        ]
        widgets = {
            'patient_name':  forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'patient_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'patient_age':   forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'problem':       forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe your symptoms...'}),
            'doctor':        forms.Select(attrs={'class': 'form-control'}),
        }
