from django.contrib import admin
from .models import Pemusik, Studio, Jadwal, Booking, Pembayaran

admin.site.register([Pemusik, Studio, Jadwal, Booking, Pembayaran])