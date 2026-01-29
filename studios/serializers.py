from rest_framework import serializers
from .models import Pemusik, Studio, Jadwal, Booking, Pembayaran

class StudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = '__all__'

class PemusikSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pemusik
        fields = '__all__'

class JadwalSerializer(serializers.ModelSerializer):
    # Mengambil nama studio agar tidak muncul 'undefined' di frontend
    nama_studio = serializers.ReadOnlyField(source='studio.nama')

    class Meta:
        model = Jadwal
        fields = ['id', 'studio', 'nama_studio', 'jam_mulai', 'jam_selesai', 'is_tersedia']

class BookingSerializer(serializers.ModelSerializer):
    # Field tambahan agar nama studio muncul di riwayat
    nama_studio = serializers.ReadOnlyField(source='jadwal.studio.nama')
    
    # Pastikan jam_mulai dan harga juga ikut terkirim
    jam_mulai = serializers.ReadOnlyField(source='jadwal.jam_mulai')
    jam_selesai = serializers.ReadOnlyField(source='jadwal.jam_selesai')
    
    # Total harga dari harga_per_jam
    total_harga = serializers.ReadOnlyField(source='jadwal.studio.harga_per_jam')

    class Meta:
        model = Booking
        fields = ['id', 'jadwal', 'pemusik', 'nama_studio', 'jam_mulai', 'jam_selesai', 
                  'total_harga', 'status_pembayaran', 'waktu_booking']

class PembayaranSerializer(serializers.ModelSerializer):
    booking_detail = BookingSerializer(source='booking', read_only=True)
    
    class Meta:
        model = Pembayaran
        fields = ['id', 'booking', 'booking_detail', 'metode', 'total_bayar', 'bukti_transaksi']
