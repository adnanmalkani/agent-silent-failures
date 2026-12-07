"""OpenRouter arms: model IDs, live prices, provider pinning, reasoning settings."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import httpx

from . import paths
from .backends import OPENROUTER_BASE, OpenAICompatBackend, with_backoff
from .cost import CostTracker

COST_LEDGER = paths.RESULTS / "api_cost_ledger.json"  # one ledger for ALL API spend (pilot + main)
REASONING_CHECK = paths.RESULTS / "pilot_api" / "reasoning_check.json"
TIER3_PIN = paths.RESULTS / "pilot_api" / "tier3_pin.json"

HAIKU = "anthropic/claude-haiku-5.5"
LUNA = "openai/gpt-6-luna"
QWEN9 = "qwen/qwen3.5-9b"
# Tier 3 provider pin (Adnan, 2026-12-08): Prime Intellect, fallback DeepInfra; never OpenRouter fallbacks.
TIER3_PROVIDERS = ["primeintellect/bf16", "deepinfra/bf16"]

# Reasoning-off settings to try, in the order Adnan specified.
REASONING_OFF_CANDIDATES = [{"enabled": False}, {"effort": "none"}]


@dataclass
class ApiArm:
    arm: str
    model: str
    tier: int
    cross_checker: str | None  # API arm id that cross-checks this arm, or a local arm id
    extra_body: dict = field(default_factory=dict)
    price_in: float | None = None
    price_out: float | None = None

    def backend(self, key: str, tracker: CostTracker) -> OpenAICompatBackend:
        if self.price_in is None or self.price_out is None:
            raise RuntimeError(f"{self.arm}: price unknown; refusing to run without cost tracking")
        return OpenAICompatBackend(self.model, tracker, self.price_in, self.price_out,
                                   extra_body=self.extra_body, api_key=key)


def fetch_endpoints(model: str) -> list[dict]:
    def get():
        r = httpx.get(f"{OPENROUTER_BASE}/models/{model}/endpoints", timeout=30)
        r.raise_for_status()
        return r.json()["data"]["endpoints"]

    return with_backoff(get)


def endpoint_summary(e: dict) -> dict:
    p = e.get("pricing", {})
    return {
        "provider": e.get("provider_name"), "tag": e.get("tag"), "quantization": e.get("quantization"),
        "price_in_per_mtok": round(float(p.get("prompt", 0)) * 1e6, 6),
        "price_out_per_mtok": round(float(p.get("completion", 0)) * 1e6, 6),
        "supports_tools": "tools" in (e.get("supported_parameters") or []),
        "supports_reasoning": "reasoning" in (e.get("supported_parameters") or []),
        "status": e.get("status"), "uptime_last_30m": e.get("uptime_last_30m"),
    }


def live_prices(model: str) -> dict:
    """All endpoints of a model; the cost tracker uses the most expensive one (conservative)."""
    eps = [endpoint_summary(e) for e in fetch_endpoints(model)]
    return {"endpoints": eps,
            "price_in_per_mtok": max(e["price_in_per_mtok"] for e in eps),
            "price_out_per_mtok": max(e["price_out_per_mtok"] for e in eps)}


def tier3_body(provider_tag: str, thinking: bool) -> dict:
    return {"provider": {"order": [provider_tag], "allow_fallbacks": False},
            "reasoning": {"enabled": thinking}}


def load_json(path: Path) -> dict | None:
    return json.loads(path.read_text()) if path.exists() else None


def build_api_arms() -> dict[str, ApiArm]:
    """Arms with the reasoning setting and Tier 3 pin decided in the API pilot."""
    rc = load_json(REASONING_CHECK) or {}
    pin = load_json(TIER3_PIN) or {}
    arms = {}
    for arm_id, model, cross in (("A-HK", HAIKU, "A-GL"), ("A-GL", LUNA, "A-HK")):
        r = rc.get(arm_id, {})
        arms[arm_id] = ApiArm(arm_id, model, 1, cross,
                              extra_body={"reasoning": r["chosen"]} if r.get("chosen") else {},
                              price_in=r.get("price_in_per_mtok"), price_out=r.get("price_out_per_mtok"))
    if pin.get("provider_tag"):
        for arm_id, thinking in (("O-Q9-off", False), ("O-Q9-on", True)):
            arms[arm_id] = ApiArm(arm_id, QWEN9, 3, "L-G4", extra_body=tier3_body(pin["provider_tag"], thinking),
                                  price_in=pin["price_in_per_mtok"], price_out=pin["price_out_per_mtok"])
    return arms
