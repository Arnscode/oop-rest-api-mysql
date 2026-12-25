# User Management REST API

**UAS Pemrograman Berorientasi Objek (PBO)**

Aplikasi REST API untuk mengelola data pengguna dan hak akses (*role*) menggunakan Python, FastAPI, SQLAlchemy, dan MySQL.

## 1. Studi Kasus
Proyek ini mengangkat studi kasus **Sistem Manajemen Pengguna dan Hak Akses**. Sistem digunakan untuk mengelola akun pengguna, informasi identitas, role, dan status aktif akun dalam suatu organisasi atau sistem informasi.

Aplikasi menyediakan operasi CRUD (*Create, Read, Update, Delete*) melalui REST API. Client mengakses layanan melalui endpoint HTTP, sedangkan data disimpan di MySQL.

## 2. Tujuan
- Menerapkan konsep OOP menggunakan Python.
- Membuat layanan CRUD berbasis REST API.
- Menghubungkan FastAPI dengan MySQL menggunakan SQLAlchemy.
- Memvalidasi data request dan response.
- Menyimpan password dalam bentuk hash menggunakan bcrypt.

## 3. Teknologi
| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman |
| FastAPI | Framework REST API |
| SQLAlchemy | ORM untuk mengakses database |
| MySQL / MariaDB (XAMPP) | Penyimpanan data |
| Pydantic | Validasi data API |
| bcrypt | Hashing password |
| WSL Ubuntu | Lingkungan menjalankan Python |
| Visual Studio Code | Editor kode |
| Swagger UI | Dokumentasi dan pengujian API |

## 4. Struktur Proyek
```text
oop-rest-api-mysql/
├── hasil pengujian rastapi_swagger/
│   ├── akan bertambah di database.png
│   ├── akan hilang di database.png
│   ├── create-user.png
│   ├── delete-user.png
│   ├── read-user.png
│   ├── swagger-endpoints.png
│   ├── update database.png
│   └── update-user.png
├── models/
│   ├── users/
│   │   ├── crud.py
│   │   ├── models.py
│   │   └── security.py
│   └── __init__.py
├── routers/
│   └── users.py
├── schema/
│   └── users.py
├── db_config.py
├── main.py
├── requirements.txt
├── schema.sql
├── README.md
└── .gitignore
```

Folder `__pycache__` dan file cache Python tidak perlu disertakan.

## 5. Database
Nama database: `auth_db`.

| Tabel | Keterangan |
|---|---|
| `roles` | Daftar role atau hak akses |
| `users` | Data akun pengguna |
| `user_audit_logs` | Catatan aktivitas pengguna |

Struktur tabel dan data awal disediakan pada `schema.sql`.

### Menyiapkan database melalui XAMPP
1. Jalankan MySQL dari XAMPP.
2. Buka `http://localhost/phpmyadmin`.
3. Buat atau pilih database `auth_db`.
4. Pilih menu **Import**.
5. Pilih file `schema.sql`, lalu jalankan import.
6. Pastikan tabel `roles`, `users`, dan `user_audit_logs` tersedia.

> Import `schema.sql` pada database kosong yang sesuai. Jangan mengimpor ulang ke database berisi data penting tanpa membuat cadangan.

## 6. Persiapan Lingkungan
Pembagian lingkungan:
- **Windows + XAMPP:** menjalankan MySQL.
- **WSL Ubuntu:** menjalankan Python dan FastAPI.
- **Visual Studio Code:** mengedit source code.

Masuk ke direktori proyek dari terminal WSL. Contoh:
```bash
cd /mnt/c/oop-rest-api-mysql
```

Aktifkan virtual environment yang sudah tersedia di komputer. Contoh jika menggunakan pyenv:
```bash
pyenv activate user-api-env
```
Nama environment dapat berbeda sesuai konfigurasi komputer.

Pasang dependensi:
```bash
pip install -r requirements.txt
```

## 7. Konfigurasi Database
Buat file `.env` secara lokal di direktori utama proyek. **File `.env` tidak diunggah ke GitHub.**

Contoh format `.env`:
```env
DB_HOST=IP_HOST_WINDOWS_DARI_WSL
DB_PORT=3306
DB_USER=USER_DATABASE
DB_PASSWORD=PASSWORD_DATABASE
DB_NAME=auth_db
```

Sesuaikan host, port, username, dan password dengan konfigurasi MySQL pada komputer masing-masing. Pastikan `db_config.py` membaca environment variable dari `.env` (misalnya menggunakan `python-dotenv`) sebelum membuat koneksi database.

Jangan menuliskan password asli di README, source code, screenshot, atau repository publik.

## 8. Menjalankan Aplikasi
Pastikan MySQL XAMPP berjalan dan konfigurasi database sudah benar. Dari terminal WSL pada direktori proyek, jalankan:
```bash
fastapi run main.py
```

Buka dokumentasi API:
```text
http://localhost:8000/docs
```

`0.0.0.0` pada pesan startup adalah alamat bind server. Untuk membuka aplikasi dari browser komputer yang sama, gunakan `localhost`.

## 9. Endpoint REST API
| HTTP Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/users/` | Menampilkan seluruh pengguna |
| GET | `/users/{kode_user}` | Menampilkan detail pengguna |
| POST | `/users/create-new` | Menambahkan pengguna |
| PATCH | `/users/{kode_user}` | Memperbarui data pengguna |
| DELETE | `/users/{kode_user}` | Menghapus pengguna |

Contoh request Create User:
```json
{
  "email": "pengguna@example.com",
  "username": "pengguna01",
  "password": "Password123!",
  "full_name": "Pengguna Uji",
  "role_id": 2
}
```
`kode_user` dibuat oleh aplikasi. `role_id` harus merujuk pada role yang tersedia di tabel `roles`.

## 10. Pengujian dengan Swagger UI
Pengujian dilakukan melalui Swagger UI, bukan Postman.
1. Jalankan FastAPI.
2. Buka `http://localhost:8000/docs`.
3. Pilih endpoint.
4. Klik **Try it out**.
5. Isi parameter atau request body.
6. Klik **Execute**.
7. Periksa HTTP status code dan response body.
8. Untuk Create, Update, dan Delete, periksa perubahan data melalui phpMyAdmin.

### Ringkasan hasil pengujian
| Operasi | Endpoint | Hasil |
|---|---|---|
| Create | POST `/users/create-new` | 201 Created |
| Read semua | GET `/users/` | 200 OK |
| Read detail | GET `/users/{kode_user}` | 200 OK |
| Update | PATCH `/users/{kode_user}` | 200 OK |
| Delete | DELETE `/users/{kode_user}` | 200 OK |

Bukti pengujian berupa screenshot tersedia di folder `hasil pengujian rastapi_swagger/`.

## 11. Penerapan OOP
- **Class `Users`:** merepresentasikan model data pengguna.
- **Class `UserCRUDService`:** mengelompokkan operasi pengelolaan pengguna dalam method CRUD.
- **Object:** objek pengguna yang dibuat dan dikelola melalui SQLAlchemy.
- **Attribute:** `kode_user`, `username`, `email`, `full_name`, `role_id`, dan `is_active`.
- **Method:** `create_new_user()`, `get_all_users()`, `update_user()`, dan `delete_user()`.

---
