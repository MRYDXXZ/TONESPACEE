from django.db import models
from django.contrib.auth.models import User

class Pemusik(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telepon = models.CharField(max_length=15)
    instrumen = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username

class Studio(models.Model):
    nama = models.CharField(max_length=100)
    harga_per_jam = models.DecimalField(max_digits=10, decimal_places=2)
    lokasi = models.TextField()

    def __str__(self):
        return self.nama

class Jadwal(models.Model):
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE, related_name='slot_jadwal')
    jam_mulai = models.DateTimeField()
    jam_selesai = models.DateTimeField()
    is_tersedia = models.BooleanField(default=True)

class Booking(models.Model):
    pemusik = models.ForeignKey(Pemusik, on_delete=models.CASCADE)
    jadwal = models.ForeignKey(Jadwal, on_delete=models.CASCADE)
    waktu_booking = models.DateTimeField(auto_now_add=True)
    status_pembayaran = models.BooleanField(default=False)

class Pembayaran(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    metode = models.CharField(max_length=50)
    total_bayar = models.DecimalField(max_digits=10, decimal_places=2)
    bukti_transaksi = models.CharField(max_length=255)  # Placeholder string
