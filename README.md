# 🎵 TONE SPACE - Studio Booking Management System

Sistem manajemen booking studio musik berbasis **Django REST Framework** dengan frontend **HTML/CSS/JavaScript**.

---

## 📋 Daftar Isi
- [Fitur Utama](#fitur-utama)
- [Struktur Folder](#struktur-folder)
- [Setup Backend](#setup-backend)
- [Setup Frontend](#setup-frontend)
- [API Documentation](#api-documentation)
- [Troubleshooting](#troubleshooting)

---

## ✨ Fitur Utama

✅ **Authentication**: Login dengan JWT Token  
✅ **Studio Management**: CRUD studio dengan detail lokasi dan harga  
✅ **Jadwal Booking**: Kelola jadwal ketersediaan studio  
✅ **Booking System**: Pemusik dapat booking studio sesuai jadwal  
✅ **Payment Tracking**: Pencatatan status pembayaran  
✅ **API Documentation**: Swagger UI untuk testing endpoint  

---

## 📁 Struktur Folder

```
FRAMEWORK PRG/
├── TONESPACE/                    # Backend (Django)
│   ├── config/                   # Konfigurasi Django
│   │   ├── settings.py          # ⚙️ Settings (CORS, JWT, Database)
│   │   ├── urls.py              # 🔗 URL Routing
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── studios/                 # Main App
│   │   ├── models.py            # 📊 Database Models
│   │   ├── serializers.py       # 🔄 API Serializers
│   │   ├── views.py             # 🎯 API ViewSets
│   │   ├── admin.py
│   │   ├── apps.py
│   │   └── migrations/
│   ├── env/                     # Virtual Environment
│   ├── db.sqlite3               # 📦 Database
│   ├── manage.py
│   └── requirements.txt (jika ada)
│
└── TONESPACE_FRONTEND/           # Frontend (Standalone)
    ├── css/
    │   └── style.css            # 🎨 Styling
    ├── js/
    │   ├── auth.js              # 🔐 Authentication
    │   └── api.js               # 📡 API Communication
    ├── login.html
    ├── dashboard.html
    └── booking.html
```

---

## 🚀 Setup Backend

### 1. Aktivasi Virtual Environment
```bash
cd TONESPACE
env\Scripts\activate   # Windows
# atau
source env/bin/activate  # Linux/Mac
```

### 2. Instal Dependencies (jika belum)
```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers drf-spectacular pyyaml
```

### 3. Migration Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Buat Superuser (Admin)
```bash
python manage.py createsuperuser
# Username: admin
# Password: (masukkan password)
```

### 5. Run Server
```bash
python manage.py runserver
```

Server akan berjalan di: **http://127.0.0.1:8000**

### 6. Akses Django Admin
```
http://127.0.0.1:8000/admin/
```

### 7. Buat Data Sample (Opsional)
```python
python manage.py shell

# Buat Studio
from studios.models import Studio
Studio.objects.create(
    nama="Studio A",
    lokasi="Jakarta",
    harga_per_jam=150000,
    kapasitas=5
)

# Buat Pemusik
from studios.models import Pemusik
Pemusik.objects.create(
    nama="Andi Wijaya",
    email="andi@email.com",
    no_telp="08123456789"
)
```

---

## 💻 Setup Frontend

### 1. Buka Folder Frontend
```bash
cd TONESPACE_FRONTEND
```

### 2. Jalankan di Browser (Simple HTTP Server)
```bash
# Python 3
python -m http.server 8001

# Atau gunakan VS Code Live Server extension
```

Akses: **http://localhost:8001/login.html**

### 3. Test Login
- **Username**: admin (sesuai yang dibuat di superuser)
- **Password**: (password yang dibuat)

---

## 🔗 API Documentation

### Base URL
```
http://127.0.0.1:8000/api/
```

### Authentication
Semua endpoint (kecuali login) memerlukan JWT Token:
```javascript
headers: {
    'Authorization': 'Bearer <ACCESS_TOKEN>'
}
```

### Endpoints

| Method | Endpoint | Deskripsi | Auth |
|--------|----------|-----------|------|
| POST | `/login/` | Login & dapatkan token | ❌ |
| GET | `/studios/` | List semua studio | ✅ |
| POST | `/studios/` | Buat studio baru | ✅ |
| GET | `/studios/{id}/` | Detail studio | ✅ |
| PUT | `/studios/{id}/` | Update studio | ✅ |
| DELETE | `/studios/{id}/` | Hapus studio | ✅ |
| GET | `/jadwal/` | List jadwal | ✅ |
| POST | `/jadwal/` | Buat jadwal | ✅ |
| GET | `/pemusik/` | List pemusik | ✅ |
| POST | `/booking/` | Buat booking baru | ✅ |
| GET | `/booking/` | List booking | ✅ |

### Contoh Request

#### Login
```bash
curl -X POST http://127.0.0.1:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password123"}'
```

**Response:**
```json
{
    "access": "eyJhbGciOiJIUzI1NiIs...",
    "refresh": "eyJhbGciOiJIUzI1NiIs..."
}
```

#### Get Studios
```bash
curl -X GET http://127.0.0.1:8000/api/studios/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

#### Create Booking
```bash
curl -X POST http://127.0.0.1:8000/api/booking/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "jadwal": 1,
    "pemusik": 1
  }'
```

### Swagger UI Documentation
Akses: **http://127.0.0.1:8000/api/docs/**

---

## 📊 Models

### Studio
```python
- id (Primary Key)
- nama (String)
- lokasi (String)
- harga_per_jam (Integer)
- kapasitas (Integer)
- deskripsi (Text)
```

### Pemusik
```python
- id (Primary Key)
- nama (String)
- email (Email)
- no_telp (String)
- alamat (Text)
```

### Jadwal
```python
- id (Primary Key)
- studio (ForeignKey → Studio)
- jam_mulai (DateTime)
- jam_selesai (DateTime)
- is_tersedia (Boolean)
```

### Booking
```python
- id (Primary Key)
- jadwal (ForeignKey → Jadwal)
- pemusik (ForeignKey → Pemusik)
- tanggal_booking (DateTime)
- status (Choice: pending/confirmed/cancelled)
```

### Pembayaran
```python
- id (Primary Key)
- booking (ForeignKey → Booking)
- jumlah (Decimal)
- metode_pembayaran (Choice)
- tanggal_pembayaran (DateTime)
- status (Choice: pending/paid/failed)
```

---

## 🔧 Konfigurasi Penting

### settings.py

#### CORS Configuration
```python
CORS_ALLOW_ALL_ORIGINS = True  # Production: ganti dengan whitelist
```

#### JWT Configuration
```python
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}
```

#### Installed Apps
```python
INSTALLED_APPS = [
    'rest_framework',
    'rest_framework_simplejwt',
    'drf_spectacular',
    'corsheaders',
    'studios',
]
```

---

## 🐛 Troubleshooting

### Problem: "Undefined" di Frontend Booking
**Penyebab**: Serializer tidak mengirim field yang diperlukan  
**Solusi**: Pastikan `JadwalSerializer` memiliki `nama_studio`:
```python
class JadwalSerializer(serializers.ModelSerializer):
    nama_studio = serializers.ReadOnlyField(source='studio.nama')
    
    class Meta:
        model = Jadwal
        fields = ['id', 'studio', 'nama_studio', 'jam_mulai', 'jam_selesai', 'is_tersedia']
```

### Problem: "CORS Blocked"
**Penyebab**: Frontend & Backend beda origin  
**Solusi**: Pastikan `CORS_ALLOW_ALL_ORIGINS = True` di settings.py

### Problem: "401 Unauthorized"
**Penyebab**: Token expired atau invalid  
**Solusi**: 
1. Login ulang untuk dapatkan token baru
2. Refresh token jika belum expired

### Problem: Server tidak jalan
```bash
# Pastikan virtual environment aktif
env\Scripts\activate

# Cek port 8000 apakah sudah dipakai
netstat -ano | findstr :8000

# Jalankan server di port berbeda
python manage.py runserver 8002
```

---

## 📱 Testing Frontend Locally

### Menggunakan VS Code Live Server
1. Install extension: **Live Server** (Five Server)
2. Klik kanan di folder `TONESPACE_FRONTEND`
3. Pilih "Open with Live Server"

### Menggunakan Python HTTP Server
```bash
cd TONESPACE_FRONTEND
python -m http.server 8001
```

Akses: **http://localhost:8001**

---

## 🎯 Alur Penggunaan

1. **Login** → login.html
2. **Dashboard** → dashboard.html (lihat studio)
3. **Booking** → booking.html (pilih pemusik, studio, jadwal)
4. **Konfirmasi** → booking berhasil

---

## 💡 Tips Development

- **Debug API**: Buka browser DevTools (F12) → Network tab
- **Test Endpoint**: Gunakan Swagger UI: `http://127.0.0.1:8000/api/docs/`
- **Check Database**: Masuk Admin Panel untuk verify data
- **Clear Cache**: `Ctrl+Shift+Del` di browser sebelum test ulang

---

## 📝 Notes

- Pastikan Django server dan Frontend server berjalan di port berbeda
- Token JWT valid selama 60 menit (bisa diubah di SIMPLE_JWT config)
- Semua tanggal menggunakan timezone UTC (bisa diubah di settings.py)

---

## 👨‍💻 Developer Info

**Created**: January 2026  
**Framework**: Django 6.0.1 + Django REST Framework 3.16.1  
**Database**: SQLite3  
**Frontend**: Pure HTML/CSS/JavaScript  

---

**Happy Coding! 🚀**
