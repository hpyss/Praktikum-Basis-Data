-- ============================================================================
-- Modul 14: Optimisasi Query - Pembuatan Indeks
-- Database: db_simpak
-- Kelompok 5 (Kelas 1B D4 TRPL - Politeknik Negeri Madiun)
-- ============================================================================

USE db_simpak;

-- Membuat composite index pada tabel laporan_perbaikan
-- Urutan kolom: (status_perbaikan, tanggal_lapor, id_aset)
-- - status_perbaikan: mempercepat filter WHERE (equality predicate)
-- - tanggal_lapor: menghilangkan kebutuhan filesort pada ORDER BY tanggal_lapor DESC
-- - id_aset: mencakup kolom JOIN agar menjadi covering index pada tabel laporan_perbaikan
CREATE INDEX idx_laporan_status_tgl_aset
ON laporan_perbaikan (status_perbaikan, tanggal_lapor, id_aset);

ANALYZE TABLE laporan_perbaikan;
