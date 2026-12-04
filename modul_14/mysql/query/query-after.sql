-- ============================================================================
-- Modul 14: Optimisasi Query - Query Setelah Optimisasi
-- Database: db_simpak
-- Kelompok 5 (Kelas 1B D4 TRPL - Politeknik Negeri Madiun)
-- ============================================================================

USE db_simpak;

-- 1. Query JOIN teroptimisasi (proyeksi kolom spesifik + memanfaatkan composite index)
SELECT
    lp.id_perbaikan,
    lp.id_aset,
    a.nama_aset,
    a.lokasi,
    lp.tanggal_lapor,
    lp.status_perbaikan
FROM laporan_perbaikan lp
JOIN aset a ON lp.id_aset = a.id_aset
WHERE lp.status_perbaikan = 'Menunggu Suku Cadang'
ORDER BY lp.tanggal_lapor DESC;

-- 2. Query Agregasi (JOIN + WHERE + GROUP BY) teroptimisasi
SELECT
    a.lokasi,
    COUNT(lp.id_perbaikan) AS total_menunggu_suku_cadang
FROM laporan_perbaikan lp
JOIN aset a ON lp.id_aset = a.id_aset
WHERE lp.status_perbaikan = 'Menunggu Suku Cadang'
GROUP BY a.lokasi
ORDER BY total_menunggu_suku_cadang DESC;
