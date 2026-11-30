# Modul 13: Implementasi Polyglot Persistence (MySQL → Key-Value Store / Redis)

**Mata Kuliah:** Praktik Basis Data (Integrasi PjBL RKPL)  
**Sistem Proyek:** Sistem Informasi Manajemen Pemeliharaan Aset Kampus (**SIMPAK**)  
**DBMS Sumber:** MySQL 8.4  
**DBMS Target:** Key-Value Store (**Redis 7.2+**)  
**Kelompok 5 (Kelas 1B D4 TRPL — Politeknik Negeri Madiun):**
1. **Anisa Latifatul Rohma** (NIM: 264311035)
2. **Muhammad Amirul Hafidz** (NIM: 264311048)
3. **Sakhiya Azam Khoirunni'am** (NIM: 264311058)

---

## Deskripsi Modul
Modul 13 mengimplementasikan pendekatan **Polyglot Persistence** pada proyek PjBL SIMPAK dengan memigrasikan sebagian data yang membutuhkan akses cepat berbasis *key* dari **MySQL** ke **Redis (Key-Value Store)**, sementara data transaksi dan integritas relasional tetap berada di MySQL sebagai *Source of Truth*.

Data yang dimigrasikan ke Redis meliputi:
1. **Sesi Pengguna Aktif** (`session:pengguna:<id>`, *String JSON*, TTL 1800 detik)
2. **Cache Ringkasan Aset Dashboard** (`cache:aset:<id>`, *Hash*, TTL 3600 detik)
3. **Status Tiket Perbaikan Cepat** (`status:perbaikan:<id>`, *String JSON*, TTL 7200 detik)
4. **Konfigurasi Operasional Aplikasi** (`config:simpak:*`, *String*, permanen)

---

## Struktur Direktori
```text
modul_13/
├── mysql/
│   └── source-schema-and-data/
│       └── db_simpak_source.sql
├── migration/
│   ├── extraction/
│   │   ├── extract_mysql.py
│   │   └── extracted_mysql_data.json
│   ├── transformation/
│   │   ├── transform_to_kv.py
│   │   └── transformed_kv_data.json
│   └── loading/
│       └── load_to_redis.py
├── target-dbms/
│   ├── redis_engine.py
│   ├── structure/
│   │   └── kv_schema.redis
│   ├── crud/
│   │   └── test_crud_redis.py
│   └── workload-query/
│       └── test_workload_redis.py
├── evidence/
│   ├── generate_evidence.py
│   └── screenshots/
│       ├── 01_arsitektur_polyglot_simpak.png
│       ├── 02_bukti_migrasi_etl.png
│       └── 03_bukti_crud_dan_workload.png
├── 264311048_Muhammad Amirul Hafidz_modul 13.docx
└── README.md
```

---

## Cara Menjalankan Pipeline & Pengujian
Jalankan perintah berikut dari folder `modul_13`:

```bash
# 1. Extract data terpilih dari sumber SQL MySQL
python migration/extraction/extract_mysql.py

# 2. Transform ke struktur Key-Value Redis
python migration/transformation/transform_to_kv.py

# 3. Load ke Redis (otomatis mendeteksi REDIS_URL / localhost:6379, atau fallback LocalRedisStore)
python migration/loading/load_to_redis.py

# 4. Uji operasi CRUD (SET, HSET, GET, HGETALL, EXPIRE, DEL)
python target-dbms/crud/test_crud_redis.py

# 5. Uji workload utama & validasi kesesuaian data sumber
python target-dbms/workload-query/test_workload_redis.py
```

*(Opsional)* Jika ingin menjalankan pada server Redis live (misalnya Upstash atau Redis lokal/Docker), atur variabel lingkungan `REDIS_URL` sebelum menjalankan `load_to_redis.py`.
