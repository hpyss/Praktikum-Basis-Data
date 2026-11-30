"""
Pengujian Operasi CRUD pada Key-Value Store (Redis)
Modul 13: Aktivitas 4 - Create, Read, Update, Delete
"""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(BASE_DIR, "target-dbms"))

from redis_engine import get_redis_client


def main():
    r, mode = get_redis_client()
    print("=" * 72)
    print(f"PENGUJIAN OPERASI CRUD REDIS ({mode})")
    print("=" * 72)

    # 1. CREATE
    print("\n[1] CREATE (SET & HSET)")
    session_key = "session:pengguna:99"
    session_val = json.dumps({
        "id_pengguna": 99,
        "nomor_induk": "264311099",
        "nama_lengkap": "Pengguna Uji Coba",
        "peran": "Pelapor",
        "status_sesi": "AKTIF",
    })
    res_set = r.set(session_key, session_val, ex=900)
    res_hset = r.hset("cache:aset:99", mapping={
        "nama_aset": "Printer LaserJet Lab 2",
        "lokasi": "Lab Komputer 2",
        "kondisi": "Baik",
        "total_akumulasi_biaya": "0.00",
    })
    r.expire("cache:aset:99", 1800)
    print(f" -> SET {session_key} EX 900       : {res_set}")
    print(f" -> HSET cache:aset:99 (4 fields)     : {res_hset} fields added")

    # 2. READ
    print("\n[2] READ (GET, HGET, HGETALL, TTL)")
    got_session = r.get(session_key)
    got_aset = r.hgetall("cache:aset:99")
    got_ttl = r.ttl(session_key)
    print(f" -> GET {session_key}              : {got_session}")
    print(f" -> TTL {session_key}              : {got_ttl} detik")
    print(f" -> HGETALL cache:aset:99             : {got_aset}")

    # 3. UPDATE
    print("\n[3] UPDATE (HSET overwrite field & EXPIRE)")
    r.hset("cache:aset:99", mapping={"kondisi": "Rusak Ringan", "total_akumulasi_biaya": "250000.00"})
    r.expire(session_key, 1200)
    updated_aset = r.hgetall("cache:aset:99")
    updated_ttl = r.ttl(session_key)
    print(f" -> HGETALL cache:aset:99 (sesudah)   : {updated_aset}")
    print(f" -> TTL {session_key} (diperbarui) : {updated_ttl} detik")

    # 4. DELETE
    print("\n[4] DELETE (DEL)")
    del_count = r.delete(session_key, "cache:aset:99")
    after_get = r.get(session_key)
    after_hget = r.hgetall("cache:aset:99")
    print(f" -> DEL {session_key} cache:aset:99 : {del_count} keys deleted")
    print(f" -> GET {session_key} (pasca DEL)  : {after_get}")
    print(f" -> HGETALL cache:aset:99 (pasca DEL) : {after_hget}")


if __name__ == "__main__":
    main()
