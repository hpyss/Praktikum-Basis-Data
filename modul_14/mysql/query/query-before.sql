-- ============================================================================
-- Modul 14: Optimisasi Query - Query Awal (Sebelum Optimisasi)
-- Database: db_simpak (SIMPAK - Sistem Informasi Manajemen Pemeliharaan Aset Kampus)
-- Kelompok 5 (Kelas 1B D4 TRPL - Politeknik Negeri Madiun)
-- ============================================================================

USE db_simpak;

-- 1. Query JOIN dengan SELECT * dan filter kolom tanpa indeks (status_perbaikan)
SELECT *
FROM laporan_perbaikan lp
JOIN aset a ON lp.id_aset = a.id_aset
WHERE lp.status_perbaikan = 'Menunggu Suku Cadang'
ORDER BY lp.tanggal_lapor DESC;

-- 2. Query Agregasi (JOIN + WHERE + GROUP BY) sebelum optimisasi
SELECT
    a.lokasi,
    COUNT(*) AS total_menunggu_suku_cadang
FROM laporan_perbaikan lp
JOIN aset a ON lp.id_aset = a.id_aset
WHERE lp.status_perbaikan = 'Menunggu Suku Cadang'
GROUP BY a.lokasi
ORDER BY total_menunggu_suku_cadang DESC;
