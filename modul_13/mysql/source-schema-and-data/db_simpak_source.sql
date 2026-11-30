-- ============================================================================
-- SUMBER DATA MYSQL: db_simpak (SIMPAK - Sistem Informasi Manajemen Pemeliharaan Aset Kampus)
-- Modul 13: Polyglot Persistence (Migrasi Parsial MySQL -> Key-Value Store / Redis)
-- Kelompok 5 (Kelas 1B D4 TRPL - Politeknik Negeri Madiun)
-- ============================================================================

CREATE DATABASE IF NOT EXISTS db_simpak;
USE db_simpak;

-- 1. Tabel Peran
CREATE TABLE IF NOT EXISTS peran (
    id_peran INT PRIMARY KEY,
    nama_peran VARCHAR(50) NOT NULL,
    deskripsi VARCHAR(255)
);

INSERT INTO peran (id_peran, nama_peran, deskripsi) VALUES
(1, 'Admin Sarpras', 'Pengelola utama aset dan persetujuan perbaikan'),
(2, 'Teknisi', 'Pelaksana perbaikan dan pemeliharaan aset'),
(3, 'Pelapor', 'Civitas akademika yang melaporkan kerusakan aset');

-- 2. Tabel Pengguna
CREATE TABLE IF NOT EXISTS pengguna (
    id_pengguna INT PRIMARY KEY,
    nomor_induk VARCHAR(30) NOT NULL UNIQUE,
    nama_lengkap VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    kata_sandi VARCHAR(255) NOT NULL,
    nomor_telepon VARCHAR(20),
    id_peran INT NOT NULL,
    status_aktif ENUM('Aktif', 'Nonaktif') NOT NULL DEFAULT 'Aktif',
    CONSTRAINT fk_pengguna_peran FOREIGN KEY (id_peran) REFERENCES peran(id_peran)
);

INSERT INTO pengguna (id_pengguna, nomor_induk, nama_lengkap, email, kata_sandi, nomor_telepon, id_peran, status_aktif) VALUES
(10, '198901012015041001', 'Budi Santoso, S.T.', 'budi.sarpras@pnm.ac.id', '$2y$10$hash_rahasia_10', '081234567801', 1, 'Aktif'),
(21, '199205142019031002', 'Andi Wijaya', 'andi.teknisi@pnm.ac.id', '$2y$10$hash_rahasia_21', '081234567802', 2, 'Aktif'),
(35, '264311035', 'Anisa Latifatul Rohma', 'anisa.264311035@pnm.ac.id', '$2y$10$hash_rahasia_35', '081234567803', 3, 'Aktif'),
(48, '264311048', 'Muhammad Amirul Hafidz', 'hafidz.264311048@pnm.ac.id', '$2y$10$hash_rahasia_48', '081234567804', 1, 'Aktif'),
(58, '264311058', 'Sakhiya Azam Khoirunniam', 'azam.264311058@pnm.ac.id', '$2y$10$hash_rahasia_58', '081234567805', 2, 'Aktif');

-- 3. Tabel Aset
CREATE TABLE IF NOT EXISTS aset (
    id_aset INT PRIMARY KEY,
    nama_aset VARCHAR(100) NOT NULL,
    lokasi VARCHAR(100) NOT NULL,
    kondisi ENUM('Baik', 'Rusak Ringan', 'Rusak Berat') DEFAULT 'Baik',
    total_akumulasi_biaya DECIMAL(15,2) DEFAULT 0.00
);

INSERT INTO aset (id_aset, nama_aset, lokasi, kondisi, total_akumulasi_biaya) VALUES
(1, 'AC Split 2 PK Lab Komputer 1', 'Gedung TI Lt. 2', 'Baik', 1700000.00),
(2, 'Proyektor Epson EB-X400 R. Teori A', 'Gedung Utama Lt. 1', 'Rusak Ringan', 850000.00),
(3, 'PC Workstation Multimedia', 'Lab Desain Lt. 3', 'Baik', 750000.00),
(4, 'Switch Core Cisco Catalyst 24-Port', 'Ruang Server Lt. 1', 'Rusak Berat', 0.00);

-- 4. Tabel Laporan Perbaikan
CREATE TABLE IF NOT EXISTS laporan_perbaikan (
    id_perbaikan INT PRIMARY KEY,
    id_aset INT NOT NULL,
    id_pelapor INT NOT NULL,
    tanggal_lapor DATE NOT NULL,
    status_perbaikan VARCHAR(30) DEFAULT 'Diproses',
    CONSTRAINT fk_laporan_aset FOREIGN KEY (id_aset) REFERENCES aset(id_aset),
    CONSTRAINT fk_laporan_pelapor FOREIGN KEY (id_pelapor) REFERENCES pengguna(id_pengguna)
);

INSERT INTO laporan_perbaikan (id_perbaikan, id_aset, id_pelapor, tanggal_lapor, status_perbaikan) VALUES
(101, 1, 35, '2026-08-10', 'Selesai'),
(102, 1, 35, '2026-10-15', 'Selesai'),
(103, 2, 48, '2026-09-05', 'Dalam Perbaikan'),
(104, 3, 58, '2026-10-20', 'Selesai'),
(105, 4, 35, '2026-11-25', 'Menunggu Suku Cadang');
