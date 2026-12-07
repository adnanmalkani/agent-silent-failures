"""OpenRouter key: read at runtime from a file outside the repo.

The key is never printed, logged, written to any file, or committed. Only the
returned string is held in memory and passed to the HTTP client.
"""
from __future__ import annotations

from pathlib import Path

KEY_FILE = Path.home() / ".config" / "openrouter" / "key"


class MissingKey(RuntimeError):
    pass


def openrouter_key(path: Path = KEY_FILE) -> str:
    try:
        key = path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        raise MissingKey(f"OpenRouter key file not found at {path}") from None
    if not key:
        raise MissingKey(f"OpenRouter key file at {path} is empty")
    return key
