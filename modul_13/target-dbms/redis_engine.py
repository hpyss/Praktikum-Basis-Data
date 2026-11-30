"""
Unified Redis Client Helper (Live Redis atau Fallback Simulasi Lokal Persisten)
Modul 13: Polyglot Persistence (MySQL -> Key-Value Store / Redis)
"""

import json
import os
import time


class LocalRedisStore:
    """Engine Key-Value Store lokal persisten berbasis file JSON yang meniru API Redis."""

    def __init__(self, state_file: str):
        self.state_file = state_file
        self.data = {"strings": {}, "hashes": {}, "ttls": {}}
        self._load()

    def _load(self):
        if os.path.exists(self.state_file):
            with open(self.state_file, "r", encoding="utf-8") as f:
                self.data = json.load(f)

    def _save(self):
        os.makedirs(os.path.dirname(self.state_file), exist_ok=True)
        with open(self.state_file, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def _purge_if_expired(self, key: str):
        exp = self.data["ttls"].get(key)
        if exp is not None and time.time() > exp:
            self.data["strings"].pop(key, None)
            self.data["hashes"].pop(key, None)
            self.data["ttls"].pop(key, None)
            self._save()

    def ping(self) -> bool:
        return True

    def flushdb(self):
        self.data = {"strings": {}, "hashes": {}, "ttls": {}}
        self._save()

    def set(self, key: str, value: str, ex: int = None) -> bool:
        self.data["strings"][key] = str(value)
        if ex is not None:
            self.data["ttls"][key] = time.time() + int(ex)
        else:
            self.data["ttls"].pop(key, None)
        self._save()
        return True

    def get(self, key: str):
        self._purge_if_expired(key)
        return self.data["strings"].get(key)

    def hset(self, key: str, mapping: dict) -> int:
        if key not in self.data["hashes"]:
            self.data["hashes"][key] = {}
        for k, v in mapping.items():
            self.data["hashes"][key][k] = str(v)
        self._save()
        return len(mapping)

    def hget(self, key: str, field: str):
        self._purge_if_expired(key)
        return self.data["hashes"].get(key, {}).get(field)

    def hgetall(self, key: str) -> dict:
        self._purge_if_expired(key)
        return dict(self.data["hashes"].get(key, {}))

    def expire(self, key: str, seconds: int) -> bool:
        if key in self.data["strings"] or key in self.data["hashes"]:
            self.data["ttls"][key] = time.time() + int(seconds)
            self._save()
            return True
        return False

    def ttl(self, key: str) -> int:
        self._purge_if_expired(key)
        if key not in self.data["strings"] and key not in self.data["hashes"]:
            return -2
        exp = self.data["ttls"].get(key)
        if exp is None:
            return -1
        return max(0, int(exp - time.time()))

    def delete(self, *keys: str) -> int:
        deleted = 0
        for key in keys:
            removed = False
            if key in self.data["strings"]:
                del self.data["strings"][key]
                removed = True
            if key in self.data["hashes"]:
                del self.data["hashes"][key]
                removed = True
            self.data["ttls"].pop(key, None)
            if removed:
                deleted += 1
        self._save()
        return deleted

    def keys(self, pattern: str = "*") -> list:
        all_keys = list(set(self.data["strings"].keys()) | set(self.data["hashes"].keys()))
        for k in list(all_keys):
            self._purge_if_expired(k)
        all_keys = sorted(set(self.data["strings"].keys()) | set(self.data["hashes"].keys()))
        if pattern == "*":
            return all_keys
        prefix = pattern.rstrip("*")
        return [k for k in all_keys if k.startswith(prefix)]

    def dbsize(self) -> int:
        return len(self.keys("*"))


def get_redis_client():
    """Mengembalikan koneksi Redis live jika tersedia, atau LocalRedisStore sebagai fallback."""
    redis_url = os.environ.get("REDIS_URL")
    if redis_url:
        import redis
        client = redis.Redis.from_url(redis_url, decode_responses=True)
        client.ping()
        return client, "Live Redis Server (REDIS_URL)"

    try:
        import redis
        client = redis.Redis(host="127.0.0.1", port=6379, decode_responses=True, socket_connect_timeout=0.5)
        client.ping()
        return client, "Live Redis Server (127.0.0.1:6379)"
    except Exception:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        state_path = os.path.join(base_dir, "target-dbms", "local_redis_state.json")
        return LocalRedisStore(state_path), "LocalRedisStore (Simulasi Persisten Lokal)"
