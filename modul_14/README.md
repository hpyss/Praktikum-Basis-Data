# Modul 14: Optimisasi Query, Transaksi, dan Evaluasi Jenis Basis Data

**Mata Kuliah:** Praktik Basis Data (`RPL24108`)  
**Sistem Proyek:** Sistem Informasi Manajemen Pemeliharaan Aset Kampus (**SIMPAK**)  
**DBMS Utama:** MySQL 8.4.3 (InnoDB)  
**DBMS Tambahan (Modul 13):** Key-Value Store (Redis 7.2+)  
**Kelompok 5 (Kelas 1B D4 TRPL — Politeknik Negeri Madiun):**
1. **Anisa Latifatul Rohma** (NIM: 264311035)
2. **Muhammad Amirul Hafidz** (NIM: 264311048)
3. **Sakhiya Azam Khoirunni'am** (NIM: 264311058)

---

## Ringkasan Hasil Praktikum

1. **Optimisasi Query (`db_simpak` — 503 `aset`, 5.004 `laporan_perbaikan`):**
   - Menghilangkan `SELECT *` dan menambahkan *composite covering index* `idx_laporan_status_tgl_aset (status_perbaikan, tanggal_lapor, id_aset)`.
   - `EXPLAIN`: `type` berubah dari `ALL` (`rows = 5004`, `Using where; Using filesort`) menjadi `ref` (`rows = 123`, `Backward index scan; Using index`).
   - `EXPLAIN ANALYZE`: Estimasi *cost* turun dari `1130` menjadi `58.1` (~94,9%), waktu eksekusi turun dari `3.54..3.97 ms` menjadi `0.081..0.656 ms` (~6× lebih cepat).
2. **Pengujian Transaksi ACID (`InnoDB`):**
   - Berhasil menguji skenario `COMMIT`, `ROLLBACK`, transaksi multi-operasi (`laporan_perbaikan` + `aset`), dan *error handling* (`ERROR 1452` *Foreign Key violation* diikuti `ROLLBACK`).
3. **Evaluasi Trade-Off DBMS Tambahan:**
   - Menganalisis pembagian tanggung jawab antara **MySQL** (*Source of Truth* untuk data relasional & ACID) dan **Redis** (*Cache & Session Layer* berlatensi sub-milidetik dengan TTL) dari implementasi Modul 13.

---

## Struktur Direktori

```text
modul_14/
├── mysql/
│   ├── query/
│   │   ├── query-before.sql
│   │   └── query-after.sql
│   ├── index/
│   │   └── index-optimization.sql
│   └── transaction/
│       └── transaction-test.sql
├── evidence/
│   ├── explain-before/
│   │   ├── explain_before.txt
│   │   └── 01_explain_before.png
│   ├── explain-after/
│   │   ├── explain_after.txt
│   │   └── 02_explain_after.png
│   └── transaction/
│       ├── transaction_output.txt
│       └── 03_transaction_test.png
├── analysis/
│   └── performance-and-tradeoff.md
├── 264311048_Muhammad Amirul Hafidz_Modul 14.docx
└── README.md
```
