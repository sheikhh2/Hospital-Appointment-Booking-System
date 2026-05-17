# 🏥 MediCare — Hospital Appointment Booking System
### Built with Python + Django | SQLite (default) or MySQL

---

## 📁 Project Structure

```
hospital_project/
│
├── hospital_project/        ← Django config folder
│   ├── settings.py          ← Database & app settings
│   └── urls.py              ← Root URL config
│
├── hospital_app/            ← Main app
│   ├── models.py            ← Hospital, Doctor, Appointment models
│   ├── views.py             ← All page logic
│   ├── forms.py             ← Appointment form
│   ├── urls.py              ← App URLs
│   ├── admin.py             ← Django Admin config
│   └── templates/
│       └── hospital_app/
│           ├── base.html           ← Common layout + navbar
│           ├── home.html           ← Landing page
│           ├── hospitals.html      ← Hospital list
│           ├── doctors.html        ← Doctor list
│           ├── book_appointment.html  ← Booking form
│           ├── success.html        ← Booking success
│           └── my_appointments.html   ← Check appointment status
│
├── seed_data.py             ← Script to add sample data
├── manage.py
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### Step 1 — Install Django
```bash
pip install django
```

### Step 2 — Run migrations (creates DB tables)
```bash
cd hospital_project
python manage.py makemigrations
python manage.py migrate
```

### Step 3 — Add sample data
```bash
python seed_data.py
```

### Step 4 — Create admin user
```bash
python manage.py createsuperuser
```

### Step 5 — Run the server
```bash
python manage.py runserver
```

Open: **http://127.0.0.1:8000**

---

## 🔗 Pages

| URL                    | Page                        |
|------------------------|-----------------------------|
| `/`                    | Home page                   |
| `/hospitals/`          | Hospital list               |
| `/doctors/`            | Doctor list                 |
| `/book/`               | Book an appointment         |
| `/success/`            | Booking success             |
| `/my-appointments/`    | Check appointment by email  |
| `/admin/`              | Django Admin Panel          |

---

## 🗄️ MySQL Setup (Optional)

To switch from SQLite to MySQL, edit `settings.py`:

```python
# Install driver first:  pip install mysqlclient

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hospital_db',       # Create this DB in MySQL first
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Then in MySQL:
```sql
CREATE DATABASE hospital_db;
```

Then re-run migrations:
```bash
python manage.py migrate
```

---

## 🧩 Models Summary

| Model       | Fields                                                        |
|-------------|---------------------------------------------------------------|
| Hospital    | name, address, phone, email, description                     |
| Doctor      | name, specialization, hospital, phone, email, experience, available_days |
| Appointment | patient_name, email, phone, age, problem, doctor, date, time, status |
