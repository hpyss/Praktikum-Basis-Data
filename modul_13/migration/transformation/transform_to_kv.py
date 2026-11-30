"""
Transformation Script (Tahap 2: Relasional JSON -> Struktur Key-Value Redis)
Modul 13: Polyglot Persistence (MySQL -> Key-Value Store / Redis)
Mengubah baris relasional menjadi pasangan Key, Value (String/JSON & Hash), serta TTL.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IN_PATH = os.path.join(BASE_DIR, "migration", "extraction", "extracted_mysql_data.json")
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "transformed_kv_data.json")


def main():
    with open(IN_PATH, "r", encoding="utf-8") as f:
        src = json.load(f)

    kv_strings = []
    kv_hashes = []

    # 1. Transformasi Pengguna Aktif -> Sesi Login (String JSON + TTL 1800 detik)
    for u in src["pengguna_aktif"]:
        key = f"session:pengguna:{u['id_pengguna']}"
        val = {
            "id_pengguna": u["id_pengguna"],
            "nomor_induk": u["nomor_induk"],
            "nama_lengkap": u["nama_lengkap"],
            "peran": u["nama_peran"],
            "status_sesi": "AKTIF",
        }
        kv_strings.append({
            "key": key,
            "value": json.dumps(val, ensure_ascii=False),
            "ttl_seconds": 1800,
            "source_table": "pengguna JOIN peran",
        })

    # 2. Transformasi Aset -> Cache Ringkasan Aset (Redis Hash + TTL 3600 detik)
    for a in src["aset"]:
        key = f"cache:aset:{a['id_aset']}"
        kv_hashes.append({
            "key": key,
            "mapping": {
                "nama_aset": a["nama_aset"],
                "lokasi": a["lokasi"],
                "kondisi": a["kondisi"],
                "total_akumulasi_biaya": f"{a['total_akumulasi_biaya']:.2f}",
            },
            "ttl_seconds": 3600,
            "source_table": "aset",
        })

    # 3. Transformasi Laporan Perbaikan -> Status Tiket Cepat (String + TTL 7200 detik)
    for lp in src["laporan_perbaikan"]:
        key = f"status:perbaikan:{lp['id_perbaikan']}"
        val = {
            "id_aset": lp["id_aset"],
            "nama_aset": lp["nama_aset"],
            "tanggal_lapor": lp["tanggal_lapor"],
            "status_perbaikan": lp["status_perbaikan"],
        }
        kv_strings.append({
            "key": key,
            "value": json.dumps(val, ensure_ascii=False),
            "ttl_seconds": 7200,
            "source_table": "laporan_perbaikan JOIN aset",
        })

    # 4. Konfigurasi Operasional Aplikasi SIMPAK (String permanen / tanpa TTL)
    configs = [
        ("config:simpak:session_ttl_seconds", "1800"),
        ("config:simpak:max_laporan_aktif_per_pelapor", "5"),
        ("config:simpak:maintenance_mode", "false"),
    ]
    for c_key, c_val in configs:
        kv_strings.append({
            "key": c_key,
            "value": c_val,
            "ttl_seconds": None,
            "source_table": "konfigurasi_aplikasi",
        })

    transformed = {
        "target_dbms": "Redis 7.2+ (Key-Value Store)",
        "total_keys": len(kv_strings) + len(kv_hashes),
        "strings": kv_strings,
        "hashes": kv_hashes,
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(transformed, f, indent=2, ensure_ascii=False)

    print("[TRANSFORM] Transformasi ke model Key-Value selesai.")
    print(f" -> String Keys (Session/Status/Config) : {len(kv_strings)} keys")
    print(f" -> Hash Keys (Cache Aset)              : {len(kv_hashes)} keys")
    print(f" -> Total Key Redis                     : {transformed['total_keys']} keys")
    print(f" -> Output                              : {OUT_PATH}")


if __name__ == "__main__":
    main()
