from django.urls import path
from . import views

urlpatterns = [
    path('',                   views.home,               name='home'),
    path('doctors/',           views.doctors_list,        name='doctors'),
    path('hospitals/',         views.hospitals_list,      name='hospitals'),
    path('book/',              views.book_appointment,    name='book_appointment'),
    path('success/',           views.appointment_success, name='appointment_success'),
    path('my-appointments/',   views.my_appointments,     name='my_appointments'),
]
