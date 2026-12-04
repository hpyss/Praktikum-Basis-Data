# Analisis Performa Query, Transaksi, dan Trade-Off DBMS (Modul 14)

**Proyek:** Sistem Informasi Manajemen Pemeliharaan Aset Kampus (**SIMPAK**)  
**Kelompok 5 (Kelas 1B D4 TRPL — Politeknik Negeri Madiun):**
- Anisa Latifatul Rohma (264311035)
- Muhammad Amirul Hafidz (264311048)
- Sakhiya Azam Khoirunni'am (264311058)

---

## 1. Analisis Optimisasi Query (`MySQL 8.4`)

Pengujian dilakukan pada database `db_simpak` dengan populasi data uji sebanyak **503 baris** pada tabel `aset` dan **5.004 baris** pada tabel `laporan_perbaikan` (di mana **123 baris** berstatus `'Menunggu Suku Cadang'`).

### Perbandingan Hasil `EXPLAIN` dan `EXPLAIN ANALYZE`

| Indikator | Sebelum Optimisasi (`query-before.sql`) | Sesudah Optimisasi (`query-after.sql` + Index) |
| :--- | :--- | :--- |
| **Query** | `SELECT *` + `JOIN` + `WHERE status_perbaikan = ...` + `ORDER BY tanggal_lapor DESC` | Proyeksi kolom spesifik + `JOIN` + `WHERE status_perbaikan = ...` + `ORDER BY tanggal_lapor DESC` |
| **Access Type (`lp`)** | `ALL` (Full Table Scan) | `ref` (Index Lookup) |
| **Indeks Digunakan** | `NULL` (tidak ada indeks pada `status_perbaikan`) | `idx_laporan_status_tgl_aset` (`status_perbaikan, tanggal_lapor, id_aset`) |
| **Estimasi `rows`** | `5004` (`filtered: 10.00%`) | `123` (`filtered: 100.00%`) |
| **`Extra`** | `Using where; Using filesort` | `Backward index scan; Using index` |
| **Estimasi Cost (`EXPLAIN ANALYZE`)** | `1130` | `58.1` (turun ~94,9%) |
| **Waktu Aktual (`EXPLAIN ANALYZE`)** | `3.54..3.97 ms` | `0.081..0.656 ms` (~6× lebih cepat) |

### Kesimpulan Optimisasi
1. **Penghapusan `SELECT *`**: Menghindari pembacaan kolom yang tidak diperlukan (seperti kolom `spesifikasi` bertipe `JSON` pada tabel `aset`), sehingga mengurangi beban I/O dan transfer memori.
2. **Composite Covering Index (`idx_laporan_status_tgl_aset`)**:
   - Kolom pertama `status_perbaikan` menyaring data langsung ke ~123 baris tanpa *Full Table Scan*.
   - Kolom kedua `tanggal_lapor` sudah terurut di B-Tree sehingga `ORDER BY tanggal_lapor DESC` dieksekusi dengan `Backward index scan` dan menghilangkan `Using filesort`.
   - Kolom ketiga `id_aset` melengkapi kebutuhan `JOIN`, menghasilkan `Using index` (*Covering Index*).
3. **Catatan Trade-Off Indeks**: Penambahan indeks mempercepat pembacaan (`SELECT`), tetapi menambah sedikit beban penyimpanan dan pembaruan indeks saat operasi `INSERT`, `UPDATE`, atau `DELETE`.

---

## 2. Pengujian Transaksi Database (ACID)

Seluruh tabel pada `db_simpak` menggunakan storage engine **InnoDB** yang mendukung transaksi ACID penuh:

| Skenario | Operasi | Perintah | Kondisi Akhir (`id_aset = 1001`) |
| :--- | :--- | :--- | :--- |
| **Transaksi Berhasil** | Menambah `total_akumulasi_biaya` sebesar `250000.00` | `START TRANSACTION; UPDATE ...; COMMIT;` | Tersimpan permanen (`4437763.29` → `4687763.29`). |
| **Transaksi Dibatalkan** | Mengubah biaya menjadi `99999999.00` lalu dibatalkan | `START TRANSACTION; UPDATE ...; ROLLBACK;` | Kembali ke kondisi sebelum transaksi (`4687763.29`). |
| **Beberapa Operasi** | Mengubah status `laporan_perbaikan` (`1001`) menjadi `'Selesai'` + menambah biaya aset `150000.00` | `START TRANSACTION; UPDATE ...; UPDATE ...; COMMIT;` | Kedua tabel berubah secara atomik (`4687763.29` → `4837763.29`). |
| **Transaksi dengan Kesalahan** | Menambah biaya `500000.00` lalu `INSERT` gagal karena *Foreign Key violation* (`ERROR 1452`) | `START TRANSACTION; UPDATE ...; INSERT ... (ERROR); ROLLBACK;` | Penambahan `500000.00` ikut dibatalkan (`4837763.29`), menjaga **Atomicity & Consistency**. |

---

## 3. Evaluasi Trade-Off DBMS Tambahan (MySQL vs Redis dari Modul 13)

Pada Modul 13, kelompok mengimplementasikan pendekatan **Polyglot Persistence** dengan menambahkan **Redis (Key-Value Store)** sebagai DBMS pendamping MySQL.

1. **Workload yang paling sesuai dengan DBMS tambahan (Redis):**
   - Penyimpanan sesi pengguna aktif (`session:pengguna:<id>`) dengan kedaluwarsa otomatis (TTL).
   - *Caching* ringkasan dashboard aset (`cache:aset:<id>`) dan status cepat tiket perbaikan (`status:perbaikan:<id>`).
   - Konfigurasi operasional aplikasi (`config:simpak:*`) yang sering dibaca (*read-heavy*) berbasis *key* tunggal.
2. **Kelebihan Redis dibanding MySQL untuk workload tersebut:**
   - **Latensi sangat rendah (sub-milidetik)** karena data disimpan di memori utama (*in-memory*) dengan kompleksitas akses $O(1)$ berdasarkan *key*.
   - Mendukung fitur **TTL (Time-To-Live)** bawaan untuk kedaluwarsa otomatis sesi dan *cache* tanpa perlu *cron job* pembersihan tabel.
3. **Keterbatasan Redis:**
   - **Kapasitas terbatas RAM** sehingga biaya penyimpanan per GB jauh lebih mahal dibanding penyimpanan disk pada MySQL.
   - Tidak mendukung relasi antar tabel (`FOREIGN KEY`), `JOIN` kompleks, maupun kueri agregasi relasional fleksibel (`GROUP BY`, `HAVING`).
   - Ketahanan data (*durability*) bergantung pada konfigurasi RDB/AOF dan tidak dirancang sebagai *primary relational source of truth*.
4. **Data yang tetap lebih tepat disimpan di MySQL:**
   - Data master dan transaksional inti SIMPAK: `peran`, `pengguna`, `aset`, `laporan_perbaikan`, dan `detail_biaya_perbaikan`.
   - Alasannya karena data tersebut membutuhkan integritas referensial (*Foreign Key*), konsistensi transaksi ACID (`COMMIT`/`ROLLBACK` untuk pencatatan biaya perbaikan), serta kebutuhan pelaporan dan audit jangka panjang.
5. **Pembagian Tanggung Jawab Arsitektur (Polyglot Persistence):**
   - **MySQL** berperan sebagai **Source of Truth** untuk seluruh data transaksional, integritas relasional, dan pelaporan analitik.
   - **Redis** berperan sebagai **High-Speed Access & Cache Layer** untuk sesi login, *cache* ringkasan dashboard, dan status cepat berbasis *key*.
