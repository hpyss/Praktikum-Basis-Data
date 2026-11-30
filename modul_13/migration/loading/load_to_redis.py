"""
Loading Script (Tahap 3: Memasukkan Data Key-Value ke Redis)
Modul 13: Polyglot Persistence (MySQL -> Key-Value Store / Redis)
"""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(BASE_DIR, "target-dbms"))

from redis_engine import get_redis_client

IN_PATH = os.path.join(BASE_DIR, "migration", "transformation", "transformed_kv_data.json")


def main():
    with open(IN_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    r, mode = get_redis_client()
    r.flushdb()

    loaded_strings = 0
    for item in data["strings"]:
        r.set(item["key"], item["value"], ex=item["ttl_seconds"])
        loaded_strings += 1

    loaded_hashes = 0
    for item in data["hashes"]:
        r.hset(item["key"], mapping=item["mapping"])
        if item["ttl_seconds"] is not None:
            r.expire(item["key"], item["ttl_seconds"])
        loaded_hashes += 1

    print(f"[LOAD] Mode Eksekusi : {mode}")
    print(f" -> String Keys Dimuat : {loaded_strings}")
    print(f" -> Hash Keys Dimuat   : {loaded_hashes}")
    print(f" -> Total DBSIZE       : {r.dbsize()} keys")
    print(f" -> Daftar Keys        : {r.keys('*')}")


if __name__ == "__main__":
    main()
