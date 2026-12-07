"""provenance.json: git commit, package versions, model digests, Ollama version, machine."""
from __future__ import annotations

import datetime as dt
import importlib.metadata as md
import json
import os
import platform
import subprocess
from pathlib import Path

import httpx

from . import paths
from .backends import OLLAMA_HOST

PACKAGES = ["datasets", "rank-bm25", "spacy", "en-core-web-sm", "httpx", "openai", "numpy", "pandas",
            "scipy", "statsmodels", "matplotlib"]


def _run(cmd: list[str]) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=30, cwd=paths.ROOT).stdout.strip()
    except Exception as e:  # noqa: BLE001
        return f"<error: {e}>"


def collect() -> dict:
    versions = {}
    for p in PACKAGES:
        try:
            versions[p] = md.version(p)
        except md.PackageNotFoundError:
            versions[p] = None
    try:
        tags = httpx.get(f"{OLLAMA_HOST}/api/tags", timeout=30).json().get("models", [])
        models = {m["name"]: {"digest": m.get("digest"), "size": m.get("size"), "details": m.get("details")} for m in tags}
        ollama_version = httpx.get(f"{OLLAMA_HOST}/api/version", timeout=30).json().get("version")
    except Exception as e:  # noqa: BLE001
        models, ollama_version = {"error": str(e)}, None
    return {
        "created": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "git_commit": _run(["git", "rev-parse", "HEAD"]),
        "git_dirty": bool(_run(["git", "status", "--porcelain"])),
        "python": platform.python_version(),
        "packages": versions,
        "ollama_version": ollama_version,
        "ollama_list": _run(["ollama", "list"]),
        "ollama_models": models,
        "ollama_env_in_runner_shell": {k: os.environ.get(k) for k in ("OLLAMA_MAX_LOADED_MODELS", "OLLAMA_NUM_PARALLEL")},
        "one_model_at_a_time": "enforced in code: ensure_only_loaded() unloads other models before each pass; "
                               "all local requests are sequential",
        "machine": {
            "platform": platform.platform(),
            "cpu": _run(["sysctl", "-n", "machdep.cpu.brand_string"]),
            "mem_bytes": _run(["sysctl", "-n", "hw.memsize"]),
        },
    }


def write(path: Path) -> dict:
    """Write provenance; an existing file is kept and the new snapshot saved alongside it."""
    info = collect()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        stamp = info["created"].replace(":", "").replace("-", "")
        path = path.with_name(f"{path.stem}_{stamp}{path.suffix}")
    path.write_text(json.dumps(info, indent=2))
    return info
