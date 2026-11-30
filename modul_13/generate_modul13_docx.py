"""
Generator Laporan Resmi Modul 13 (Lembar Kerja Praktikum)
Mengikuti standar formal akademik GEMINI.md:
- Font Times New Roman, teks hitam pekat (#000000)
- Tabel tanpa shading (plain/transparent background), border hitam single, header bold
- Diagram & bukti eksekusi monochrome (hitam putih)
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODUL12_SCRIPTS = os.path.join(os.path.dirname(BASE_DIR), "modul_12", "scripts")
sys.path.insert(0, MODUL12_SCRIPTS)

from docx_helpers import format_academic_table, add_academic_heading, add_body_p

OUT_DOCX = os.path.join(BASE_DIR, "264311048_Muhammad Amirul Hafidz_modul 13.docx")
EVIDENCE_DIR = os.path.join(BASE_DIR, "evidence", "screenshots")


def fill_table(doc, headers, rows, col_widths):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for c_idx, h in enumerate(headers):
        tbl.rows[0].cells[c_idx].paragraphs[0].add_run(h)
    for r_idx, row_data in enumerate(rows, start=1):
        for c_idx, val in enumerate(row_data):
            tbl.rows[r_idx].cells[c_idx].paragraphs[0].add_run(str(val))
    format_academic_table(tbl, col_widths=col_widths)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)
    return tbl


def add_image_if_exists(doc, filename, caption, width_in=6.2):
    path = os.path.join(EVIDENCE_DIR, filename)
    if os.path.exists(path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.add_run().add_picture(path, width=Inches(width_in))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(8)
        r = p_cap.add_run(caption)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.italic = True
        r.font.color.rgb = RGBColor(0, 0, 0)


def main():
    doc = docx.Document()
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    # Judul Dokumen
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r1 = p_title.add_run("LEMBAR KERJA PRAKTIKUM BASIS DATA")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(14)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(0, 0, 0)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(12)
    r2 = p_sub.add_run("MODUL 13: IMPLEMENTASI POLYGLOT PERSISTENCE (MYSQL KE KEY-VALUE STORE / REDIS)")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    r2.font.bold = True
    r2.font.color.rgb = RGBColor(0, 0, 0)

    # A. Identitas Kelompok
    add_academic_heading(doc, "A. Identitas Kelompok", 2)
    fill_table(
        doc,
        ["Komponen", "Keterangan"],
        [
            ("Nama Kelompok", "Kelompok 5 (Kelas 1B D4 Teknologi Rekayasa Perangkat Lunak)"),
            ("Anggota Kelompok", "1. Anisa Latifatul Rohma (264311035)\n2. Muhammad Amirul Hafidz (264311048)\n3. Sakhiya Azam Khoirunni'am (264311058)"),
            ("Nama Proyek", "Sistem Informasi Manajemen Pemeliharaan Aset Kampus (SIMPAK)"),
            ("DBMS Sumber", "MySQL 8.4 (Basis Data db_simpak)"),
            ("DBMS Tujuan", "Redis 7.2+ (dieksekusi melalui LocalRedisStore & kompatibel Live Redis)"),
            ("Kategori DBMS", "Key-Value Store"),
            ("Versi DBMS", "Redis 7.2+ (Protokol Key-Value String & Hash dengan dukungan TTL)"),
            ("Bagian Proyek yang Dipilih", "1. Sesi login pengguna aktif (session:pengguna:<id>)\n2. Cache ringkasan aset dashboard (cache:aset:<id>)\n3. Status tiket perbaikan cepat (status:perbaikan:<id>)\n4. Konfigurasi operasional aplikasi (config:simpak:*)"),
        ],
        [Inches(2.2), Inches(4.3)],
    )

    # B. Analisis Migrasi & Lembar Keputusan
    add_academic_heading(doc, "B. Analisis Migrasi & Lembar Keputusan", 2)
    fill_table(
        doc,
        ["Komponen", "Keterangan"],
        [
            ("Permasalahan atau Kebutuhan", "Validasi sesi pengguna, pembacaan ringkasan aset pada halaman dashboard, pengecekan status tiket perbaikan, dan pembacaan konfigurasi aplikasi sering diakses berulang kali (high-frequency read). Jika seluruh permintaan baca langsung membebani MySQL melalui JOIN berulang, latensi meningkat dan beban query pada tabel utama menjadi tinggi."),
            ("Workload yang Ditargetkan", "Pembacaan cepat berbasis kunci unik (key-based lookup) dengan kompleksitas O(1), disertai mekanisme kedaluwarsa otomatis (TTL) untuk data sementara seperti sesi login dan cache."),
            ("Data yang Akan Dimigrasikan", "1. Data pengguna aktif & perannya (5 baris) -> session:pengguna:<id>\n2. Ringkasan data aset (4 baris) -> cache:aset:<id>\n3. Status terkini laporan perbaikan (5 baris) -> status:perbaikan:<id>\n4. Parameter konfigurasi aplikasi (3 entri) -> config:simpak:*"),
            ("Alasan Pemilihan DBMS", "Key-Value Store (Redis) dirancang khusus untuk penyimpanan pasangan key-value di memori dengan akses sangat cepat berdasarkan key serta dukungan native Time-To-Live (TTL) untuk sesi dan cache."),
            ("Keunggulan yang Ingin Dimanfaatkan", "Akses baca/tulis berbasis key dalam hitungan sub-milidetik, penghapusan otomatis data kedaluwarsa via EXPIRE/TTL, serta pengurangan beban query berulang pada MySQL."),
            ("Trade-off atau Keterbatasan", "Redis tidak mendukung JOIN antar-entitas, query relasional kompleks, ataupun integritas referensial (Foreign Key). Selain itu, penyimpanan berbasis RAM memiliki biaya memori lebih tinggi dan tidak cocok dijadikan satu-satunya penyimpanan permanen untuk data audit keuangan."),
            ("Data yang Tetap Berada di MySQL", "Seluruh data master permanen (pengguna termasuk kata_sandi, peran, gedung, ruangan, kategori_aset, aset, vendor) dan data transaksional/keuangan (laporan_perbaikan, detail_biaya_perbaikan) tetap berada di MySQL sebagai Source of Truth."),
        ],
        [Inches(2.2), Inches(4.3)],
    )

    add_image_if_exists(
        doc,
        "01_arsitektur_polyglot_simpak.png",
        "Gambar 1. Arsitektur Polyglot Persistence SIMPAK (MySQL dan Redis Key-Value Store)."
    )

    # C. Pemetaan Struktur Data
    add_academic_heading(doc, "C. Pemetaan Struktur Data (MySQL ke Redis)", 2)
    fill_table(
        doc,
        ["Struktur Sumber di MySQL", "Struktur Tujuan di Redis", "Transformasi yang Dilakukan"],
        [
            ("Tabel pengguna JOIN peran (pengguna aktif)", "String JSON: session:pengguna:<id_pengguna>", "Menggabungkan nama_peran ke objek JSON sesi; menetapkan TTL 1800 detik; mengecualikan kata_sandi dan nomor_telepon."),
            ("Tabel aset", "Hash: cache:aset:<id_aset>", "Memetakan kolom nama_aset, lokasi, kondisi, dan total_akumulasi_biaya menjadi field-field dalam Redis Hash dengan TTL 3600 detik."),
            ("Tabel laporan_perbaikan JOIN aset", "String JSON: status:perbaikan:<id_perbaikan>", "Menyimpan ringkasan status perbaikan dan nama aset dalam satu nilai JSON agar dapat dibaca langsung lewat id_perbaikan (TTL 7200 detik)."),
            ("Konfigurasi Aplikasi (konstanta sistem)", "String: config:simpak:<nama_konfigurasi>", "Menyimpan parameter konfigurasi operasional (session_ttl_seconds, max_laporan_aktif_per_pelapor, maintenance_mode) secara permanen tanpa TTL."),
            ("Primary Key / Identifier", "Prefix Namespace + ID (contoh: session:pengguna:48)", "Kolom Primary Key relasional diubah menjadi bagian dari penamaan key unik berpola <domain>:<entitas>:<id>."),
            ("Relationship (Foreign Key)", "Denormalisasi terarah dalam Value (tanpa FK)", "Relasi pengguna->peran dan laporan_perbaikan->aset digabungkan langsung ke dalam JSON value pada saat proses transformasi (ETL)."),
        ],
        [Inches(1.8), Inches(2.0), Inches(2.7)],
    )

    # D. Hasil Migrasi
    add_academic_heading(doc, "D. Hasil Migrasi Data Awal", 2)
    fill_table(
        doc,
        ["Indikator", "Hasil"],
        [
            ("Data Sumber yang Dipilih", "Tabel pengguna (status_aktif='Aktif'), tabel aset, tabel laporan_perbaikan (beserta nama_peran & nama_aset), dan 3 entri konfigurasi aplikasi."),
            ("Jumlah Data Sumber", "14 baris relasional terpilih (5 pengguna aktif, 4 aset, 5 laporan perbaikan) + 3 konfigurasi aplikasi = 17 entri sumber."),
            ("Jumlah Data Berhasil Dimigrasikan", "17 keys Redis berhasil dimuat (13 String keys dan 4 Hash keys). Validasi jumlah dan nilai antara MySQL dan Redis menunjukkan 100% VALID."),
            ("Atribut yang Diubah", "1. id_pengguna / id_aset / id_perbaikan dipindahkan ke dalam nama key.\n2. Relasi id_peran diganti langsung menjadi string nama_peran.\n3. total_akumulasi_biaya diformat menjadi string desimal 2 digit."),
            ("Informasi yang Tidak Dimigrasikan", "Kolom sensitif (kata_sandi, nomor_telepon, email) pada tabel pengguna serta detail biaya rinci (detail_biaya_perbaikan) dan data vendor tidak dimigrasikan ke Redis."),
            ("Status Migrasi", "BERHASIL (17/17 keys termuat dan tervalidasi melalui skrip extract_mysql.py, transform_to_kv.py, dan load_to_redis.py)."),
        ],
        [Inches(2.3), Inches(4.2)],
    )

    add_image_if_exists(
        doc,
        "02_bukti_migrasi_etl.png",
        "Gambar 2. Bukti Eksekusi Pipeline Migrasi Parsial (Extract, Transform, dan Load ke Redis)."
    )

    # E. Pengujian Operasi & Workload
    add_academic_heading(doc, "E. Pengujian Operasi CRUD dan Workload Utama", 2)
    fill_table(
        doc,
        ["Operasi", "Perintah / API Redis", "Hasil Aktual", "Status"],
        [
            ("Create", "SET session:pengguna:99 '<json>' EX 900\nHSET cache:aset:99 nama_aset ... lokasi ...", "Mengembalikan True dan 4 fields added; key tersimpan dengan TTL 900 detik.", "Berhasil"),
            ("Read", "GET session:pengguna:99\nTTL session:pengguna:99\nHGETALL cache:aset:99", "Mengembalikan string JSON sesi pengguna 99, sisa TTL 899 detik, dan seluruh 4 field Hash aset 99.", "Berhasil"),
            ("Update", "HSET cache:aset:99 kondisi 'Rusak Ringan' total_akumulasi_biaya '250000.00'\nEXPIRE session:pengguna:99 1200", "Field kondisi dan total_akumulasi_biaya pada Hash cache:aset:99 terbarui; TTL sesi diperpanjang menjadi 1199 detik.", "Berhasil"),
            ("Delete", "DEL session:pengguna:99 cache:aset:99", "Mengembalikan 2 keys deleted; pembacaan ulang dengan GET mengembalikan None dan HGETALL mengembalikan {}.", "Berhasil"),
            ("Query Workload Utama", "GET session:pengguna:48\nHGETALL cache:aset:1\nGET status:perbaikan:103", "Validasi sesi (0.0125 ms), pembacaan cache aset (0.0073 ms), dan cek status tiket (0.0036 ms) berjalan instan berbasis key.", "Berhasil"),
        ],
        [Inches(1.1), Inches(2.2), Inches(2.4), Inches(0.8)],
    )

    add_image_if_exists(
        doc,
        "03_bukti_crud_dan_workload.png",
        "Gambar 3. Bukti Pengujian Operasi CRUD (Create, Read, Update, Delete) dan Workload Key-Value Store."
    )

    # F. Analisis Trade-Off
    add_academic_heading(doc, "F. Analisis Trade-Off", 2)
    tradeoff_qa = [
        ("1. Mengapa kelompok memilih sebagian data tersebut untuk dimigrasikan?",
         "Karena data sesi login, cache ringkasan aset dashboard, status tiket perbaikan cepat, dan konfigurasi aplikasi memiliki pola akses baca berbasis kunci (key-based lookup) dengan frekuensi tinggi dan sebagian bersifat sementara (memerlukan TTL). Memindahkannya ke Redis mempercepat respons aplikasi tanpa mengubah skema inti."),
        ("2. Keunggulan apa yang diperoleh dengan menggunakan DBMS tujuan (Redis)?",
         "Redis memberikan waktu akses O(1) dalam hitungan sub-milidetik karena bekerja di memori utama (RAM), mendukung struktur Hash untuk menyimpan objek ringkas tanpa serialisasi penuh jika ingin memperbarui satu field saja, serta menyediakan mekanisme EXPIRE/TTL otomatis untuk pembersihan sesi dan cache."),
        ("3. Apa yang menjadi keterbatasan DBMS tujuan dibandingkan MySQL?",
         "Redis tidak mendukung operasi JOIN antarentitas, query pencarian multi-atribut yang kompleks (seperti WHERE ... LIKE atau GROUP BY), serta tidak memiliki Foreign Key untuk menjaga integritas referensial secara otomatis. Selain itu, kapasitas penyimpanan dibatasi oleh ukuran RAM yang lebih mahal dibanding penyimpanan disk pada MySQL."),
        ("4. Mengapa kelompok tidak memigrasikan seluruh database?",
         "Seluruh data master SIMPAK (aset, gedung, ruangan, kategori, vendor) dan transaksi pemeliharaan (laporan_perbaikan, detail_biaya_perbaikan) membutuhkan konsistensi ACID yang ketat, integritas referensial antar-tabel, serta kemampuan agregasi dan pelaporan historis menggunakan SQL. Fitur-fitur tersebut merupakan keunggulan utama MySQL dan tidak efisien jika dipaksakan ke Key-Value Store."),
        ("5. Bagaimana pembagian tanggung jawab antara MySQL dan DBMS tambahan apabila sistem menggunakan keduanya?",
         "MySQL bertindak sebagai Source of Truth yang menyimpan seluruh data master, relasi, dan transaksi biaya pemeliharaan secara permanen. Redis bertindak sebagai lapisan akselerasi (caching & session store) yang menyimpan salinan ringkasan aset, status tiket terkini, sesi login aktif, dan konfigurasi cepat. Setiap perubahan transaksi tetap dicatat ke MySQL terlebih dahulu, lalu cache di Redis diperbarui atau diinvalidasi."),
    ]
    for q, a in tradeoff_qa:
        add_body_p(doc, q, bold_prefix="", space_after=2)
        add_body_p(doc, " " + a, bold_prefix="Jawaban:", space_after=6)

    # G. Pertanyaan Post-Test
    add_academic_heading(doc, "G. Jawaban Pertanyaan Post-Test", 2)
    posttest_qa = [
        ("1. Apa yang dimaksud dengan Polyglot Persistence?",
         "Polyglot Persistence adalah pendekatan arsitektur perangkat lunak yang menggunakan lebih dari satu jenis DBMS dalam satu sistem aplikasi, di mana masing-masing DBMS dipilih sesuai karakteristik data dan pola workload yang paling optimal baginya."),
        ("2. Mengapa tidak semua data perlu dimigrasikan dari MySQL?",
         "Karena setiap DBMS memiliki keunggulan dan keterbatasan masing-masing. Data transaksional yang membutuhkan relasi ketat, integritas Foreign Key, dan transaksi ACID tetap lebih aman dan optimal dikelola di MySQL, sedangkan hanya data dengan workload spesifik (seperti cache atau sesi) yang layak dipindahkan ke DBMS lain."),
        ("3. Apa hubungan antara karakteristik DBMS dengan workload yang dilayani?",
         "Karakteristik struktur data dan mesin penyimpanan DBMS menentukan efisiensi workload tertentu. Misalnya, Key-Value Store (Redis) bekerja di RAM dengan indeks hash sehingga sangat cepat untuk workload pembacaan berbasis key (O(1)), namun tidak efisien untuk workload analitik relasional atau JOIN multi-tabel yang lebih cocok untuk RDBMS seperti MySQL."),
        ("4. Apa risiko apabila sebagian data disimpan pada beberapa DBMS berbeda?",
         "Risiko utamanya meliputi potensi inkonsistensi data (stale cache) antara database utama dan database tambahan, kompleksitas sinkronisasi/ETL, bertambahnya kebutuhan pemeliharaan infrastruktur, serta kebutuhan keahlian tim untuk mengelola lebih dari satu teknologi DBMS."),
        ("5. Jelaskan trade-off yang ditemukan pada DBMS tujuan kelompok (Key-Value Store / Redis).",
         "Redis menawarkan kecepatan akses baca/tulis berbasis key yang sangat tinggi dan manajemen TTL otomatis, tetapi harus mengorbankan kemampuan query relasional (JOIN, filter multi-kolom kompleks), jaminan integritas referensial, serta bergantung pada kapasitas memori (RAM)."),
    ]
    for q, a in posttest_qa:
        add_body_p(doc, q, bold_prefix="", space_after=2)
        add_body_p(doc, " " + a, bold_prefix="Jawaban:", space_after=6)

    doc.save(OUT_DOCX)
    print(f"[DOCX] Laporan Modul 13 berhasil disimpan ke: {OUT_DOCX}")


if __name__ == "__main__":
    main()
