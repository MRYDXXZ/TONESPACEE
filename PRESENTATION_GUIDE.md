# 📊 PRESENTATION GUIDE - TONE SPACE PROJECT

Panduan lengkap untuk presentasi Tone Space Studio Booking Management System.

---

## 📌 BAGIAN 1: PENJELASAN SINGKAT PROJECT

### 1.1 Tujuan Aplikasi

**TONE SPACE** adalah sistem manajemen booking studio musik yang memungkinkan:
- ✅ Studio owner dapat mengelola data studio dan jadwal ketersediaan
- ✅ Pemusik dapat melihat daftar studio dan melakukan booking
- ✅ Administrator dapat mengelola pembayaran dan booking status
- ✅ Otomasi pencatatan data booking dan pembayaran

**Problem yang diselesaikan:**
- ❌ Sebelumnya: Booking manual via telpon/WhatsApp → tidak terstruktur
- ✅ Sekarang: Booking digital → tercatat sistematis di database

---

### 1.2 Fitur Utama

| Fitur | Deskripsi | User |
|-------|-----------|------|
| **Authentication & Authorization** | Login dengan JWT Token, keamanan data | Admin, Pemusik |
| **Studio Management** | CRUD studio: nama, lokasi, harga, kapasitas | Admin |
| **Schedule Management** | Kelola jadwal ketersediaan studio per hari | Admin |
| **Booking System** | Pemusik dapat book studio sesuai jadwal tersedia | Pemusik |
| **Payment Tracking** | Catat status pembayaran setiap booking | Admin |
| **Dashboard** | View semua studio dan status booking | Semua User |
| **API Documentation** | Swagger UI untuk developer testing | Developer |

---

### 1.3 Alasan Memilih Arsitektur Decoupled (Frontend-Backend Terpisah)

#### ❌ Arsitektur Monolitik (Frontend + Backend dalam 1 folder)
```
❌ TONESPACE/
   ├── Frontend (HTML/CSS/JS)
   ├── Backend (Django)
   └── Database
```
**Masalah:**
- Ketika update Backend, file Frontend ikut ke-deploy → waste space
- Sulit scale: jika traffic tinggi, Backend dan Frontend bersaing resource
- Deployment rumit: harus re-build keseluruhan project
- Security: file sensitif Backend (env, secret key) berisiko terbuka

#### ✅ Arsitektur Decoupled (Frontend & Backend Terpisah)
```
✅ Root_Project/
   ├── TONESPACE/             (Backend API)
   └── TONESPACE_FRONTEND/    (Frontend UI)
```

**Keuntungan:**

| Aspek | Keuntungan |
|-------|-----------|
| **Scalability** | Backend & Frontend bisa scale independent, bisa di server/CDN berbeda |
| **Development** | Tim Frontend & Backend bisa kerja parallel tanpa conflict |
| **Deployment** | Update Frontend tidak perlu re-deploy Backend, dan sebaliknya |
| **Security** | File sensitif Django terisolasi di folder Backend saja |
| **Technology Flexibility** | Bisa ganti Frontend (HTML → React → Vue) tanpa ubah Backend |
| **Performance** | Frontend bisa cache di CDN, Backend bisa di cloud server |
| **Cost Efficiency** | Bisa pakai serverless untuk Frontend, managed database untuk Backend |

#### 📊 Perbandingan Arsitektur

```
MONOLITIK (❌)
├─ Tight Coupling: Frontend & Backend saling bergantung
├─ Deploy Bersama: Satu update kecil, deploy semua
├─ Resource Sharing: CPU/Memory dipakai keduanya
└─ Scaling: Sulit horizontal scaling

DECOUPLED (✅)
├─ Loose Coupling: Komunikasi via REST API saja
├─ Independent Deploy: Bisa deploy Frontend atau Backend saja
├─ Resource Isolation: Masing-masing ambil resource yang butuh
└─ Scaling: Mudah horizontal scaling via load balancer
```

---

### 1.4 Tech Stack yang Digunakan

#### Backend
```
Django 6.0.1              → Web Framework
Django REST Framework     → API Builder
JWT Token               → Authentication
SQLite3                 → Database
CORS Headers            → Enable Frontend-Backend Communication
drf-spectacular         → API Documentation (Swagger)
```

#### Frontend
```
HTML5                   → Structure
CSS3                    → Styling
JavaScript (Vanilla)    → Logic & API Communication
LocalStorage            → Client-side Token Storage
```

#### Why This Stack?
- ✅ **Django**: Mature, secure, built-in admin panel, ORM powerful
- ✅ **DRF**: Standard REST API framework, mudah di-extend
- ✅ **JWT**: Stateless auth, cocok untuk mobile & SPA
- ✅ **Vanilla JS**: Tidak perlu build tool, cocok untuk portofolio/learning
- ✅ **SQLite**: Cocok development, bisa migrasi ke PostgreSQL production

---

## 📺 BAGIAN 2: DEMO PROJECT (STEP-BY-STEP)

### 2.1 Pre-Demo Checklist

Pastikan sebelum presentasi:
```bash
# Terminal 1: Jalankan Django Server
cd TONESPACE
env\Scripts\activate
python manage.py runserver
# Output: Starting development server at http://127.0.0.1:8000/

# Terminal 2: Jalankan Frontend Server
cd TONESPACE_FRONTEND
python -m http.server 8001
# Output: Serving HTTP on 0.0.0.0 port 8001 ...
```

Buka 2 browser tabs:
- Tab 1: Backend Admin → `http://127.0.0.1:8000/admin/`
- Tab 2: Frontend → `http://localhost:8001/login.html`

---

### 2.2 Demo Flow

#### **STEP 1: Show Database Structure via Django Admin**

**Narasi:**
> "Mari kita lihat struktur data yang kita miliki. Saya akses Django Admin Panel di backend."

**Action:**
1. Buka Tab 1: `http://127.0.0.1:8000/admin/`
2. Login dengan username: `admin`, password: `<sesuai yang dibuat>`

**Tunjukkan:**
- ✅ Pemusik List (siapa saja yang bisa book)
- ✅ Studio List (semua studio tersedia)
- ✅ Jadwal List (waktu ketersediaan studio)

**Narasi sambil klik:**
> "Di sini terlihat 3 Pemusik yang terdaftar, 2 Studio dengan harga berbeda, dan masing-masing studio punya 4 jadwal per harinya. Database sudah berisi data sample untuk demo."

---

#### **STEP 2: Show API Documentation**

**Action:**
1. Buka tab baru: `http://127.0.0.1:8000/api/docs/`
2. Show Swagger UI

**Narasi:**
> "Ini adalah dokumentasi API otomatis yang di-generate oleh drf-spectacular. Setiap endpoint sudah terdokumentasi dengan parameter dan response format. Developer bisa langsung test API dari sini tanpa perlu Postman."

**Tunjukkan:**
- ✅ Endpoint `/api/login/` → Try it out → Show JWT token response
- ✅ Endpoint `/api/studios/` → Show list of studios
- ✅ Endpoint `/api/jadwal/` → Show jadwal dengan nama_studio

---

#### **STEP 3: Frontend Login**

**Narasi:**
> "Sekarang kita masuk ke aplikasi frontend sebagai end-user. Ini adalah halaman login yang akan meminta username dan password."

**Action:**
1. Buka Tab 2: `http://localhost:8001/login.html`
2. Show tampilan login page (bersih, professional)
3. Masukkan credentials:
   - Username: `admin`
   - Password: `<password>`
4. Klik "Masuk"

**Narasi sambil process:**
> "Saat saya klik Masuk, JavaScript di frontend akan mengirim POST request ke backend API endpoint `/api/login/`, mengirimkan username dan password. Backend akan validasi dan return JWT token. Token ini disimpan di localStorage dan akan digunakan untuk semua request berikutnya yang memerlukan authentication."

**Expected Result:**
- ✅ Login berhasil
- ✅ Redirect ke `dashboard.html`

---

#### **STEP 4: Dashboard - Show Studio List**

**Narasi:**
> "Ini adalah dashboard utama. Halaman ini menampilkan daftar semua studio yang tersedia dalam sistem."

**Action:**
1. Show halaman `dashboard.html`
2. Tunjukkan card-card studio dengan:
   - Nama Studio
   - Lokasi
   - Harga per jam
   - Tombol Hapus (untuk admin)

**Narasi sambil point:**
> "Setiap kartu menampilkan informasi studio penting. Harga ditampilkan dalam Rupiah. Sebagai admin, saya punya tombol Hapus untuk menghapus studio. Saat halaman ini dibuka, JavaScript otomatis memanggil API GET `/api/studios/` untuk mengambil data dari backend."

**Behind the Scenes:**
```javascript
// Code di js/api.js
async function renderStudios() {
    const studios = await fetchData('studios');
    // fetchData memanggil:
    // GET /api/studios/
    // Headers: { 'Authorization': 'Bearer <token>' }
    // Response: Array of studio objects
}
```

---

#### **STEP 5: Booking - The Core Feature**

**Narasi:**
> "Sekarang masuk ke fitur utama: Booking. Saya klik tombol Booking untuk membuat booking baru."

**Action:**
1. Klik tombol "Booking" di dashboard
2. Navigasi ke `booking.html`

**Tunjukkan 3 dropdown:**
1. **Pilih Pemusik** - dropdown dengan list semua pemusik
   - Data dari: `GET /api/pemusik/`
2. **Pilih Studio** - dropdown dengan list semua studio
   - Data dari: `GET /api/studios/`
3. **Pilih Jadwal** - dropdown yang dinamis sesuai studio terpilih
   - Data dari: `GET /api/jadwal/`
   - Filtered: hanya jadwal studio yang dipilih + is_tersedia=true

**Narasi sambil pilih:**
> "Perhatikan bagaimana dropdown Jadwal berubah sesuai Studio yang saya pilih. Ini adalah contoh client-side filtering dan dynamic rendering. Saat saya pilih Studio A, JavaScript hanya menampilkan jadwal milik Studio A yang masih tersedia."

**Key Point - Solve "Undefined" Problem:**
> "Sebelumnya di frontend ada masalah 'undefined' saat menampilkan nama studio di jadwal. Kenapa? Karena Serializer hanya mengirim ID studio, bukan nama-nya. Solusinya: di Backend JadwalSerializer, saya tambahkan field `nama_studio` yang mengambil nilai dari relasi `studio.nama`. Hasilnya, frontend bisa langsung akses nama studio tanpa perlu query tambahan."

```python
# studios/serializers.py
class JadwalSerializer(serializers.ModelSerializer):
    nama_studio = serializers.ReadOnlyField(source='studio.nama')
    
    class Meta:
        model = Jadwal
        fields = ['id', 'studio', 'nama_studio', 'jam_mulai', 'jam_selesai', 'is_tersedia']
```

---

#### **STEP 6: Complete Booking**

**Action:**
1. Pilih Pemusik: "Andi Wijaya"
2. Pilih Studio: "Studio A"
3. Lihat Jadwal auto-populated untuk Studio A
4. Pilih Jadwal: salah satu
5. Klik "Booking Sekarang"

**Expected Result:**
```javascript
// Backend will execute:
POST /api/booking/
{
    "jadwal": 1,
    "pemusik": 1
}

// Response: 
{
    "id": 1,
    "jadwal": 1,
    "pemusik": 1,
    "tanggal_booking": "2026-01-29T10:00:00Z",
    "status": "pending"
}
```

**Alert muncul:**
> "✅ Booking Berhasil Dibuat!"

**Narasi:**
> "Booking sekarang tercatat di database dengan status 'pending'. Admin dapat melihat booking ini di admin panel, confirm status, dan track pembayaran."

---

#### **STEP 7: Verify di Admin Panel**

**Action:**
1. Kembali ke Tab 1 (Admin Panel)
2. Refresh halaman
3. Klik "Booking"
4. Tunjukkan booking yang baru dibuat

**Narasi:**
> "Lihat! Booking yang baru saja kita buat dari frontend sudah tercatat di database. Ini membuktikan komunikasi Frontend-Backend berjalan dengan sempurna. Data mengalir: Frontend → API Request → Django Backend → Database."

---

#### **STEP 8: Logout**

**Action:**
1. Klik "Logout" di dashboard
2. Redirect ke `login.html`

**Behind the Scenes:**
```javascript
function logout() {
    localStorage.removeItem('token');  // Hapus JWT token
    window.location.href = 'login.html';  // Redirect login
}
```

**Narasi:**
> "Token dihapus dari localStorage, so user tidak bisa akses protected pages lagi tanpa login ulang."

---

### 2.3 Demo Time Tips

| Do | Don't |
|----|-------|
| ✅ Slow down, explain setiap step | ❌ Click terlalu cepat |
| ✅ Narasi jelas, gunakan terminology | ❌ Langsung tekan tombol tanpa penjelasan |
| ✅ Tunjukkan error handling | ❌ Hanya tunjukkan happy path |
| ✅ Check konsol (F12) saat ada API call | ❌ Ignore error di background |
| ✅ Highlight unique features | ❌ Tunjukkan semua feature sekaligus |

---

## 💻 BAGIAN 3: PENJELASAN KODING

### 3.1 Struktur Backend Django

#### **Folder Layout**
```
TONESPACE/
├── config/
│   ├── settings.py      ← Configuration (INSTALLED_APPS, Database, JWT, CORS)
│   ├── urls.py          ← URL Routing (endpoint definition)
│   ├── wsgi.py          ← WSGI server config (production)
│   └── asgi.py          ← ASGI server config (async)
│
├── studios/             ← Main App
│   ├── models.py        ← Database Models (Pemusik, Studio, Jadwal, Booking)
│   ├── serializers.py   ← REST Serializers (convert DB model → JSON)
│   ├── views.py         ← ViewSets (API logic)
│   ├── admin.py         ← Django Admin configuration
│   └── migrations/      ← Database change history
│
├── manage.py            ← Django CLI
└── db.sqlite3           ← SQLite Database file
```

---

#### **3.2 Alur Request-Response Backend**

```
Frontend HTTP Request
        ↓
config/urls.py      (Route ke ViewSet yang sesuai)
        ↓
studios/views.py    (ViewSet handle request, call models/serializers)
        ↓
studios/models.py   (Query database via ORM)
        ↓
Database (SQLite3)  (Execute query, return data)
        ↓
studios/serializers.py (Convert model instance → JSON)
        ↓
views.py            (Return Response)
        ↓
Frontend HTTP Response (JSON)
```

---

### 3.3 Core Components Explanation

#### **1. Models (Database Schema)**

**File**: `studios/models.py`

```python
class Studio(models.Model):
    """Mewakili physical studio"""
    nama = models.CharField(max_length=100)
    lokasi = models.CharField(max_length=255)
    harga_per_jam = models.IntegerField()
    kapasitas = models.IntegerField()
```

**Database Effect:**
```sql
CREATE TABLE studios_studio (
    id INTEGER PRIMARY KEY,
    nama VARCHAR(100),
    lokasi VARCHAR(255),
    harga_per_jam INTEGER,
    kapasitas INTEGER
);
```

**Relational Models:**
```python
class Jadwal(models.Model):
    """Jadwal ketersediaan studio"""
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE)
    # ↑ Foreign Key: 1 Studio bisa punya banyak Jadwal
    jam_mulai = models.DateTimeField()
    jam_selesai = models.DateTimeField()
    is_tersedia = models.BooleanField(default=True)
```

**Relational Diagram:**
```
Studio (1) ──────→ (Many) Jadwal
           has_many
           
Studio (1) ──────→ (Many) Booking
           has_many            ↓
                          Pemusik (Many)
                          
Booking (Many) ──→ (1) Jadwal
                        
Jadwal (1) ────→ (1) Studio
```

---

#### **2. Serializers (Data Format Converter)**

**File**: `studios/serializers.py`

**Purpose**: Convert Django Model instances ↔ JSON

**Simple Serializer:**
```python
class StudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = '__all__'  # Include semua fields
```

**Input (from DB):**
```python
Studio(id=1, nama='Studio A', lokasi='Jakarta', harga_per_jam=150000)
```

**Output (JSON):**
```json
{
    "id": 1,
    "nama": "Studio A",
    "lokasi": "Jakarta",
    "harga_per_jam": 150000,
    "kapasitas": 5
}
```

**Advanced Serializer dengan Derived Field:**
```python
class JadwalSerializer(serializers.ModelSerializer):
    # Tambahan field yang diambil dari relasi (studio.nama)
    nama_studio = serializers.ReadOnlyField(source='studio.nama')
    
    class Meta:
        model = Jadwal
        fields = ['id', 'studio', 'nama_studio', 'jam_mulai', 'jam_selesai', 'is_tersedia']
```

**Input (from DB):**
```python
Jadwal(
    id=1, 
    studio=Studio(id=1, nama='Studio A'),  # Related object
    jam_mulai='2026-01-29 10:00',
    is_tersedia=True
)
```

**Output (JSON):**
```json
{
    "id": 1,
    "studio": 1,
    "nama_studio": "Studio A",  ← Derived dari studio.nama
    "jam_mulai": "2026-01-29T10:00:00Z",
    "jam_selesai": "2026-01-29T12:00:00Z",
    "is_tersedia": true
}
```

**Key Insight:**
> Frontend tidak perlu extra query untuk nama studio. Serializer sudah "flatten" relasi untuk convenience.

---

#### **3. ViewSets (API Endpoints)**

**File**: `studios/views.py`

```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

class StudioViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Studio CRUD
    
    Automatically generates:
    - GET    /api/studios/         (list all)
    - POST   /api/studios/         (create)
    - GET    /api/studios/{id}/    (retrieve)
    - PUT    /api/studios/{id}/    (update)
    - DELETE /api/studios/{id}/    (delete)
    """
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer
    permission_classes = [IsAuthenticated]  # ← Require JWT token
```

**What ViewSet Does:**
- 🔄 Automatic CRUD operations
- 🔐 Permission checking (IsAuthenticated)
- 📊 Pagination & Filtering built-in
- 🚀 Less code = fewer bugs

---

#### **4. URL Configuration**

**File**: `config/urls.py`

```python
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'studios', StudioViewSet)
router.register(r'jadwal', JadwalViewSet)
router.register(r'booking', BookingViewSet)
# ... dll

urlpatterns = [
    path('api/', include(router.urls)),
]
```

**Generated URLs:**
```
GET    /api/studios/          → list studios
POST   /api/studios/          → create studio
GET    /api/studios/1/        → get studio #1
PUT    /api/studios/1/        → update studio #1
DELETE /api/studios/1/        → delete studio #1

GET    /api/jadwal/           → list jadwal
GET    /api/jadwal/1/         → get jadwal #1
... (sama pattern)
```

---

### 3.4 Alur Complete: Booking Feature

**Scenario**: Pemusik membuat booking

#### **Frontend Code Flow**

```javascript
// 1. User klik "Booking Sekarang"
async function submitBooking(e) {
    e.preventDefault();
    
    const pemusikId = document.getElementById('selectPemusik').value;  // 1
    const jadwalId = document.getElementById('selectJadwal').value;    // 1
    
    // 2. Prepare request body
    const bookingData = {
        jadwal: jadwalId,
        pemusik: pemusikId
    };
    
    // 3. Send POST request to backend
    const res = await fetch(`${API_BASE}booking/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('token')}`  // ← JWT Auth
        },
        body: JSON.stringify(bookingData)
    });
    
    // 4. Handle response
    if (res.ok) {
        alert('✅ Booking Berhasil!');
        location.href = 'dashboard.html';
    }
}
```

**Network Timeline:**
```
Frontend                        Backend
   │
   ├─ POST /api/booking/       ──────→  BookingViewSet.create()
   │  Headers: Authorization           │ ├─ Validate token
   │  Body: {jadwal: 1, pemusik: 1}    │ ├─ Check permission
   │                                   │ ├─ Create Booking instance
   │                                   │ ├─ Save to DB
   │  ←────────────────────────────────┤ └─ Serialize response
   │  Response: 201 Created            │
   │  {id: 1, jadwal: 1, pemusik: 1,   │
   │   status: 'pending', ...}         │
   │
   └─ Show success message
```

---

#### **Backend Code Flow**

```python
# views.py
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    
    def create(self, request, *args, **kwargs):
        # 1. Serializer validate data
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        # Raises: ValidationError jika jadwal or pemusik invalid
        
        # 2. Save to database (via serializer.save())
        self.perform_create(serializer)
        
        # 3. Return response with HTTP 201
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
```

**Database Transaction:**
```sql
INSERT INTO studios_booking (jadwal_id, pemusik_id, tanggal_booking, status)
VALUES (1, 1, '2026-01-29 10:00:00', 'pending');

-- Automatic: created id=1
COMMIT;
```

---

### 3.5 Implementasi Arsitektur Decoupled

#### **How Decoupling Works**

**API Contract (The Bridge)**
```
Frontend & Backend only communicate via REST API
No direct function calls, no shared classes
Just HTTP + JSON
```

**Frontend knows:**
- ✅ API Base URL: `http://127.0.0.1:8000/api/`
- ✅ Endpoints: `/studios/`, `/jadwal/`, `/booking/`
- ✅ JSON format
- ✅ HTTP status codes

**Backend knows:**
- ✅ Nothing about Frontend technology (HTML/JS/React doesn't matter)
- ✅ Only serves JSON data

**Benefits in Practice:**

```javascript
// Frontend can be ANYTHING as long as it speaks HTTP + JSON

// Current: Vanilla HTML/CSS/JS
<form onsubmit="submitBooking()">...

// Future: React.js
const handleBooking = async (pemusikId, jadwalId) => { ... }

// Future: Mobile App (Android/iOS)
const booking = await api.post('/booking/', { jadwal, pemusik });

// Future: Desktop App (Electron)
fetch('http://api.tonespace.com/api/booking/', options)

// All work the same backend!
```

---

#### **Deployment Independence**

```
Current Setup:
Backend:  http://127.0.0.1:8000/     (Local Django)
Frontend: http://localhost:8001/      (Local Python HTTP server)

Production Setup (Possible):
Backend:  https://api.tonespace.com   (AWS EC2 + Gunicorn)
Frontend: https://tonespace.com       (Vercel/Netlify + CDN)

User hits Frontend → Load from CDN (fast!)
Frontend calls API → Go to AWS backend (secure!)
```

---

### 3.6 Security Implementation

#### **1. JWT Authentication**

```python
# settings.py
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}
```

**Flow:**
```
1. Frontend login: POST /api/login/ { username, password }
2. Backend validate & return: { access: "eyJ...", refresh: "eyJ..." }
3. Frontend save token to localStorage
4. Frontend attach token to every request:
   Authorization: Bearer eyJ...
5. Backend decode token, verify signature, check expiration
6. If valid → process request, if invalid → return 401
```

**Token Lifecycle:**
```
Access Token:  60 minutes (short-lived, for API calls)
Refresh Token: 7 days     (long-lived, for getting new access token)

When access expired:
POST /api/token/refresh/ { refresh: "..." }
→ Return new access token
→ Continue using API
```

---

#### **2. CORS Security**

```python
# settings.py - Development
CORS_ALLOW_ALL_ORIGINS = True

# settings.py - Production
CORS_ALLOWED_ORIGINS = [
    "https://tonespace.com",
    "https://www.tonespace.com",
]
```

**Purpose**: Control which domains can access your API

---

#### **3. Permission Classes**

```python
class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    # ↑ Only logged-in users can access
```

**Other Permission Examples:**
```python
from rest_framework.permissions import (
    IsAuthenticated,      # Must login
    IsAdminUser,         # Must be admin
    AllowAny,            # Anyone (for login endpoint)
)
```

---

## 🎯 BAGIAN 4: KEY POINTS UNTUK PRESENTASI

### Jangan Lupa Tekankan:

1. **Problem-Solution Approach**
   - ❌ Problem: Booking manual via WhatsApp
   - ✅ Solution: Sistem booking digital terintegrasi database

2. **Architecture Superiority**
   - Decoupled vs Monolithic
   - Why Frontend-Backend separate is better
   - Real-world analogy: "Seperti franchise business, HQ(Backend) terpisah dari outlets(Frontend)"

3. **Technology Stack Justification**
   - Why Django? → Mature, secure, fast development
   - Why JWT? → Stateless, scalable, mobile-friendly
   - Why Vanilla JS? → No dependencies, easy to maintain

4. **Data Flow Clarity**
   - Show complete request-response cycle
   - Explain serializer role (convert model → JSON)
   - Point out derived fields (nama_studio) solving the "undefined" problem

5. **Security**
   - Mention JWT token + expiration
   - CORS protection
   - Permission checking

6. **Scalability**
   - Decoupled = independent scaling
   - Frontend dapat load balanced terpisah
   - Backend dapat auto-scale dengan traffic

---

## 📝 Slide Structure Suggestion

### Slide 1: Title
```
TONE SPACE
Studio Booking Management System
Built with Django REST Framework + Vanilla JS
```

### Slide 2: Problem & Solution
```
❌ Before: Manual booking via WhatsApp/Phone
✅ After: Digital booking system with database tracking
```

### Slide 3: Features Overview
```
[Diagram: Admin Panel, Studio List, Jadwal, Booking, Payment]
```

### Slide 4: Architecture Diagram
```
TONESPACE_FRONTEND          TONESPACE
(HTML/CSS/JS)              (Django Backend)
       │                         │
       └──── REST API ────────────┘
              (JSON)
       
Database (SQLite3)
```

### Slide 5: Tech Stack
```
Backend:   Django 6.0.1, DRF 3.16.1, JWT, SQLite3
Frontend:  HTML5, CSS3, Vanilla JavaScript
Deploy:    Independent deployment possible
```

### Slide 6-8: Live Demo
- Admin Panel showing data
- Frontend booking flow
- Database verification

### Slide 9: Technical Deep Dive
- Models explanation
- Serializer role
- ViewSet CRUD
- Request-response flow

### Slide 10: Decoupled Architecture Benefits
- Scalability
- Independent deployment
- Technology flexibility
- Security isolation

### Slide 11: Closing
```
✅ Monolithic ❌ vs ✅ Decoupled ✅
✅ Frontend independent ✅
✅ Ready for production ✅
✅ Extensible for mobile app ✅
```

---

## 🚀 Presentasi Checklist

- [ ] Test both servers running (Django + Frontend)
- [ ] Test login works
- [ ] Test booking flow end-to-end
- [ ] Check admin panel has sample data
- [ ] Clear browser cache (Ctrl+Shift+Del)
- [ ] Have backup screenshots if live demo fails
- [ ] Prepare explanation for "undefined" problem & solution
- [ ] Know the architecture justification by heart
- [ ] Prepare for question: "Why not use React?"
- [ ] Prepare for question: "How to scale this?"

---

**Good luck with your presentation! 🎉**
