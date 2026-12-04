-- ============================================================================
-- Modul 14: Pengujian Transaksi Database (START TRANSACTION, COMMIT, ROLLBACK)
-- Database: db_simpak (Engine: InnoDB)
-- Kelompok 5 (Kelas 1B D4 TRPL - Politeknik Negeri Madiun)
-- ============================================================================

USE db_simpak;

-- Pastikan tabel menggunakan engine InnoDB
SELECT TABLE_NAME, ENGINE
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = 'db_simpak'
  AND TABLE_NAME IN ('aset', 'laporan_perbaikan');

-- Kondisi Awal Data Uji (id_aset = 1001, id_perbaikan = 1001)
SELECT id_aset, nama_aset, total_akumulasi_biaya FROM aset WHERE id_aset = 1001;
SELECT id_perbaikan, id_aset, status_perbaikan FROM laporan_perbaikan WHERE id_perbaikan = 1001;

-- ----------------------------------------------------------------------------
-- SKENARIO 1: Transaksi Berhasil (UPDATE + COMMIT)
-- ----------------------------------------------------------------------------
START TRANSACTION;

UPDATE aset
SET total_akumulasi_biaya = total_akumulasi_biaya + 250000.00
WHERE id_aset = 1001;

SELECT id_aset, total_akumulasi_biaya AS biaya_dalam_transaksi_1
FROM aset WHERE id_aset = 1001;

COMMIT;

-- Verifikasi setelah COMMIT (perubahan tersimpan permanen)
SELECT id_aset, total_akumulasi_biaya AS biaya_setelah_commit_1
FROM aset WHERE id_aset = 1001;

-- ----------------------------------------------------------------------------
-- SKENARIO 2: Transaksi Dibatalkan (UPDATE + ROLLBACK)
-- ----------------------------------------------------------------------------
START TRANSACTION;

UPDATE aset
SET total_akumulasi_biaya = 99999999.00
WHERE id_aset = 1001;

SELECT id_aset, total_akumulasi_biaya AS biaya_sebelum_rollback
FROM aset WHERE id_aset = 1001;

ROLLBACK;

-- Verifikasi setelah ROLLBACK (data kembali ke kondisi sebelum transaksi)
SELECT id_aset, total_akumulasi_biaya AS biaya_setelah_rollback
FROM aset WHERE id_aset = 1001;

-- ----------------------------------------------------------------------------
-- SKENARIO 3: Transaksi dengan Beberapa Operasi (Multi-Operation + COMMIT)
-- ----------------------------------------------------------------------------
START TRANSACTION;

UPDATE laporan_perbaikan
SET status_perbaikan = 'Selesai'
WHERE id_perbaikan = 1001;

UPDATE aset
SET total_akumulasi_biaya = total_akumulasi_biaya + 150000.00
WHERE id_aset = 1001;

COMMIT;

-- Verifikasi kedua tabel setelah COMMIT
SELECT id_perbaikan, status_perbaikan AS status_setelah_commit_3
FROM laporan_perbaikan WHERE id_perbaikan = 1001;
SELECT id_aset, total_akumulasi_biaya AS biaya_setelah_commit_3
FROM aset WHERE id_aset = 1001;

-- ----------------------------------------------------------------------------
-- SKENARIO 4: Transaksi dengan Kesalahan (Error Handling + ROLLBACK)
-- Operasi 1 berhasil, Operasi 2 gagal (Foreign Key violation), lalu ROLLBACK
-- ----------------------------------------------------------------------------
START TRANSACTION;

UPDATE aset
SET total_akumulasi_biaya = total_akumulasi_biaya + 500000.00
WHERE id_aset = 1001;

-- Operasi gagal sengaja: id_aset = 999999 tidak ada di tabel aset
INSERT INTO laporan_perbaikan (id_perbaikan, id_aset, tanggal_lapor, status_perbaikan)
VALUES (99999, 999999, '2026-12-05', 'Diproses');

-- Karena terjadi error sebelum COMMIT, batalkan seluruh transaksi
ROLLBACK;

-- Verifikasi: penambahan 500000.00 pada operasi 1 ikut dibatalkan (Atomicity)
SELECT id_aset, total_akumulasi_biaya AS biaya_akhir_setelah_error_rollback
FROM aset WHERE id_aset = 1001;
