"""
Extraction Script (Tahap 1: MySQL -> JSON)
Modul 13: Polyglot Persistence (MySQL -> Key-Value Store / Redis)
Mengekstrak data terpilih (pengguna aktif + peran, ringkasan aset, status laporan perbaikan)
dari sumber SQL db_simpak ke format JSON perantara.
"""

import json
import os
import re
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SQL_PATH = os.path.join(BASE_DIR, "mysql", "source-schema-and-data", "db_simpak_source.sql")
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extracted_mysql_data.json")


def load_sql_into_sqlite(sql_path: str) -> sqlite3.Connection:
    """Memuat skema & data MySQL ke SQLite in-memory untuk ekstraksi portabel."""
    with open(sql_path, "r", encoding="utf-8") as f:
        sql_text = f.read()

    # Hapus sintaks spesifik MySQL agar kompatibel dengan SQLite
    cleaned_lines = []
    for line in sql_text.splitlines():
        upper = line.strip().upper()
        if upper.startswith("CREATE DATABASE") or upper.startswith("USE "):
            continue
        line = re.sub(r"ENUM\([^)]+\)", "TEXT", line, flags=re.IGNORECASE)
        line = re.sub(r"DECIMAL\(\d+,\s*\d+\)", "REAL", line, flags=re.IGNORECASE)
        cleaned_lines.append(line)

    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript("\n".join(cleaned_lines))
    return conn


def main():
    conn = load_sql_into_sqlite(SQL_PATH)
    cur = conn.cursor()

    # 1. Ekstrak pengguna aktif beserta nama perannya (mengabaikan kata_sandi & nomor_telepon)
    cur.execute("""
        SELECT p.id_pengguna, p.nomor_induk, p.nama_lengkap, p.email, r.nama_peran, p.status_aktif
        FROM pengguna p
        JOIN peran r ON p.id_peran = r.id_peran
        WHERE p.status_aktif = 'Aktif'
        ORDER BY p.id_pengguna
    """)
    pengguna = [dict(row) for row in cur.fetchall()]

    # 2. Ekstrak ringkasan aset untuk cache dashboard
    cur.execute("""
        SELECT id_aset, nama_aset, lokasi, kondisi, total_akumulasi_biaya
        FROM aset
        ORDER BY id_aset
    """)
    aset = [dict(row) for row in cur.fetchall()]

    # 3. Ekstrak status laporan perbaikan terkini
    cur.execute("""
        SELECT lp.id_perbaikan, lp.id_aset, a.nama_aset, lp.tanggal_lapor, lp.status_perbaikan
        FROM laporan_perbaikan lp
        JOIN aset a ON lp.id_aset = a.id_aset
        ORDER BY lp.id_perbaikan
    """)
    laporan = [dict(row) for row in cur.fetchall()]

    payload = {
        "source_db": "db_simpak (MySQL 8.4)",
        "extracted_counts": {
            "pengguna_aktif": len(pengguna),
            "aset": len(aset),
            "laporan_perbaikan": len(laporan),
        },
        "pengguna_aktif": pengguna,
        "aset": aset,
        "laporan_perbaikan": laporan,
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print("[EXTRACT] Ekstraksi data MySQL selesai.")
    print(f" -> Pengguna aktif    : {len(pengguna)} baris")
    print(f" -> Aset              : {len(aset)} baris")
    print(f" -> Laporan perbaikan : {len(laporan)} baris")
    print(f" -> Output            : {OUT_PATH}")


if __name__ == "__main__":
    main()
