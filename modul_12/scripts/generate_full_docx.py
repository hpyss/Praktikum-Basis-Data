import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx_helpers import (
    format_academic_table, add_academic_heading, add_body_p, add_code_block
)

doc = docx.Document()

# Setup Page Margins: 1 inch (2.54 cm) all sides
for s in doc.sections:
    s.top_margin = Inches(1.0)
    s.bottom_margin = Inches(1.0)
    s.left_margin = Inches(1.0)
    s.right_margin = Inches(1.0)

# TITLE
p_title = doc.add_paragraph()
p_title.paragraph_format.space_before = Pt(0)
p_title.paragraph_format.space_after = Pt(2)
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r1 = p_title.add_run("LEMBAR KERJA PRAKTIKUM BASIS DATA")
r1.font.name = "Times New Roman"
r1.font.size = Pt(14)
r1.font.bold = True
r1.font.color.rgb = RGBColor(0, 0, 0)

p_sub = doc.add_paragraph()
p_sub.paragraph_format.space_before = Pt(0)
p_sub.paragraph_format.space_after = Pt(12)
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p_sub.add_run("MODUL 12: KONSEP PEMROSESAN QUERY BASIS DATA\nPARADIGMA DBMS TARGET: KEY-VALUE STORE (REDIS)")
r2.font.name = "Times New Roman"
r2.font.size = Pt(12)
r2.font.bold = True
r2.font.color.rgb = RGBColor(0, 0, 0)

# IDENTITAS
add_academic_heading(doc, "IDENTITAS MAHASISWA & KELOMPOK", 2)
tbl_identitas = doc.add_table(rows=7, cols=3)
identitas_data = [
    ("Mata Kuliah", ":", "Praktik Basis Data (Integrasi PjBL RKPL)"),
    ("Kelompok", ":", "Kelompok 5 (Kelas 1B D4 Teknik Rekayasa Perangkat Lunak)"),
    ("Anggota 1", ":", "Anisa Latifatul Rohma (NIM: 264311035)"),
    ("Anggota 2", ":", "Muhammad Amirul Hafidz (NIM: 264311048)"),
    ("Anggota 3", ":", "Sakhiya Azam Khoirunni'am (NIM: 264311058)"),
    ("Sistem PjBL", ":", "Sistem Informasi Manajemen Pemeliharaan Aset Kampus (SIMPAK)"),
    ("DBMS Target", ":", "Key-Value Store (Redis 7.2+)")
]
for r_idx, row in enumerate(tbl_identitas.rows):
    row.cells[0].paragraphs[0].add_run(identitas_data[r_idx][0])
    row.cells[1].paragraphs[0].add_run(identitas_data[r_idx][1])
    row.cells[2].paragraphs[0].add_run(identitas_data[r_idx][2])
format_academic_table(tbl_identitas, col_widths=[Inches(1.8), Inches(0.3), Inches(4.4)])

# =====================================================================
# BAGIAN I: PRE-TEST
# =====================================================================
add_academic_heading(doc, "BAGIAN I: SOAL PRE-TEST (12.2)", 1)

# Pre-test 1
add_academic_heading(doc, "1. Operasi Seleksi (σ), Proyeksi (π), dan Fungsi Query Tree (Bobot: 30)", 2)
add_body_p(doc, 
    "Perbedaan mendasar antara operasi seleksi (σ) dan proyeksi (π) dalam aljabar relasional "
    "serta fungsi representasi Query Tree diuraikan sebagai berikut:",
    bold_prefix="Jawaban:")

add_body_p(doc, 
    " Operasi unari yang berfungsi menyaring baris (tupel) dari sebuah relasi "
    "berdasarkan predikat atau kondisi logika tertentu (kondisi boolean). Operasi ini ekuivalen "
    "dengan klausa WHERE pada SQL. Seleksi memfilter relasi secara horizontal; kardinalitas baris "
    "hasil dapat berkurang atau sama dengan relasi asal, namun derajat kolomnya tetap utuh.",
    bold_prefix="a. Operasi Seleksi (σ):")

add_body_p(doc, 
    " Operasi unari yang berfungsi memilih atribut (kolom) spesifik yang dibutuhkan "
    "dari sebuah relasi serta membuang kolom lainnya. Operasi ini ekuivalen dengan klausa SELECT kolom "
    "pada SQL. Proyeksi memfilter relasi secara vertikal. Pada aljabar relasional murni, proyeksi "
    "secara otomatis mengeliminasi duplikasi tupel (duplicate elimination) sehingga hanya menyimpan nilai unik.",
    bold_prefix="b. Operasi Proyeksi (π):")

add_body_p(doc, 
    " Query Tree adalah struktur pohon biner berakar (rooted tree) yang menggambarkan "
    "urutan evaluasi logis dari sebuah ekspresi aljabar relasional secara bertingkat dari bawah ke atas "
    "(bottom-up). Simpul daun (leaf nodes) merepresentasikan relasi atau tabel sumber data fisik, "
    "simpul internal (internal nodes) merepresentasikan operator relasional (seperti σ, π, dan ⋈), "
    "dan simpul akar (root node) merepresentasikan operasi final yang menghasilkan output query. "
    "Fungsi krusial Query Tree adalah menjadi sarana bagi query optimizer untuk melakukan transformasi "
    "heuristik (seperti selection pushdown) guna memperkecil ukuran relasi antara sebelum operator berat dijalankan.",
    bold_prefix="c. Fungsi Query Tree:")

# Pre-test 2
add_academic_heading(doc, "2. Tahapan Konseptual Pemrosesan Query & Pengaruh Urutan Operasi (Bobot: 30)", 2)
add_body_p(doc, 
    "Tahapan pemrosesan kueri pada mesin basis data dan pengaruh urutan operasi terhadap query cost:",
    bold_prefix="Jawaban:")

add_body_p(doc, 
    "Ketika query dikirimkan ke DBMS, pemrosesan berjalan melalui 6 tahapan konseptual:\n"
    "1. Parsing dan Validasi: Memeriksa sintaksis SQL, memverifikasi keberadaan tabel dan atribut pada skema katalog, serta memvalidasi hak akses (privileges) pengguna.\n"
    "2. Translasi: Menerjemahkan pernyataan query deklaratif menjadi representasi internal berupa ekspresi aljabar relasional dan Query Tree kanonikal.\n"
    "3. Optimisasi: Mengevaluasi alternatif rencana eksekusi menggunakan aturan heuristik dan model biaya (Cost-Based Optimizer) dengan statistik katalog.\n"
    "4. Pemilihan Rencana Eksekusi: Memilih rencana eksekusi paling optimal (Execution Plan) yang memetakan operator logika ke algoritma fisik (misal Hash Join, Index Scan).\n"
    "5. Eksekusi: Engine penyimpanan (storage engine) mengeksekusi rencana fisik untuk membaca halaman data, menyaring, dan memproses perhitungan.\n"
    "6. Pengembalian Hasil: Memformat dataset akhir dan mengirimkannya kembali ke aplikasi klien.",
    bold_prefix="a. Enam Tahapan Pemrosesan Query:")

add_body_p(doc, 
    "Setiap operator relasional menghasilkan relasi antara (intermediate result). "
    "Jika operator penggabungan (Join / Cartesian Product) dieksekusi sebelum penyaringan, sistem harus "
    "memproses seluruh kombinasi baris dari tabel-tabel mentah yang berukuran besar, membutuhkan banyak "
    "alokasi buffer memory dan memicu lonjakan page I/O disk. Sebaliknya, jika operasi seleksi (σ) dilakukan "
    "lebih awal (early filtering / pushdown), data disaring terlebih dahulu menjadi volume kecil sebelum digabungkan, "
    "sehingga beban komputasi CPU, konsumsi RAM, dan pembacaan blok media penyimpanan berkurang secara drastis.",
    bold_prefix="b. Pengaruh Urutan Operasi terhadap Query Cost:")

# Pre-test 3
add_academic_heading(doc, "3. Prinsip Least Privilege, Peran GRANT dan REVOKE / Redis ACL (Bobot: 40)", 2)
add_body_p(doc, 
    "Penerapan prinsip keamanan basis data least privilege dan perbandingannya pada Redis ACL:",
    bold_prefix="Jawaban:")

add_body_p(doc, 
    "Prinsip Least Privilege adalah konsep keamanan informasi di mana setiap entitas "
    "(pengguna, role, aplikasi, atau proses sistem) hanya diberikan hak akses paling minimal yang mutlak "
    "dibutuhkan untuk melaksanakan fungsi tugas resminya, dan tidak lebih. Entitas tidak diizinkan memiliki akses "
    "ke tabel, kolom, atau perintah di luar tanggung jawabnya.",
    bold_prefix="a. Definisi Prinsip Least Privilege:")

add_body_p(doc, 
    "Pada RDBMS konvensional, GRANT digunakan untuk memberikan hak spesifik (misal SELECT saja) "
    "pada objek tertentu kepada akun pelaporan, sedangkan REVOKE digunakan untuk mencabut izin tersebut jika terjadi "
    "mutasi peran atau anomali. Pada DBMS target kelompok (Key-Value Store / Redis 6.0+), prinsip ini diterapkan "
    "melalui Access Control List (ACL). Melalui perintah ACL SETUSER, administrator dapat membatasi akses secara granular "
    "berdasarkan nama perintah (misalnya hanya mengizinkan +zrangebyscore +hgetall dan melarang -del -flushdb) serta "
    "membatasi pola kunci yang boleh diakses (~route:* ~trip:*). Hal ini menjamin integritas data tetap terlindungi "
    "meskipun kredensial pengguna pelaporan mengalami kebocoran.",
    bold_prefix="b. Peran GRANT, REVOKE, dan Redis ACL:")

# =====================================================================
# BAGIAN II: LEMBAR KERJA PRAKTIKUM (POST-TEST)
# =====================================================================
add_academic_heading(doc, "BAGIAN II: LEMBAR KERJA PRAKTIKUM (POST-TEST 12.5)", 1)

# SOAL 1
add_academic_heading(doc, "1. Migrasi Data Latihan, Aljabar Relasional, Query Tree & Eksekusi Redis (Bobot: 25)", 2)
add_body_p(doc, 
    "Berdasarkan kasus fiktif Sistem Pemantauan Layanan Transportasi, kebutuhan informasi yang diminta adalah: "
    "Menampilkan daftar perjalanan (trip_id, started_at, dan route_name) khusus untuk rute tertentu "
    "(route_id = 12) sejak tanggal 1 November 2026.")

add_body_p(doc, 
    "Ekspresi Aljabar Relasional Logis:", bold_prefix="a. Aljabar Relasional: ")
add_code_block(doc, "π trip_id, started_at, route_name ( σ route_id=12 ∧ started_at >= '2026-11-01' ( TRIPS ⋈ ROUTES ) )")

add_body_p(doc, 
    "Berikut adalah diagram representasi Query Tree (Monokrom) yang membandingkan Pohon Standar "
    "dengan Pohon Teroptimisasi (Selection Pushdown):", bold_prefix="b. Diagram Query Tree: ")

# Insert Image
img_path = os.path.abspath("praktikum/praktik-basis-data/db_simpak/modul_12/diagram/query_tree.png")
if os.path.exists(img_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    doc.add_picture(img_path, width=Inches(6.2))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    r_cap = p_cap.add_run("Gambar 1. Perbandingan Query Tree Rencana 1 (Standar) dan Rencana 2 (Pushdown)")
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True

add_body_p(doc, 
    "Pada model Key-Value Store (Redis), relasi tidak disimpan dalam bentuk tabel dua dimensi. "
    "Transformasi skema data dilakukan sebagai berikut:\n"
    "1. Entitas ROUTES disimpan sebagai Hash dengan kunci route:<route_id>.\n"
    "2. Entitas TRIPS disimpan sebagai Hash dengan kunci trip:<trip_id>.\n"
    "3. Pemetaan Relasi dan Filter Tanggal diwujudkan melalui Secondary Index menggunakan Sorted Set "
    "dengan kunci route:<route_id>:trips, di mana Score adalah nilai Unix Timestamp dari started_at dan Member adalah trip_id.",
    bold_prefix="c. Transformasi Data Relasional ke Redis Key-Value Store:")

add_body_p(doc, "Skrip Migrasi Data Latihan (01_migrasi_data_latihan.redis):", bold_prefix="d. ")
code_migrasi = """HSET route:12 route_name "Koridor Pusat–Terminal"
HSET route:15 route_name "Koridor Kampus–Stasiun"
HSET route:18 route_name "Koridor Pasar–Kota"

HSET trip:T001 route_id 12 started_at "2026-11-02 07:10" status "completed"
HSET trip:T002 route_id 15 started_at "2026-11-02 07:25" status "completed"
HSET trip:T003 route_id 12 started_at "2026-11-03 08:05" status "delayed"
HSET trip:T004 route_id 18 started_at "2026-10-29 06:50" status "completed"
HSET trip:T005 route_id 12 started_at "2026-11-05 17:20" status "completed"
HSET trip:T006 route_id 15 started_at "2026-11-06 09:15" status "cancelled"

-- Indeks Sekunder Sorted Set (Score = Unix Timestamp, Batas 1 Nov 2026 = 1793491200)
ZADD route:12:trips 1793603400 "T001" 1793693100 "T003" 1793899200 "T005"
ZADD route:15:trips 1793604300 "T002" 1793956500 "T006"
ZADD route:18:trips 1793256600 "T004" """
add_code_block(doc, code_migrasi)

add_body_p(doc, "Skrip Eksekusi Kueri Pemrosesan pada Redis (02_query_transportasi.redis):", bold_prefix="e. ")
code_query = """-- Langkah 1: Saring trip_id rute 12 sejak 1 Nov 2026 (Kompleksitas: O(log(N) + M))
ZRANGEBYSCORE route:12:trips 1793491200 +inf

-- Langkah 2: Ambil Nama Rute Master (Kompleksitas: O(1))
HGET route:12 route_name

-- Langkah 3: Ambil Atribut Detail Perjalanan (Point Lookup O(1))
HMGET trip:T001 started_at status
HMGET trip:T003 started_at status
HMGET trip:T005 started_at status"""
add_code_block(doc, code_query)

add_body_p(doc, "Hasil Eksekusi Kueri pada DBMS Target (Redis):", bold_prefix="f. ")
tbl_hasil = doc.add_table(rows=4, cols=4)
hasil_data = [
    ("trip_id", "started_at", "route_name", "Status Eksekusi"),
    ("T001", "2026-11-02 07:10", "Koridor Pusat–Terminal", "Lolos Filter (Score: 1793603400 >= 1793491200)"),
    ("T003", "2026-11-03 08:05", "Koridor Pusat–Terminal", "Lolos Filter (Score: 1793693100 >= 1793491200)"),
    ("T005", "2026-11-05 17:20", "Koridor Pusat–Terminal", "Lolos Filter (Score: 1793899200 >= 1793491200)")
]
for r_idx, row in enumerate(tbl_hasil.rows):
    for c_idx, cell in enumerate(row.cells):
        cell.paragraphs[0].add_run(hasil_data[r_idx][c_idx])
format_academic_table(tbl_hasil, col_widths=[Inches(1.0), Inches(1.8), Inches(1.9), Inches(1.8)])

add_body_p(doc, 
    "Perjalanan T004 tidak muncul karena berada pada rute 18 dan dimulai pada 29 Oktober 2026. "
    "Perjalanan T002 dan T006 tidak muncul karena beroperasi pada rute 15.", italic=True)

# SOAL 2
add_academic_heading(doc, "2. Analisis Urutan Operasi, Estimasi Cost & Execution Plan (Bobot: 30)", 2)
add_body_p(doc, 
    "Perbandingan rencana eksekusi dan estimasi sumber daya disajikan secara rinci sebagai berikut:",
    bold_prefix="Jawaban:")

add_body_p(doc, "Tabel Perbandingan Rencana Eksekusi (Rencana 1 vs Rencana 2):", bold_prefix="a. ")
tbl_rencana = doc.add_table(rows=6, cols=3)
rencana_data = [
    ("Parameter Komparasi", "Rencana 1: Join / Scan Dahulu", "Rencana 2: Filter Dahulu (Pushdown)"),
    ("Urutan Operasi", "1. TRIPS ⋈ ROUTES\n2. σ route_id=12 ∧ started_at>=...\n3. π atribut", "1. σ route_id=12 ∧ started_at>=... pada TRIPS\n2. ⋈ ROUTES\n3. π atribut"),
    ("Kesetaraan Hasil Akhir", "Setara (Ekuivalen secara semantik)", "Setara (Ekuivalen secara semantik)"),
    ("Ukuran Hasil Antara (Data Latihan: 6 Trips, 3 Routes)", "6 tupel hasil penggabungan awal sebelum disaring menjadi 3 tupel akhir.", "Hanya 3 tupel (T001, T003, T005) sebelum digabungkan dengan master rute."),
    ("Ukuran Hasil Antara (Simulasi: 20.000 Trips, 100 Routes)", "20.000 baris intermediate join membebani buffer cache sebelum disaring.", "Hanya 1.000 baris (5%) yang diteruskan ke operator penggabungan."),
    ("Efisiensi Sumber Daya", "Rendah: memproses data tidak relevan dalam volume masif.", "Sangat Tinggi: meminimalisasi alokasi memori dan siklus CPU.")
]
for r_idx, row in enumerate(tbl_rencana.rows):
    for c_idx, cell in enumerate(row.cells):
        cell.paragraphs[0].add_run(rencana_data[r_idx][c_idx])
format_academic_table(tbl_rencana, col_widths=[Inches(1.8), Inches(2.4), Inches(2.4)])

add_body_p(doc, 
    "Mendorong seleksi lebih awal (early filtering / selection pushdown) secara drastis mengurangi "
    "volume data antara (intermediate relations) yang harus dialokasikan pada memori RAM, sehingga operasi penggabungan "
    "hanya memproses subset data yang relevan. Namun, seleksi lebih awal tidak selalu menjamin query lebih cepat jika: "
    "(1) Nilai selektivitas filter sangat buruk (misal 99% data lolos), di mana evaluasi filter justru menambah overhead; "
    "(2) Predikat filter membutuhkan kalkulasi fungsi matematis atau string yang boros komputasi CPU; "
    "(3) Indeks penggabungan master-detail sudah sangat optimal sehingga scanning tabel relasi detail di awal menjadi mubazir.",
    bold_prefix="b. Analisis Pengurangan Pekerjaan & Keterbatasan Early Filtering:")

add_body_p(doc, "Perhitungan Estimasi Query Cost (Berdasarkan Parameter Simulasi):", bold_prefix="c. ")
add_body_p(doc, 
    "• Parameter: TRIPS = 20.000 tupel (400 page), ROUTES = 100 tupel (5 page), Selektivitas s = 5% (0,05), Buffer = 10 page.\n"
    "• Estimasi Item TRIPS Lolos Seleksi: s × N_TRIPS = 0,05 × 20.000 = 1.000 tupel.\n"
    "• Estimasi Page Read Sederhana (Full Scan): \n"
    "  - Pembacaan Full Scan TRIPS = 400 page I/O.\n"
    "  - Pembacaan Full Scan ROUTES = 5 page I/O.\n"
    "  - Total Page Read Sederhana = 400 + 5 = 405 page I/O.\n"
    "• Komparasi dengan Eksekusi pada Redis (In-Memory Key-Value):\n"
    "  Pada Redis, seluruh struktur data berada di RAM sehingga disk page read = 0. "
    "  Pencarian menggunakan Sorted Set memanfaatkan struktur data Skip List dengan kompleksitas O(log(N) + M), "
    "  di mana N = 20.000 dan M = 1.000. Sistem hanya membutuhkan log2(20.000) ≈ 14 komparasi awal ditambah 1.000 pointer step, "
    "  kemudian dilanjutkan point lookup Hash O(1) untuk masing-masing trip dan rute. Latensi eksekusi berada pada kisaran sub-milidetik (0,03–0,1 ms).\n"
    "• Biaya Tambahan & Keterbatasan Estimasi: Jika Redis dioperasikan dalam mode Cluster (terdistribusi), "
    "  terdapat biaya tambahan berupa network hop latency antar-shard/node karena kunci trip:Txxx dan route:xx dapat berada pada slot hash yang berbeda. "
    "  Keterbatasan estimasi page I/O adalah mengabaikan efek caching memori, efisiensi CPU hardware, dan latensi jaringan soket TCP.")

add_body_p(doc, "Inspeksi Execution Plan / Metrik Performa pada Redis Target:", bold_prefix="d. ")
code_inspect = """-- 1. Inspeksi Jejak Konsumsi Memori Fisik (Ukuran Byte Kunci)
127.0.0.1:6379> MEMORY USAGE route:12:trips
(integer) 168
127.0.0.1:6379> MEMORY USAGE trip:T001
(integer) 112

-- 2. Pemeriksaan Log Kueri Lambat (Slowlog)
127.0.0.1:6379> SLOWLOG GET 5
(empty array)  --> Menunjukkan semua perintah dieksekusi di bawah ambang batas (sub-milidetik)

-- 3. Inspeksi Kardinalitas Indeks Sekunder
127.0.0.1:6379> ZCARD route:12:trips
(integer) 3"""
add_code_block(doc, code_inspect)

# SOAL 3
add_academic_heading(doc, "3. Implementasi Kontrol Akses (DCL / Redis ACL) & Analisis (Bobot: 25)", 2)
add_body_p(doc, 
    "Penerapan prinsip Least Privilege diimplementasikan menggunakan modul Redis ACL (Access Control List):",
    bold_prefix="Jawaban:")

add_body_p(doc, "Skrip Konfigurasi dan Pengujian DCL (03_pengujian_dcl.redis):", bold_prefix="a. ")
code_dcl = """-- Konfigurasi Pengguna Baru oleh Administrator
ACL SETUSER report_user on >KunciAmanReport123! ~route:* ~trip:* +zrangebyscore +hgetall +hget +hmget +ping -del -flushdb -flushall

-- Login sebagai report_user
AUTH report_user KunciAmanReport123!

-- 1. Uji Operasi Baca (Diizinkan)
ZRANGEBYSCORE route:12:trips 1793491200 +inf
HGET route:12 route_name

-- 2. Uji Operasi Hapus (Ditolak)
DEL trip:T001
--> Respon Server: (error) NOPERM this user has no permissions to run the 'del' command

-- 3. Pencabutan Izin Baca (REVOKE) oleh Administrator
AUTH default PasswordAdmin123!
ACL SETUSER report_user -zrangebyscore -hgetall -hget -hmget

-- 4. Uji Kembali Pasca Revoke
AUTH report_user KunciAmanReport123!
ZRANGEBYSCORE route:12:trips 1793491200 +inf
--> Respon Server: (error) NOPERM this user has no permissions to run the 'zrangebyscore' command"""
add_code_block(doc, code_dcl)

add_body_p(doc, "Tabel Bukti Pengujian Kontrol Akses pada report_user:", bold_prefix="b. ")
tbl_dcl = doc.add_table(rows=5, cols=4)
dcl_data = [
    ("Pengujian", "Hak yang Diberikan", "Hasil yang Diharapkan", "Hasil Aktual / Bukti Respon"),
    ("Operasi baca pada objek diizinkan", "Read-only (+zrangebyscore, +hget)", "Berhasil", "STATUS: SUKSES (Mengembalikan data rute dan trip)"),
    ("Operasi hapus (DEL) tanpa izin", "Tidak diberikan (-del)", "Ditolak (Access Denied)", "(error) NOPERM this user has no permissions to run the 'del' command"),
    ("Operasi baca setelah REVOKE", "Izin dicabut (-zrangebyscore)", "Tidak lagi diizinkan", "(error) NOPERM this user has no permissions to run the 'zrangebyscore' command"),
    ("Pemeriksaan status hak akses", "Inspeksi konfigurasi", "Hak sesuai konfigurasi", "STATUS: on, keys: ~route:* ~trip:*, commands terisolasi rapi")
]
for r_idx, row in enumerate(tbl_dcl.rows):
    for c_idx, cell in enumerate(row.cells):
        cell.paragraphs[0].add_run(dcl_data[r_idx][c_idx])
format_academic_table(tbl_dcl, col_widths=[Inches(1.8), Inches(1.5), Inches(1.6), Inches(1.8)])

add_body_p(doc, "Jawaban Pertanyaan Analisis DCL:", bold_prefix="c. ")
add_body_p(doc, 
    "1. Mengapa report_user tidak perlu memiliki hak DELETE?\n"
    "Karena tugas pokok staf pelaporan semata-mata adalah membaca data untuk analisis operasional (konsumsi pasif). "
    "Memberikan hak DELETE tidak memiliki relevansi bisnis, melanggar prinsip pemisahan wewenang, dan berpotensi memicu "
    "penghapusan data bencana (accidental data loss).\n\n"
    "2. Apa risiko memberikan ALL PRIVILEGES / hak admin ke semua akun saat migrasi sistem?\n"
    "Risikonya sangat fatal: peretasan atau injeksi pada salah satu modul aplikasi dapat berujung pada penguasaan total server basis data. "
    "Pengguna atau aplikasi dapat tanpa sengaja menjalankan perintah destruktif (seperti FLUSHALL atau DROP TABLE), "
    "menghilangkan jejak audit akun, dan melanggar standar regulasi privasi data.\n\n"
    "3. Apa perbedaan fungsi perintah GRANT dan REVOKE?\n"
    "Perintah GRANT berfungsi untuk menganugerahkan atau menambahkan wewenang/hak istimewa akses tertentu kepada suatu subjek pengguna, "
    "sedangkan perintah REVOKE berfungsi untuk menarik, membatalkan, atau mencabut kembali wewenang yang telah diberikan sebelumnya.\n\n"
    "4. Mengapa hak akses harus diuji menggunakan akun bersangkutan bukan administrator?\n"
    "Akun administrator memiliki hak superuser tak terbatas (bypass permission) sehingga seluruh instruksi selalu berhasil dieksekusi. "
    "Pengujian isolasi keamanan, validasi restriksi perintah, dan penolakan error NOPERM hanya dapat dibuktikan secara otentik "
    "apabila sesi koneksi login menggunakan kredensial akun pengguna target yang sedang diuji.")

# SOAL 4
add_academic_heading(doc, "4. Cetak Biru Migrasi Fitur PjBL SIMPAK ke Redis, Refleksi & Git (Bobot: 20)", 2)
add_body_p(doc, 
    "Rancangan cetak biru migrasi satu fitur utama proyek PjBL Sistem Informasi Manajemen Pemeliharaan Aset Kampus (SIMPAK) "
    "dari skema relasional MySQL menuju DBMS target Key-Value Store (Redis):",
    bold_prefix="Jawaban:")

add_body_p(doc, "Tabel Rancangan Migrasi Proyek PjBL SIMPAK:", bold_prefix="a. ")
tbl_pjbl = doc.add_table(rows=11, cols=2)
pjbl_data = [
    ("Komponen", "Rancangan Migrasi Proyek Kelompok 5"),
    ("Nama proyek & bidang penerapan", "Sistem Informasi Manajemen Pemeliharaan Aset Kampus (SIMPAK) - Bidang Pengelolaan Sarana Prasarana Kampus."),
    ("DBMS lama vs DBMS target migrasi", "MySQL / MariaDB (Relasional)  ==>  Redis 7.2+ (In-Memory Key-Value Store)."),
    ("Kebutuhan informasi (1 Fitur Utama)", "Pemantauan Riwayat Laporan Perbaikan Aset Aktif per Ruangan Kampus (khusus Lab Komputer 1 / id_ruangan=2) sejak tanggal 1 November 2026."),
    ("Skema lama (Relasional) & atribut terlibat", "Tabel ruangan (id_ruangan, nama_ruangan), aset (id_aset, kode_aset, nama_aset, id_ruangan), dan laporan_perbaikan (id_laporan, nomor_laporan, id_aset, status, tanggal_lapor)."),
    ("Rancangan skema baru pada DBMS target", "1. Hash Master Ruangan: ruangan:<id_ruangan>\n2. Hash Master Aset: aset:<id_aset>\n3. Hash Transaksi: laporan:<id_laporan>\n4. Secondary Index (Sorted Set): ruangan:<id_ruangan>:laporan (Score = Unix Timestamp tanggal_lapor, Member = id_laporan)."),
    ("Ekspresi aljabar relasional", "π nomor_laporan, tanggal_lapor, nama_aset, status ( σ id_ruangan=2 ∧ tanggal_lapor >= '2026-11-01' ( laporan_perbaikan ⋈ aset ⋈ ruangan ) )"),
    ("Query Tree", "Root: π atribut -> Node: ⋈ (Join Hash Lookup) -> Left Branch: σ id_ruangan=2 ∧ tanggal>=... pada ZSET ruangan:2:laporan -> Leaves: Master Aset & Master Ruangan."),
    ("Rancangan kode query pada DBMS target", "1. ZRANGEBYSCORE ruangan:2:laporan 1793491200 +inf\n2. HMGET laporan:L001 nomor_laporan tanggal_lapor status id_aset\n3. HGET aset:101 nama_aset"),
    ("Strategi optimisasi & estimasi cost saat data membesar", "1. Menggunakan Redis Pipelining untuk membaca batch tiket dalam 1 TCP round-trip.\n2. Menerapkan Time-To-Live (EXPIRE) 90 hari pada tiket berstatus 'Selesai' untuk membersihkan cache.\n3. Mengaktifkan konfigurasi maxmemory-policy volatile-lru pada redis.conf."),
    ("Jenis pengguna & rancangan script DCL / ACL", "1. Teknisi (teknisi_user): +hget +hmget +hset +zrangebyscore +zadd -del (Dapat update status).\n2. Pelapor (pelapor_user): +hget +hmget +zrangebyscore -hset -del (Hanya baca).")
]
for r_idx, row in enumerate(tbl_pjbl.rows):
    for c_idx, cell in enumerate(row.cells):
        cell.paragraphs[0].add_run(pjbl_data[r_idx][c_idx])
format_academic_table(tbl_pjbl, col_widths=[Inches(2.2), Inches(4.5)])

add_body_p(doc, "Jawaban Pertanyaan Refleksi Individu (Muhammad Amirul Hafidz - 264311048):", bold_prefix="b. ")
refleksi_teks = [
    ("1. Apa perbedaan seleksi (σ) dan proyeksi (π) dalam aljabar relasional?",
     "Seleksi menyaring baris data secara horizontal berdasarkan kriteria predikat (padanan WHERE), sedangkan proyeksi memilih atribut/kolom secara vertikal yang ingin ditampilkan dan membuang kolom yang tidak diperlukan (padanan SELECT kolom)."),
    ("2. Mengapa sebuah query perlu direpresentasikan sebagai query tree?",
     "Agar DBMS memiliki representasi grafis dan struktural berakar yang memetakan aliran operator logika secara bertahap dari daun ke akar, sehingga modul query optimizer dapat memanipulasi dan menyusun ulang urutan eksekusi demi efisiensi."),
    ("3. Mengapa optimizer sangat mempertimbangkan urutan operasi?",
     "Karena urutan operasi menentukan ukuran hasil antara (intermediate result). Jika operasi seleksi dilakukan lebih awal, jumlah baris yang diproses pada operasi penggabungan (join) menjadi jauh lebih sedikit, menghemat RAM, I/O, dan waktu CPU."),
    ("4. Apa perbedaan estimasi query cost dengan waktu eksekusi aktual?",
     "Estimasi query cost adalah perkiraan teoretis berbasis model statistik jumlah baris dan estimasi page I/O disk yang dihitung oleh optimizer sebelum kueri berjalan, sedangkan waktu eksekusi aktual (wall-clock latency) adalah durasi nyata saat query dieksekusi di perangkat keras, dipengaruhi oleh cache RAM, beban server, dan latensi jaringan."),
    ("5. Mengapa statistik jumlah data dan selektivitas penting bagi optimizer / desain NoSQL?",
     "Bagi optimizer, statistik menentukan algoritma join terbaik (Nested Loop vs Hash Join). Pada desain NoSQL/Redis, pemahaman rasio selektivitas sangat penting untuk memutuskan apakah data perlu dibuatkan secondary index (Sorted Set) atau cukup disimpan secara denormalisasi pada struktur Hash utama."),
    ("6. Apa risiko jika pengguna atau layanan diberi hak akses melebihi tugasnya?",
     "Membuka celah kebocoran privasi data, potensi sabotase atau penghapusan basis data secara tidak sengaja oleh pengguna, serta kerentanan eskalasi hak akses (privilege escalation) jika kredensial aplikasi disusupi peretas."),
    ("7. Bagaimana GRANT dan REVOKE / ACL membantu menerapkan least privilege?",
     "Keduanya memberikan kontrol granular bagi DBA untuk membatasi aksi yang diizinkan (whitelist) pada level perintah dan pola objek spesifik, serta memungkinkan pencabutan izin secara instan saat hak akses tidak lagi diperlukan."),
    ("8. Bagaimana rencana penerapan least privilege pada peran pengguna proyek SIMPAK saat migrasi ke Redis?",
     "Kami membagi akses menjadi tiga tingkatan ACL: (1) Admin Sarpras memiliki wewenang penuh (+@all), (2) Teknisi Lapangan hanya diizinkan membaca data aset dan mengupdate status perbaikan (+hget +hset ~laporan:* -del), dan (3) Civitas/Pelapor hanya memiliki izin baca (+hget +zrangebyscore -hset -del) pada tiket perbaikan milik mereka sendiri.")
]
for tanya, jawab in refleksi_teks:
    add_body_p(doc, tanya, bold_prefix="", italic=True, space_after=1)
    add_body_p(doc, jawab, bold_prefix="Jawaban: ", italic=False, space_after=6)

add_body_p(doc, "Pengelolaan Script dan Struktur Repositori Git Kelompok:", bold_prefix="c. ")
code_git = """praktikum_modul12/
│
├── scripts/
│   ├── 01_migrasi_data_latihan.redis       # Skrip migrasi data master & transaksi transportasi
│   ├── 02_query_transportasi.redis         # Skrip kueri ZRANGEBYSCORE, HGET & inspeksi memori
│   ├── 03_pengujian_dcl.redis              # Skrip konfigurasi ACL, uji baca, DEL & REVOKE
│   └── 04_rancangan_migrasi_pjbl.redis     # Skrip migrasi 1 fitur SIMPAK & ACL pengguna
│
├── diagram/
│   └── query_tree.png                      # Visualisasi diagram Query Tree monokrom
│
├── dokumentasi/
│   └── P12_Kelompok_05_Redis.docx          # Laporan resmi lengkap lembar kerja praktikum
│
└── README.md                               # Petunjuk penggunaan skrip dan eksekusi Redis CLI"""
add_code_block(doc, code_git)

add_body_p(doc, 
    "Seluruh script dan dokumentasi telah diorganisasikan ke dalam repositori Git lokal dan siap didorong (push) "
    "ke repositori bersama kelompok pada branch main tanpa menyertakan kredensial sensitif.", italic=True)

# Simpan dokumen
out_path = os.path.abspath("praktikum/praktik-basis-data/db_simpak/modul_12/dokumentasi/P12_Kelompok_05_Redis.docx")
doc.save(out_path)
print(f"Laporan lengkap Modul 12 berhasil dibuat di: {out_path}")
