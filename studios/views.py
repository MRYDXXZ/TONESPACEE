from rest_framework import viewsets
from .models import Pemusik, Studio, Jadwal, Booking, Pembayaran
from .serializers import PemusikSerializer, StudioSerializer, JadwalSerializer, BookingSerializer, PembayaranSerializer

class PemusikViewSet(viewsets.ModelViewSet):
    queryset = Pemusik.objects.all()
    serializer_class = PemusikSerializer

class StudioViewSet(viewsets.ModelViewSet):
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer

class JadwalViewSet(viewsets.ModelViewSet):
    queryset = Jadwal.objects.all()
    serializer_class = JadwalSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class PembayaranViewSet(viewsets.ModelViewSet):
    queryset = Pembayaran.objects.all()
    serializer_class = PembayaranSerializer
