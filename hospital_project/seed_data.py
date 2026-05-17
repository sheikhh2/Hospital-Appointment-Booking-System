import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospital_project.settings')
django.setup()

from hospital_app.models import Hospital, Doctor

# ── Hospitals ──────────────────────────────────────────
h1 = Hospital.objects.get_or_create(
    name='City General Hospital',
    defaults=dict(
        address='123 Main Street, Mumbai, Maharashtra 400001',
        phone='+91 22 1234 5678',
        email='info@citygeneral.com',
        description='A leading multi-speciality hospital serving the city since 1985.'
    )
)[0]

h2 = Hospital.objects.get_or_create(
    name='Apollo Wellness Center',
    defaults=dict(
        address='45 Health Avenue, Pune, Maharashtra 411001',
        phone='+91 20 9876 5432',
        email='contact@apollowellness.com',
        description='Modern facility focused on preventive and specialist care.'
    )
)[0]

# ── Doctors ────────────────────────────────────────────
doctors_data = [
    dict(hospital=h1, name='Ramesh Sharma',   specialization='Cardiology',  phone='+91 98001 11111', email='ramesh@citygeneral.com',   experience=15, available_days='Mon, Wed, Fri'),
    dict(hospital=h1, name='Priya Nair',      specialization='Pediatrics',  phone='+91 98001 22222', email='priya@citygeneral.com',    experience=10, available_days='Tue, Thu, Sat'),
    dict(hospital=h1, name='Arjun Mehta',     specialization='Neurology',   phone='+91 98001 33333', email='arjun@citygeneral.com',    experience=12, available_days='Mon-Fri'),
    dict(hospital=h2, name='Sunita Desai',    specialization='Dermatology', phone='+91 98001 44444', email='sunita@apollowellness.com', experience=8,  available_days='Mon, Wed, Fri'),
    dict(hospital=h2, name='Vikram Patel',    specialization='Orthopedics', phone='+91 98001 55555', email='vikram@apollowellness.com', experience=20, available_days='Tue, Thu'),
    dict(hospital=h2, name='Anjali Kulkarni', specialization='General',     phone='+91 98001 66666', email='anjali@apollowellness.com', experience=6,  available_days='Mon-Sat'),
]

for d in doctors_data:
    Doctor.objects.get_or_create(name=d['name'], defaults=d)

print("✅ Sample data added successfully!")
print(f"   Hospitals : {Hospital.objects.count()}")
print(f"   Doctors   : {Doctor.objects.count()}")
