"""
Pengujian Workload Utama Key-Value Store & Validasi Migrasi
Modul 13: Aktivitas 4 & 5 - Akses Cepat Berbasis Key & Validasi Data Sumber
"""

import json
import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(BASE_DIR, "target-dbms"))

from redis_engine import get_redis_client

EXTRACT_PATH = os.path.join(BASE_DIR, "migration", "extraction", "extracted_mysql_data.json")


def main():
    r, mode = get_redis_client()
    with open(EXTRACT_PATH, "r", encoding="utf-8") as f:
        src = json.load(f)

    print("=" * 72)
    print(f"PENGUJIAN WORKLOAD KEY-VALUE & VALIDASI MIGRASI ({mode})")
    print("=" * 72)

    # Workload 1: Validasi Sesi Login O(1) via Key
    t0 = time.perf_counter()
    sesi_48 = r.get("session:pengguna:48")
    t1 = time.perf_counter()
    print("\n[WORKLOAD 1] Validasi Sesi Pengguna (GET session:pengguna:48)")
    print(f" -> Hasil : {sesi_48}")
    print(f" -> TTL   : {r.ttl('session:pengguna:48')} detik")
    print(f" -> Waktu : {(t1 - t0) * 1000:.4f} ms")

    # Workload 2: Pembacaan Cache Dashboard Aset (HGETALL & HGET)
    t0 = time.perf_counter()
    aset_1 = r.hgetall("cache:aset:1")
    t1 = time.perf_counter()
    print("\n[WORKLOAD 2] Cache Ringkasan Aset (HGETALL cache:aset:1)")
    print(f" -> Hasil : {aset_1}")
    print(f" -> TTL   : {r.ttl('cache:aset:1')} detik")
    print(f" -> Waktu : {(t1 - t0) * 1000:.4f} ms")

    # Workload 3: Cek Status Perbaikan Cepat
    t0 = time.perf_counter()
    status_103 = r.get("status:perbaikan:103")
    t1 = time.perf_counter()
    print("\n[WORKLOAD 3] Cek Status Tiket Perbaikan (GET status:perbaikan:103)")
    print(f" -> Hasil : {status_103}")
    print(f" -> Waktu : {(t1 - t0) * 1000:.4f} ms")

    # Workload 4: Pembacaan Konfigurasi Aplikasi
    max_lap = r.get("config:simpak:max_laporan_aktif_per_pelapor")
    maint = r.get("config:simpak:maintenance_mode")
    print("\n[WORKLOAD 4] Konfigurasi Operasional SIMPAK")
    print(f" -> max_laporan_aktif_per_pelapor : {max_lap}")
    print(f" -> maintenance_mode              : {maint}")

    # Validasi Kesesuaian Data Sumber MySQL vs Target Redis
    print("\n[VALIDASI] Perbandingan Jumlah & Nilai Data Sumber vs Target")
    ok_users = sum(1 for u in src["pengguna_aktif"] if r.get(f"session:pengguna:{u['id_pengguna']}") is not None)
    ok_aset = sum(1 for a in src["aset"] if r.hget(f"cache:aset:{a['id_aset']}", "nama_aset") == a["nama_aset"])
    ok_lap = sum(1 for l in src["laporan_perbaikan"] if r.get(f"status:perbaikan:{l['id_perbaikan']}") is not None)

    print(f" -> Pengguna aktif (MySQL {len(src['pengguna_aktif'])} vs Redis {ok_users})   : {'VALID' if ok_users == len(src['pengguna_aktif']) else 'MISMATCH'}")
    print(f" -> Cache aset     (MySQL {len(src['aset'])} vs Redis {ok_aset})   : {'VALID' if ok_aset == len(src['aset']) else 'MISMATCH'}")
    print(f" -> Status laporan (MySQL {len(src['laporan_perbaikan'])} vs Redis {ok_lap})   : {'VALID' if ok_lap == len(src['laporan_perbaikan']) else 'MISMATCH'}")
    print(f" -> Total Keys aktif di Redis                   : {r.dbsize()} keys")


if __name__ == "__main__":
    main()
