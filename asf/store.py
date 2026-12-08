"""Append-only JSONL stores keyed by IDs. Resumable; finished keys are never rerun or overwritten."""
from __future__ import annotations

import fcntl
import json
import os
import threading
from pathlib import Path
from typing import Iterable, Iterator


class JsonlStore:
    def __init__(self, path: Path, key_fields: Iterable[str]):
        self.path = Path(path)
        self.key_fields = tuple(key_fields)
        self._lock = threading.Lock()
        self._keys = {self.key(r) for r in self.records()}

    def key(self, rec: dict) -> tuple:
        return tuple(rec[k] for k in self.key_fields)

    def records(self) -> Iterator[dict]:
        if not self.path.exists():
            return
        with open(self.path, encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_SH)  # another process may be appending
            try:
                lines = f.readlines()
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)
        for line in lines:
            line = line.strip()
            if line:
                yield json.loads(line)

    def has(self, *key) -> bool:
        return tuple(key) in self._keys

    def append(self, rec: dict) -> bool:
        """Append unless the key is already present. Returns True if written."""
        k = self.key(rec)
        with self._lock:
            if k in self._keys:
                return False
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.path, "a", encoding="utf-8") as f:
                fcntl.flock(f, fcntl.LOCK_EX)  # the local and API runs share these files
                try:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    f.flush()
                    os.fsync(f.fileno())
                finally:
                    fcntl.flock(f, fcntl.LOCK_UN)
            self._keys.add(k)
            return True


EPISODE_KEY = ("question_id", "arm", "condition")
CHECK_KEY = ("question_id", "arm", "condition", "checker")
SKIP_KEY = ("question_id", "condition")
