"""
Simulasi Eksekusi Logika Key-Value Store (Redis) untuk Modul 12
Praktik Basis Data - Kelompok 5 (SIMPAK)
Mendukung eksekusi mandiri tanpa memerlukan server eksternal,
memvalidasi struktur Hash, Sorted Set (ZADD, ZRANGEBYSCORE), dan Redis ACL.
"""

import time
from datetime import datetime

class RedisSimulator:
    def __init__(self):
        self.hashes = {}
        self.zsets = {}
        self.users = {}
        self.current_user = 'default'
        
        # Inisialisasi default user
        self.users['default'] = {
            'enabled': True,
            'passwords': ['admin123'],
            'commands': ['*'],
            'keys': ['*']
        }

    def hset(self, key, mapping):
        self._check_permission('hset', key)
        if key not in self.hashes:
            self.hashes[key] = {}
        for f, v in mapping.items():
            self.hashes[key][f] = str(v)
        return len(mapping)

    def hget(self, key, field):
        self._check_permission('hget', key)
        if key in self.hashes:
            return self.hashes[key].get(field, None)
        return None

    def hmget(self, key, *fields):
        self._check_permission('hmget', key)
        if key in self.hashes:
            return [self.hashes[key].get(f, None) for f in fields]
        return [None for _ in fields]

    def hgetall(self, key):
        self._check_permission('hgetall', key)
        return self.hashes.get(key, {})

    def zadd(self, key, mapping):
        self._check_permission('zadd', key)
        if key not in self.zsets:
            self.zsets[key] = {}
        for member, score in mapping.items():
            self.zsets[key][member] = float(score)
        return len(mapping)

    def zrangebyscore(self, key, min_score, max_score):
        self._check_permission('zrangebyscore', key)
        if key not in self.zsets:
            return []
        items = [(member, score) for member, score in self.zsets[key].items() if min_score <= score <= max_score]
        items.sort(key=lambda x: x[1])
        return [item[0] for item in items]

    def delete(self, *keys):
        self._check_permission('del', keys[0] if keys else '')
        count = 0
        for k in keys:
            if k in self.hashes:
                del self.hashes[k]
                count += 1
            if k in self.zsets:
                del self.zsets[k]
                count += 1
        return count

    def acl_setuser(self, username, enabled=True, password=None, allowed_commands=None, allowed_keys=None):
        if self.current_user != 'default':
            raise PermissionError("ERR Only default/admin user can execute ACL commands")
        if username not in self.users:
            self.users[username] = {'enabled': False, 'passwords': [], 'commands': [], 'keys': []}
        
        user = self.users[username]
        user['enabled'] = enabled
        if password:
            user['passwords'].append(password)
        if allowed_commands:
            user['commands'] = allowed_commands
        if allowed_keys:
            user['keys'] = allowed_keys
        return "OK"

    def acl_revoke_command(self, username, *commands):
        if self.current_user != 'default':
            raise PermissionError("ERR Only default/admin user can execute ACL commands")
        if username in self.users:
            for c in commands:
                if c in self.users[username]['commands']:
                    self.users[username]['commands'].remove(c)
        return "OK"

    def auth(self, username, password):
        if username not in self.users:
            raise PermissionError("WRONGPASS invalid username-password pair")
        user = self.users[username]
        if not user['enabled'] or password not in user['passwords']:
            raise PermissionError("WRONGPASS invalid username-password pair")
        self.current_user = username
        return "OK"

    def _check_permission(self, command, key):
        user = self.users[self.current_user]
        if '*' not in user['commands'] and command not in user['commands']:
            raise PermissionError(f"NOPERM this user has no permissions to run the '{command}' command")
        
        if '*' not in user['keys']:
            allowed = False
            for pattern in user['keys']:
                if pattern.endswith('*') and key.startswith(pattern[:-1]):
                    allowed = True
                    break
                elif key == pattern:
                    allowed = True
                    break
            if not allowed:
                raise PermissionError(f"NOPERM this user has no permissions to access the '{key}' key")

def main():
    print("=" * 70)
    print("SIMULASI SISTEM BASIS DATA KEY-VALUE STORE (REDIS) - MODUL 12")
    print("Kelompok 5 (Kelas 1B TRPL) - Sistem Informasi SIMPAK")
    print("=" * 70)
    
    r = RedisSimulator()

    print("\n[TAHAP 2] Inisialisasi & Migrasi Data Latihan (Kasus Transportasi)...")
    # Master Routes
    r.hset("route:12", {"route_name": "Koridor Pusat–Terminal"})
    r.hset("route:15", {"route_name": "Koridor Kampus–Stasiun"})
    r.hset("route:18", {"route_name": "Koridor Pasar–Kota"})

    # Trips
    r.hset("trip:T001", {"route_id": 12, "started_at": "2026-11-02 07:10", "status": "completed"})
    r.hset("trip:T002", {"route_id": 15, "started_at": "2026-11-02 07:25", "status": "completed"})
    r.hset("trip:T003", {"route_id": 12, "started_at": "2026-11-03 08:05", "status": "delayed"})
    r.hset("trip:T004", {"route_id": 18, "started_at": "2026-10-29 06:50", "status": "completed"})
    r.hset("trip:T005", {"route_id": 12, "started_at": "2026-11-05 17:20", "status": "completed"})
    r.hset("trip:T006", {"route_id": 15, "started_at": "2026-11-06 09:15", "status": "cancelled"})

    # Secondary Index ZSET
    # Batas 1 Nov 2026 = 1793491200
    r.zadd("route:12:trips", {"T001": 1793603400, "T003": 1793693100, "T005": 1793899200})
    r.zadd("route:15:trips", {"T002": 1793604300, "T006": 1793956500})
    r.zadd("route:18:trips", {"T004": 1793256600})
    print(">> Migrasi berhasil: 3 Master Routes, 6 Trips, dan 3 Sorted Set Indeks tersimpan.")

    print("\n[TAHAP 2] Eksekusi Kueri Kebutuhan Informasi (Route 12 sejak 1 Nov 2026)...")
    start_time = time.perf_counter()
    filtered_trips = r.zrangebyscore("route:12:trips", 1793491200, float('inf'))
    route_name = r.hget("route:12", "route_name")
    
    print(f">> Hasil ZRANGEBYSCORE route:12:trips: {filtered_trips}")
    print(f">> Nama Rute (HGET route:12 route_name): {route_name}")
    print("\nDetail Hasil Akhir Pemrosesan Kueri:")
    print("-" * 55)
    print(f"{'trip_id':<10} | {'started_at':<18} | {'route_name'}")
    print("-" * 55)
    for tid in filtered_trips:
        started_at = r.hget(f"trip:{tid}", "started_at")
        print(f"{tid:<10} | {started_at:<18} | {route_name}")
    print("-" * 55)
    elapsed = (time.perf_counter() - start_time) * 1000
    print(f">> Latensi Eksekusi Redis In-Memory: {elapsed:.4f} ms")

    print("\n[TAHAP 4] Implementasi & Pengujian Kontrol Akses (Redis ACL)...")
    print("1. Mengonfigurasi report_user (Least Privilege)...")
    r.acl_setuser("report_user", enabled=True, password="KunciAmanReport123!",
                  allowed_commands=['zrangebyscore', 'hget', 'hmget', 'hgetall', 'ping'],
                  allowed_keys=['route:*', 'trip:*'])
    print(">> ACL SETUSER report_user berhasil dikonfigurasi.")

    print("\n2. Otentikasi sebagai report_user...")
    r.auth("report_user", "KunciAmanReport123!")
    print(">> Login report_user BERHASIL.")

    print("\n3. Uji Operasi Baca (Diizinkan):")
    res_zset = r.zrangebyscore("route:12:trips", 1793491200, float('inf'))
    res_trip = r.hget("trip:T001", "started_at")
    print(f">> ZRANGEBYSCORE: {res_zset} [STATUS: SUKSES]")
    print(f">> HGET trip:T001: {res_trip} [STATUS: SUKSES]")

    print("\n4. Uji Operasi Hapus DEL (Ditolak / Pembuktian Least Privilege):")
    try:
        r.delete("trip:T001")
    except PermissionError as e:
        print(f">> RESPON SERVER: (error) {e} [STATUS: PENOLAKAN TERBUKTI]")

    print("\n5. Administrator Mencabut Izin Baca (REVOKE)...")
    r.auth("default", "admin123")
    r.acl_revoke_command("report_user", "zrangebyscore", "hgetall", "hget", "hmget")
    print(">> Hak akses baca report_user telah dicabut.")

    print("\n6. Uji Operasi Baca Setelah REVOKE:")
    r.auth("report_user", "KunciAmanReport123!")
    try:
        r.zrangebyscore("route:12:trips", 1793491200, float('inf'))
    except PermissionError as e:
        print(f">> RESPON SERVER: (error) {e} [STATUS: PENOLAKAN PASCA REVOKE TERBUKTI]")

    print("\n" + "=" * 70)
    print("SELURUH SIMULASI PEMROSESAN KUERI DAN KONTROL AKSES REDIS SELESAI")
    print("=" * 70)

if __name__ == '__main__':
    main()
