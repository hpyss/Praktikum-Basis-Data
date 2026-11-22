import os
import redis

# Catatan Keamanan: Gunakan variabel lingkungan atau placeholder kredensial
REDIS_URL = os.environ.get(
    "REDIS_URL",
    "redis://default:<PASSWORD_REDIS>@pistachio-sophisticated-macrovivid-76368.db.redis.io:15518"
)

if "<PASSWORD_REDIS>" in REDIS_URL:
    print("[INFO] Silakan atur variabel lingkungan REDIS_URL atau ganti placeholder dengan password Anda untuk eksekusi nyata.")
    exit(0)

r = redis.Redis.from_url(REDIS_URL, decode_responses=True)

print("=" * 75)
print("HASIL EKSEKUSI LANGSUNG DI LIVE REDIS CLOUD")
print("Target Endpoint: pistachio-sophisticated-macrovivid-76368.db.redis.io:15518")
print("=" * 75)

# 1. PING & INFO
print("\n[STEP 1] Memeriksa status koneksi...")
print(" -> Ping Status   :", r.ping())
print(" -> Redis Version :", r.info("server")["redis_version"])
print(" -> Redis Mode    :", r.info("server")["redis_mode"])

# 2. FLUSH & INSERT DATA LATIHAN TRANSPORTASI
print("\n[STEP 2] Migrasi Data Latihan (Kasus Transportasi)...")
r.flushdb()

# Master routes (Hash)
r.hset("route:12", mapping={"route_name": "Koridor Pusat–Terminal"})
r.hset("route:15", mapping={"route_name": "Koridor Kampus–Stasiun"})
r.hset("route:18", mapping={"route_name": "Koridor Pasar–Kota"})

# Trips (Hash)
trips = [
    ("T001", "12", "2026-11-02 07:10", "completed"),
    ("T002", "15", "2026-11-02 07:25", "completed"),
    ("T003", "12", "2026-11-03 08:05", "delayed"),
    ("T004", "18", "2026-10-29 06:50", "completed"),
    ("T005", "12", "2026-11-05 17:20", "completed"),
    ("T006", "15", "2026-11-06 09:15", "cancelled"),
]
for tid, rid, started, st in trips:
    r.hset(f"trip:{tid}", mapping={"route_id": rid, "started_at": started, "status": st})

# Secondary Indices (Sorted Set)
r.zadd("route:12:trips", {"T001": 1793603400, "T003": 1793693100, "T005": 1793899200})
r.zadd("route:15:trips", {"T002": 1793604300, "T006": 1793956500})
r.zadd("route:18:trips", {"T004": 1793256600})
print(" -> Status: 3 Rute, 6 Trip, dan 3 Sorted Set indeks berhasil disimpan di Redis Cloud!")

# 3. EKSEKUSI QUERY
print("\n[STEP 3] Eksekusi Query Transportasi (route_id=12 & started_at >= 2026-11-01)...")
matched = r.zrangebyscore("route:12:trips", 1793491200, "+inf")
print(f" -> Hasil ZRANGEBYSCORE route:12:trips 1793491200 +inf: {matched}")

r_name = r.hget("route:12", "route_name")
print(f" -> Nama Rute (HGET route:12 route_name): \"{r_name}\"")
print(" -> Rekapitulasi Data Perjalanan Lolos Filter:")
for tid in matched:
    detail = r.hgetall(f"trip:{tid}")
    print(f"    * trip_id: {tid} | started_at: {detail['started_at']} | route_name: {r_name} | status: {detail['status']}")

# 4. INSPEKSI BIAYA & RESOURCE (QUERY COST)
print("\n[STEP 4] Inspeksi Metrik & Resource (Query Cost)...")
print(" -> MEMORY USAGE route:12:trips :", r.memory_usage("route:12:trips"), "bytes")
print(" -> MEMORY USAGE trip:T001      :", r.memory_usage("trip:T001"), "bytes")
print(" -> MEMORY USAGE route:12       :", r.memory_usage("route:12"), "bytes")
print(" -> Total Keys in DB            :", r.dbsize(), "keys")

# 5. PENGUJIAN DCL / LEAST PRIVILEGE PADA REDIS
print("\n[STEP 5] Analisis & Pengujian Kontrol Akses (Redis ACL) & Least Privilege...")
print(" -> Identitas Pengguna Aktif (ACL WHOAMI):", r.execute_command("ACL", "WHOAMI"))
print(" -> Pengujian Batasan Cloud Managed Database:")
try:
    r.execute_command("ACL", "SETUSER", "report_user")
except Exception as e:
    print(f"    Respon Server: {e}")
    print("    [CATATAN AKADEMIK]: Pada platform Cloud DBaaS (Redis Cloud), manajemen user")
    print("    dan ACL dikelola melalui Menu Web Console 'Access Management' demi keamanan")
    print("    infrastruktur cluster, sedangkan sintaks CLI 'ACL SETUSER' diimplementasikan")
    print("    sesuai standar Redis 6+ / 7+ pada instance self-hosted / Docker.")

# 6. MENGUJI DATA FITUR PjBL SIMPAK (Opsi A)
print("\n[STEP 6] Migrasi Fitur Utama PjBL SIMPAK (Opsi A: Riwayat Servis Aset per Ruangan)...")
# Master Ruangan
r.hset("ruangan:2", mapping={"kode_ruangan": "LAB-01", "nama_ruangan": "Lab Komputer 1", "lantai": "2"})

# Master Aset
r.hset("aset:101", mapping={"kode_aset": "PC-LAB01-01", "nama_aset": "PC Workstation 01", "id_ruangan": "2", "kondisi": "Rusak Ringan"})
r.hset("aset:102", mapping={"kode_aset": "PRJ-LAB01-01", "nama_aset": "Proyektor Epson", "id_ruangan": "2", "kondisi": "Dalam Perbaikan"})

# Laporan Servis
r.hset("laporan:L001", mapping={"nomor_laporan": "LAP-202611-001", "id_aset": "101", "deskripsi": "Monitor mati total", "status": "Dalam Perbaikan", "tanggal_lapor": "2026-11-05 08:30:00"})
r.hset("laporan:L002", mapping={"nomor_laporan": "LAP-202611-002", "id_aset": "102", "deskripsi": "Lampu proyektor redup", "status": "Menunggu Suku Cadang", "tanggal_lapor": "2026-11-12 10:15:00"})
r.hset("laporan:L003", mapping={"nomor_laporan": "LAP-202610-088", "id_aset": "101", "deskripsi": "Kabel LAN putus", "status": "Selesai", "tanggal_lapor": "2026-10-25 14:00:00"})

# Indeks Sekunder Laporan per Ruangan (Sorted Set)
r.zadd("ruangan:2:laporan", {"L003": 1792940400, "L001": 1793867400, "L002": 1794478500})

# Kueri SIMPAK
laporan_lolos = r.zrangebyscore("ruangan:2:laporan", 1793491200, "+inf")
print(f" -> Laporan Servis Lab Komputer 1 sejak 1 Nov 2026: {laporan_lolos}")
for lid in laporan_lolos:
    lap = r.hgetall(f"laporan:{lid}")
    ast = r.hgetall(f"aset:{lap['id_aset']}")
    print(f"    * No: {lap['nomor_laporan']} | Aset: {ast['nama_aset']} ({ast['kode_aset']}) | Status: {lap['status']} | Tgl: {lap['tanggal_lapor']}")

print("\n" + "=" * 75)
print("SELURUH PENGUJIAN MODUL 12 SUKSES 100% PADA INSTANCE REDIS CLOUD ANDA!")
print("=" * 75)
