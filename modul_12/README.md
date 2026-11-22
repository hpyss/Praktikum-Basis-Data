# Modul 12: Konsep Pemrosesan Query Basis Data

**Mata Kuliah:** Praktik Basis Data (Integrasi PjBL RKPL)  
**Sistem Proyek:** Sistem Informasi Manajemen Pemeliharaan Aset Kampus (SIMPAK)  
**Paradigma DBMS Target:** Key-Value Store (**Redis 7.2+**)  
**Kelompok 5 (Kelas 1B TRPL):**
1. Anisa Latifatul Rohma (NIM: 264311035)
2. Muhammad Amirul Hafidz (NIM: 264311048)
3. Sakhiya Azam Khoirunni'am (NIM: 264311058)

---

## Deskripsi Modul
Modul 12 berfungsi sebagai jembatan transisi dari model data relasional (SQL) menuju basis data target kelompok (*Key-Value Store / Redis*). Praktikum ini mencakup:
1. Pemodelan logika pemrosesan query menggunakan **Aljabar Relasional** dan **Query Tree**.
2. Migrasi skema dan data latihan studi kasus transportasi fiktif ke struktur Redis (*Hash* dan *Sorted Set*).
3. Analisis urutan operasi dan estimasi *query cost* (*page I/O*, kompleksitas waktu, dan pemanfaatan indeks sekunder).
4. Penerapan kontrol akses keamanan data berbasis prinsip *least privilege* menggunakan fitur **Redis ACL** (`ACL SETUSER`, `ACL GETUSER`, penolakan perintah `DEL`, serta `REVOKE`).
5. Penyusunan rancangan cetak biru (*blueprint*) migrasi 1 fitur utama proyek PjBL SIMPAK ke Redis.

---

## Struktur Berkas dan Direktori

```
modul_12/
│
├── scripts/
│   ├── 01_migrasi_data_latihan.redis       # Skrip migrasi Hash & Sorted Set kasus transportasi
│   ├── 02_query_transportasi.redis         # Skrip eksekusi query ZRANGEBYSCORE & HGET, serta inspeksi memori
│   ├── 03_pengujian_dcl.redis              # Skrip konfigurasi Redis ACL, uji izin baca, penolakan DEL & REVOKE
│   └── 04_rancangan_migrasi_pjbl.redis     # Skrip migrasi 1 fitur pemantauan tiket SIMPAK & ACL pengguna
│
├── diagram/
│   └── query_tree.png                      # Visualisasi Query Tree kasus transportasi (Monochrome B&W)
│
├── dokumentasi/
│   └── P12_Kelompok_05_Redis.docx          # Laporan resmi lengkap lembar kerja praktikum Modul 12
│
└── README.md                               # Berkas petunjuk dan dokumentasi modul
```

---

## Petunjuk Eksekusi Skrip pada Redis CLI

Jalankan perintah-perintah berikut menggunakan `redis-cli`:

1. **Migrasi Data Latihan:**
   ```bash
   cat scripts/01_migrasi_data_latihan.redis | redis-cli
   ```
2. **Eksekusi Kueri Pemrosesan:**
   ```bash
   cat scripts/02_query_transportasi.redis | redis-cli
   ```
3. **Pengujian Kontrol Akses (DCL / ACL):**
   ```bash
   cat scripts/03_pengujian_dcl.redis | redis-cli
   ```
4. **Demonstrasi Migrasi Fitur PjBL SIMPAK:**
   ```bash
   cat scripts/04_rancangan_migrasi_pjbl.redis | redis-cli
   ```

> **Catatan Keamanan:** Seluruh kredensial dan kata sandi dalam skrip repositori ini merupakan *placeholder* contoh akademik dan tidak menggunakan kredensial produksi.
