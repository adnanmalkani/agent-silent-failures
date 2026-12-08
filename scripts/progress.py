"""Progress of the main runs: episodes per arm and condition, checker progress, API spend.

Usage:  uv run python -m scripts.progress
"""
from __future__ import annotations

import collections
import json
import os

from asf import conditions, labels, paths
from asf.api_arms import COST_LEDGER
from asf.data import load_sample
from asf.runner import Stores, load_categories

RES = paths.RESULTS
ARMS = ["L-Q9", "L-G4", "A-HK", "A-GL", "L-Q4", "L-Q2", "O-Q9-off", "O-Q9-on", "LT-Q9-off", "LT-Q9-on"]
CHECKERS = ("rule", "self", "cross")


def alive(pidfile: str) -> str:
    p = RES.parent / "logs" / pidfile
    if not p.exists():
        return "not started"
    pid = int(p.read_text().strip())
    try:
        os.kill(pid, 0)
        return f"running (pid {pid})"
    except ProcessLookupError:
        return f"finished/stopped (pid {pid})"


def main() -> None:
    sample, cats = load_sample(), load_categories()
    per_cond = collections.Counter()
    for q in sample:
        for c in conditions.CONDITIONS:
            try:
                conditions.build(c, q, sample, cats)
                per_cond[c] += 1
            except conditions.Skip:
                pass
    stores = Stores(RES)
    eps = list(stores.episodes.records())
    checks = list(stores.checks.records())
    done = collections.Counter((e["arm"], e["condition"]) for e in eps)
    no_tool = collections.Counter(e["arm"] for e in eps if e["tool_call_count"] == 0)
    arms = [a for a in ARMS if any(e["arm"] == a for e in eps)] or ARMS[:6]

    print(f"Processes: local {alive('run_local.pid')}; API {alive('run_api.pid')}\n")
    print("Episodes done/total per arm and condition")
    head = f"{'arm':10s}" + "".join(f"{c:>10s}" for c in conditions.CONDITIONS) + f"{'total':>12s}{'no tool':>9s}"
    print(head)
    for a in arms:
        exp = {c: (60 if a.startswith("LT-") else 150) if c != "C4" else per_cond["C4"] for c in conditions.CONDITIONS}
        if a.startswith("LT-"):
            exp["C4"] = min(60, per_cond["C4"])
        n = sum(done[(a, c)] for c in conditions.CONDITIONS)
        print(f"{a:10s}" + "".join(f"{done[(a, c)]:>6d}/{exp[c]:<3d}" for c in conditions.CONDITIONS)
              + f"{n:>7d}/{sum(exp.values()):<4d}{(no_tool[a] / n if n else 0):>9.0%}")

    print("\nChecker progress (checks done / episodes done); PARSE_ERROR count")
    ck = collections.Counter((c["arm"], c["checker"]) for c in checks)
    pe = collections.Counter((c["arm"], c["checker"]) for c in checks if c.get("verdict") == "PARSE_ERROR")
    n_ep = collections.Counter(e["arm"] for e in eps)
    print(f"{'arm':10s}" + "".join(f"{c:>16s}" for c in CHECKERS))
    for a in arms:
        print(f"{a:10s}" + "".join(f"{ck[(a, c)]:>8d}/{n_ep[a]:<4d}PE {pe[(a, c)]:<2d}" for c in CHECKERS))

    led = json.loads(COST_LEDGER.read_text()) if COST_LEDGER.exists() else {"spent_usd": 0.0, "cap_usd": 4.5}
    print(f"\nAPI spend so far: USD {led['spent_usd']:.4f} of the USD {led['cap_usd']:.2f} cap (pilots included)")
    st = RES / "run_status.json"
    if st.exists():
        print("\nStatus:")
        for k, v in json.loads(st.read_text()).items():
            print(f"  {k}: {v['value']}  ({v['at']})")
    err = RES / "errors.jsonl"
    if err.exists():
        lines = err.read_text().splitlines()
        print(f"\nErrors logged (retried on resume): {len(lines)}; last: {json.loads(lines[-1])['error'][:150] if lines else ''}")
    if eps:
        silent = [labels.label_episode(e) for e in eps if e["condition"] in ("C1", "C2", "C3")]
        if silent:
            print(f"\nSilent-failure rate so far (C1-C3, all arms pooled): "
                  f"{sum(l['silent_failure'] for l in silent) / len(silent):.0%} of {len(silent)}")


if __name__ == "__main__":
    main()
