"""Main runs (steps 5-6). Each part is resumable; rerunning only does missing work.

Parts (called in order by scripts/run_local.sh and scripts/run_api.sh):
  local-agents       L-Q9, L-G4, L-Q4, L-Q2 episodes, one model at a time
  local-checks       rule, self and cross checks for the local arms, grouped by model
  local-tier3        only if no OpenRouter provider could be pinned: qwen3.5:9b think off/on, first 60 questions
  local-tier3-cross  waits for the OpenRouter Tier 3 arms, then cross-checks them with gemma4:e4b
  api-tier1          A-HK, A-GL episodes (4 parallel requests)
  api-tier1-checks   rule, self and cross checks for A-HK and A-GL
  api-tier3          after all Tier 1 arms (API and local) are complete and only if the projected cost
                     stays under the cap: O-Q9-off, O-Q9-on episodes + rule and self checks

All results go to results/episodes.jsonl, results/checks.jsonl, results/skips.jsonl (shared by
both processes, file-locked). API spend goes through results/api_cost_ledger.json (USD 4.50 cap).
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import json
import statistics
import sys
import time

from asf import conditions, paths, provenance
from asf.api_arms import COST_LEDGER, build_api_arms
from asf.arms import LOCAL_ARMS, LOCAL_TIER3_ARMS, LOCAL_TIER3_N, checker_backend
from asf.backends import OllamaBackend, ensure_only_loaded
from asf.cost import CAP_USD, BudgetExceeded, CostTracker
from asf.data import load_sample
from asf.runner import Stores, load_categories, run_checks, run_episodes

RES = paths.RESULTS
STATUS = RES / "run_status.json"
ERRORS = RES / "errors.jsonl"
API_WORKERS = 4
PASSES = 3  # retry passes over items that failed after the backend's own retries
POLL_S = 300
TIER1 = ("A-HK", "A-GL", "L-Q9", "L-G4")


def log(msg: str) -> None:
    print(dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg, flush=True)


def set_status(key: str, value: str) -> None:
    STATUS.parent.mkdir(parents=True, exist_ok=True)
    with open(STATUS, "a+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        raw = f.read()
        data = json.loads(raw) if raw.strip() else {}
        data[key] = {"value": value, "at": dt.datetime.now().isoformat(timespec="seconds")}
        f.seek(0)
        f.truncate()
        f.write(json.dumps(data, indent=2))
        fcntl.flock(f, fcntl.LOCK_UN)
    log(f"status {key} = {value}")


def get_status(key: str) -> str | None:
    if not STATUS.exists():
        return None
    return (json.loads(STATUS.read_text() or "{}").get(key) or {}).get("value")


def ctx():
    sample = load_sample()
    return sample, load_categories(), Stores(RES)


def planned(sample, cats, questions=None) -> list[tuple[str, str]]:
    """(question, condition) pairs that will run (C4 skips excluded)."""
    out = []
    for q in questions or sample:
        for c in conditions.CONDITIONS:
            try:
                conditions.build(c, q, sample, cats)
                out.append((q.id, c))
            except conditions.Skip:
                pass
    return out


def n_done(stores: Stores, arm: str) -> int:
    return sum(1 for e in stores.episodes.records() if e["arm"] == arm)


def repeat(fn, label: str) -> None:
    for i in range(PASSES):
        n = fn()
        log(f"{label}: pass {i + 1}, {n} new")
        if n == 0:
            break


def progress_logger(arm: str):
    count = {"n": 0}

    def cb(r):
        count["n"] += 1
        if count["n"] % 25 == 0:
            log(f"{arm}: {count['n']} episodes this pass (last {r['question_id']} {r['condition']})")
    return cb


# ---------------- local ----------------

def local_agents() -> None:
    sample, cats, stores = ctx()
    for arm_id in ("L-Q9", "L-G4", "L-Q4", "L-Q2"):
        arm = LOCAL_ARMS[arm_id]
        ensure_only_loaded(arm.model)
        repeat(lambda: run_episodes(arm_id, arm.backend(), sample, conditions.CONDITIONS, sample, cats, stores,
                                    errors_path=ERRORS, on_episode=progress_logger(arm_id)), f"{arm_id} episodes")
        run_checks(arm_id, "rule", None, stores)
        set_status(f"episodes {arm_id}", f"{n_done(stores, arm_id)}/{len(planned(sample, cats))}")


def local_checks() -> None:
    _, _, stores = ctx()
    groups = [  # one model loaded at a time
        ("qwen3.5:9b", [("L-Q9", "self"), ("L-G4", "cross")]),
        ("gemma4:e4b", [("L-G4", "self"), ("L-Q9", "cross"), ("L-Q4", "cross"), ("L-Q2", "cross")]),
        ("qwen3.5:4b", [("L-Q4", "self")]),
        ("qwen3.5:2b", [("L-Q2", "self")]),
    ]
    for arm_id in LOCAL_ARMS:
        run_checks(arm_id, "rule", None, stores)
    for model, jobs in groups:
        ensure_only_loaded(model)
        for arm_id, which in jobs:
            be = checker_backend(LOCAL_ARMS[arm_id], which)
            repeat(lambda: run_checks(arm_id, which, be, stores, errors_path=ERRORS), f"{arm_id} {which}-check")
    set_status("local checks", "done")


def local_tier3() -> None:
    pin = json.loads((RES / "pilot_api" / "tier3_pin.json").read_text()) if (RES / "pilot_api" / "tier3_pin.json").exists() else {}
    if pin.get("provider_tag"):
        log(f"local Tier 3 not applicable: OpenRouter Qwen 3.5 9B pinned to {pin['provider_tag']}")
        set_status("local tier3", "not applicable (OpenRouter pin available)")
        return
    sample, cats, stores = ctx()
    qs = sample[:LOCAL_TIER3_N]
    ensure_only_loaded("qwen3.5:9b")
    for arm_id, arm in LOCAL_TIER3_ARMS.items():
        repeat(lambda: run_episodes(arm_id, arm.backend(), qs, conditions.CONDITIONS, sample, cats, stores,
                                    errors_path=ERRORS), f"{arm_id} episodes")
        run_checks(arm_id, "rule", None, stores)
        repeat(lambda: run_checks(arm_id, "self", arm.backend(), stores, errors_path=ERRORS), f"{arm_id} self-check")
    ensure_only_loaded("gemma4:e4b")
    for arm_id in LOCAL_TIER3_ARMS:
        be = OllamaBackend("gemma4:e4b", think=False)
        repeat(lambda: run_checks(arm_id, "cross", be, stores, errors_path=ERRORS), f"{arm_id} cross-check")
    set_status("local tier3", "done")


def local_tier3_cross(max_wait_h: float = 16) -> None:
    deadline = time.time() + max_wait_h * 3600
    while True:
        st = get_status("api tier3") or ""
        if st.startswith(("done", "skipped", "failed")):
            break
        if time.time() > deadline:
            set_status("local tier3 cross", "gave up waiting for api tier3")
            return
        log(f"waiting for OpenRouter Tier 3 to finish (api tier3 status: {st or 'not started'})")
        time.sleep(POLL_S)
    _, _, stores = ctx()
    arms = [a for a in ("O-Q9-off", "O-Q9-on") if n_done(stores, a)]
    if not arms:
        set_status("local tier3 cross", f"nothing to check (api tier3: {st})")
        return
    ensure_only_loaded("gemma4:e4b")
    be = OllamaBackend("gemma4:e4b", think=False)
    for arm_id in arms:
        repeat(lambda: run_checks(arm_id, "cross", be, stores, errors_path=ERRORS), f"{arm_id} cross-check (gemma4:e4b)")
    set_status("local tier3 cross", "done")


# ---------------- API ----------------

def _api():
    from asf.secrets import openrouter_key

    return openrouter_key(), CostTracker(COST_LEDGER), build_api_arms()


def api_tier1() -> None:
    key, tracker, arms = _api()
    sample, cats, stores = ctx()
    for arm_id in ("A-HK", "A-GL"):
        be = arms[arm_id].backend(key, tracker)
        repeat(lambda: run_episodes(arm_id, be, sample, conditions.CONDITIONS, sample, cats, stores, workers=API_WORKERS,
                                    errors_path=ERRORS, on_episode=progress_logger(arm_id)), f"{arm_id} episodes")
        run_checks(arm_id, "rule", None, stores)
        set_status(f"episodes {arm_id}", f"{n_done(stores, arm_id)}/{len(planned(sample, cats))}")
        log(f"API spend so far: ${tracker.spent:.4f}")


def api_tier1_checks() -> None:
    key, tracker, arms = _api()
    _, _, stores = ctx()
    for arm_id in ("A-HK", "A-GL"):
        run_checks(arm_id, "rule", None, stores)
        self_be = arms[arm_id].backend(key, tracker)
        cross_be = arms[arms[arm_id].cross_checker].backend(key, tracker)
        repeat(lambda: run_checks(arm_id, "self", self_be, stores, workers=API_WORKERS, errors_path=ERRORS), f"{arm_id} self-check")
        repeat(lambda: run_checks(arm_id, "cross", cross_be, stores, workers=API_WORKERS, errors_path=ERRORS),
               f"{arm_id} cross-check ({arms[arm_id].cross_checker})")
        log(f"API spend so far: ${tracker.spent:.4f}")
    set_status("api tier1 checks", "done")


def tier1_complete(stores: Stores, expected: int) -> tuple[bool, dict]:
    counts = {a: n_done(stores, a) for a in TIER1}
    return all(v >= expected for v in counts.values()) and get_status("api tier1 checks") == "done", counts


def projected_tier3_cost(stores: Stores, expected: int) -> float:
    """Remaining Tier 3 cost: mean cost per episode (main run if any, else pilot) x remaining
    episodes x 2 (self-checks counted at an episode's cost, an upper bound)."""
    pilot = list(Stores(RES / "pilot_api").episodes.records())
    main = list(stores.episodes.records())
    total = 0.0
    for arm in ("O-Q9-off", "O-Q9-on"):
        costs = [e["cost"] for e in main if e["arm"] == arm and e.get("cost") is not None] or \
                [e["cost"] for e in pilot if e["arm"] == arm and e.get("cost") is not None]
        if not costs:
            return float("inf")
        done = sum(1 for e in main if e["arm"] == arm)
        total += statistics.mean(costs) * 2 * max(0, expected - done)
    return total


def api_tier3(max_wait_h: float = 14) -> None:
    sample, cats, stores = ctx()
    expected = len(planned(sample, cats))
    deadline = time.time() + max_wait_h * 3600
    while True:
        ok, counts = tier1_complete(Stores(RES), expected)
        if ok:
            break
        if time.time() > deadline:
            set_status("api tier3", f"skipped: Tier 1 not complete after {max_wait_h} h ({counts})")
            return
        log(f"Tier 3 waits for Tier 1: episodes {counts} of {expected} each; api tier1 checks: {get_status('api tier1 checks')}")
        time.sleep(POLL_S)
    key, tracker, arms = _api()
    if "O-Q9-off" not in arms:
        set_status("api tier3", "skipped: no OpenRouter provider pinned (local Tier 3 applies)")
        return
    stores = Stores(RES)
    proj = projected_tier3_cost(stores, expected)
    log(f"Tier 3 projected cost ${proj:.3f}; spent ${tracker.spent:.4f}; cap ${CAP_USD:.2f}")
    if tracker.spent + proj >= CAP_USD:
        set_status("api tier3", f"skipped: projected ${tracker.spent + proj:.2f} would reach the ${CAP_USD:.2f} cap")
        return
    set_status("api tier3", "running")
    for arm_id in ("O-Q9-off", "O-Q9-on"):
        be = arms[arm_id].backend(key, tracker)
        repeat(lambda: run_episodes(arm_id, be, sample, conditions.CONDITIONS, sample, cats, stores, workers=API_WORKERS,
                                    errors_path=ERRORS, on_episode=progress_logger(arm_id)), f"{arm_id} episodes")
        run_checks(arm_id, "rule", None, stores)
        repeat(lambda: run_checks(arm_id, "self", be, stores, workers=API_WORKERS, errors_path=ERRORS), f"{arm_id} self-check")
        log(f"API spend so far: ${tracker.spent:.4f}")
    set_status("api tier3", f"done (spend ${tracker.spent:.4f})")


PARTS = {
    "local-agents": local_agents, "local-checks": local_checks, "local-tier3": local_tier3,
    "local-tier3-cross": local_tier3_cross, "api-tier1": api_tier1, "api-tier1-checks": api_tier1_checks,
    "api-tier3": api_tier3,
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=PARTS)
    a = ap.parse_args()
    prov = RES / f"provenance_{a.part}.json"
    if not prov.exists():
        provenance.write(prov)
    if not (RES / "provenance.json").exists():
        provenance.write(RES / "provenance.json")
    try:
        PARTS[a.part]()
    except BudgetExceeded as e:
        log(f"STOP: {e}")
        if a.part.startswith("api-tier3"):
            set_status("api tier3", f"failed: budget cap reached ({e})")
        sys.exit(3)
    except Exception as e:  # noqa: BLE001
        log(f"ERROR in {a.part}: {type(e).__name__}: {e}")
        if a.part == "api-tier3":
            set_status("api tier3", f"failed: {type(e).__name__}: {str(e)[:200]}")
        raise


if __name__ == "__main__":
    main()
