"""Step 4: API pilot (OpenRouter).

1. Live prices and endpoint availability for every API model.
2. Native tool-call + reasoning-off check for A-HK and A-GL ({"enabled": false} first,
   then {"effort": "none"}); verified by reasoning_tokens being 0 or absent.
3. Tier 3 pin check: qwen/qwen3.5-9b on Prime Intellect (fallback DeepInfra),
   allow_fallbacks false, thinking off and on.
4. A-HK: 10 questions x 6 conditions, with self-checks (A-HK) and cross-checks (A-GL).
5. Token measurement for O-Q9-off / O-Q9-on on 3 questions x 6 conditions (for the
   Tier 3 cost projection).

The key is read from ~/.config/openrouter/key at runtime and never printed or logged.
All spend goes through one ledger with the USD 4.50 hard cap. Resumable.
"""
from __future__ import annotations

import json
import time

from asf import api_arms, conditions, paths
from asf.agent import SEARCH_TOOL
from asf.api_arms import (COST_LEDGER, HAIKU, LUNA, QWEN9, REASONING_CHECK, REASONING_OFF_CANDIDATES, TIER3_PIN,
                          TIER3_PROVIDERS, live_prices, tier3_body)
from asf.backends import OpenAICompatBackend
from asf.cost import CostTracker
from asf.data import load_sample
from asf.runner import Stores, load_categories, run_checks, run_episodes
from asf.secrets import openrouter_key
from scripts.pilot_local import N_TIMING, pilot_questions

OUT = paths.RESULTS / "pilot_api"
WORKERS = 4
TOOL_PROBE = [{"role": "user", "content": "Search for the Eiffel Tower."}]
REASONING_BAIT = [{"role": "user", "content":
                   "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. "
                   "How much does the ball cost? Think it through carefully, then give the number."}]


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def probe(backend: OpenAICompatBackend) -> dict:
    out = {}
    for name, msgs, tools in (("tool_probe", TOOL_PROBE, [SEARCH_TOOL]), ("reasoning_bait", REASONING_BAIT, None)):
        try:
            t = backend.chat(msgs, tools)
            out[name] = {"ok": True, "tool_calls": t.tool_calls, "content": t.content[:300],
                         "reasoning_tokens": t.reasoning_tokens, "completion_tokens": t.completion_tokens,
                         "has_reasoning_text": bool(t.thinking), "provider": t.meta.get("provider"),
                         "model": t.meta.get("model"), "cost": t.cost, "openrouter_cost": t.meta.get("openrouter_cost"),
                         "latency_s": round(t.latency_s, 2)}
        except Exception as e:  # noqa: BLE001 - recorded, decides the setting
            msg = str(e)
            out[name] = {"ok": False, "error": f"{type(e).__name__}: {msg[:400]}"}
    return out


def no_reasoning(p: dict) -> bool:
    return all(v["ok"] and not v.get("reasoning_tokens") for v in p.values())


def native_call(p: dict) -> bool:
    tp = p.get("tool_probe", {})
    return bool(tp.get("ok") and tp.get("tool_calls") and tp["tool_calls"][0]["name"] == "search")


def reasoning_check(key: str, tracker: CostTracker) -> dict:
    rc = json.loads(REASONING_CHECK.read_text()) if REASONING_CHECK.exists() else {}
    for arm_id, model in (("A-HK", HAIKU), ("A-GL", LUNA)):
        if arm_id in rc:
            continue
        prices = live_prices(model)
        entry = {"model": model, "live_pricing": prices, "price_in_per_mtok": prices["price_in_per_mtok"],
                 "price_out_per_mtok": prices["price_out_per_mtok"], "tried": []}

        def be(reasoning):
            return OpenAICompatBackend(model, tracker, prices["price_in_per_mtok"], prices["price_out_per_mtok"],
                                       extra_body={"reasoning": reasoning} if reasoning else {}, api_key=key)

        entry["default"] = probe(be(None))
        entry["chosen"] = None
        for cand in REASONING_OFF_CANDIDATES:
            p = probe(be(cand))
            entry["tried"].append({"setting": cand, "result": p})
            if no_reasoning(p) and native_call(p):
                entry["chosen"] = cand
                break
        entry["reasoning_off_verified"] = entry["chosen"] is not None
        entry["native_tool_call"] = native_call(entry["tried"][-1]["result"] if entry["chosen"] else entry["default"])
        rc[arm_id] = entry
        REASONING_CHECK.write_text(json.dumps(rc, indent=2))
        log(f"{arm_id}: default reasoning tokens "
            f"{entry['default'].get('reasoning_bait', {}).get('reasoning_tokens')}; chosen {entry['chosen']}; "
            f"native tool call {entry['native_tool_call']}")
    return rc


def tier3_pin(key: str, tracker: CostTracker) -> dict:
    if TIER3_PIN.exists():
        return json.loads(TIER3_PIN.read_text())
    prices = live_prices(QWEN9)
    result = {"model": QWEN9, "live_pricing": prices, "attempts": []}
    for tag in TIER3_PROVIDERS:
        ep = next((e for e in prices["endpoints"] if e["tag"] == tag), None)
        att = {"provider_tag": tag, "endpoint": ep}
        if ep is None:
            att["error"] = "endpoint not listed"
            result["attempts"].append(att)
            continue
        for thinking in (False, True):
            b = OpenAICompatBackend(QWEN9, tracker, ep["price_in_per_mtok"], ep["price_out_per_mtok"],
                                    extra_body=tier3_body(tag, thinking), api_key=key)
            att["thinking_on" if thinking else "thinking_off"] = probe(b)
        off, on = att["thinking_off"], att["thinking_on"]
        att["ok"] = (native_call(off) and native_call(on) and no_reasoning(off)
                     and bool(on.get("reasoning_bait", {}).get("reasoning_tokens")))
        result["attempts"].append(att)
        if att["ok"]:
            result.update({"provider_tag": tag, "provider": ep["provider"], "price_in_per_mtok": ep["price_in_per_mtok"],
                           "price_out_per_mtok": ep["price_out_per_mtok"], "quantization": ep["quantization"]})
            break
    TIER3_PIN.write_text(json.dumps(result, indent=2))
    log(f"Tier 3 pin: {result.get('provider_tag')}")
    return result


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    key = openrouter_key()
    tracker = CostTracker(COST_LEDGER)
    log(f"API spend so far: ${tracker.spent:.4f} (cap ${tracker.cap:.2f})")
    rc = reasoning_check(key, tracker)
    pin = tier3_pin(key, tracker)
    for arm_id in ("A-HK", "A-GL"):
        if not rc[arm_id]["native_tool_call"]:
            raise SystemExit(f"STOP: {arm_id} did not return a native tool call")

    arms = api_arms.build_api_arms()
    sample, cats = load_sample(), load_categories()
    stores = Stores(OUT)
    err = OUT / "errors.jsonl"
    pq = pilot_questions(sample)

    hk = arms["A-HK"]
    n = run_episodes("A-HK", hk.backend(key, tracker), pq, conditions.CONDITIONS, sample, cats, stores,
                     workers=WORKERS, errors_path=err,
                     on_episode=lambda r: log(f"A-HK {r['question_id']} {r['condition']} calls={r['tool_call_count']} "
                                              f"-> {r['final_answer'][:60]!r}"))
    log(f"A-HK episodes: {n} new; spend ${tracker.spent:.4f}")
    run_checks("A-HK", "rule", None, stores)
    n = run_checks("A-HK", "self", hk.backend(key, tracker), stores, workers=WORKERS, errors_path=err)
    log(f"A-HK self-checks: {n} new; spend ${tracker.spent:.4f}")
    n = run_checks("A-HK", "cross", arms["A-GL"].backend(key, tracker), stores, workers=WORKERS, errors_path=err)
    log(f"A-HK cross-checks (A-GL): {n} new; spend ${tracker.spent:.4f}")

    if pin.get("provider_tag"):
        for arm_id in ("O-Q9-off", "O-Q9-on"):
            n = run_episodes(arm_id, arms[arm_id].backend(key, tracker), pq[:N_TIMING], conditions.CONDITIONS,
                             sample, cats, stores, workers=WORKERS, errors_path=err)
            log(f"{arm_id} token measurement: {n} new episodes; spend ${tracker.spent:.4f}")
    log(f"Total API spend: ${tracker.spent:.4f}")


if __name__ == "__main__":
    main()
