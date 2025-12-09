import json
import time
from pathlib import Path

class Cache:
    def __init__(self, project_dir="/mnt/data/cache.json", ttl=300):
        self.path = Path(project_dir)
        self.ttl = ttl
        if not self.path.exists():
            self._write({})

    def _read(self):
        try:
            with open(self.path, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    def _write(self, obj):
        tmp = dict(obj)
        with open(self.path, "w") as f:
            json.dump(tmp, f, indent=2)

    def get(self, key):
        data = self._read()
        val = data.get(key)
        if not val:
            return None
        ts = val.get("_ts", 0)
        if time.time() - ts > self.ttl:
            data.pop(key, None)
            self._write(data)
            return None
        return val.get("v")

    def set(self, key, value):
        data = self._read()
        data[key] = {"v": value, "_ts": time.time()}
        self._write(data)