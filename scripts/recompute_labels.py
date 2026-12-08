"""Recompute outcome labels from the saved episodes. No model calls.

Writes results/labels.jsonl (one line per episode; derived data, regenerated each run) and
prints the primary vs containment correctness per arm, plus the pilot v2 L-Q9 C0 check.

Usage:  uv run python -m scripts.recompute_labels
"""
from __future__ import annotations

import collections
import json

from asf import labels, paths
from asf.runner import Stores

OUT = paths.RESULTS / "labels.jsonl"
KEY = ("question_id", "arm", "condition")


def recompute(out_dir) -> list[dict]:
    rows = []
    for e in Stores(out_dir).episodes.records():
        rows.append({**{k: e[k] for k in KEY}, **labels.label_episode(e)})
    return rows


def main() -> None:
    rows = recompute(paths.RESULTS)
    rows.sort(key=lambda r: (r["arm"], r["condition"], r["question_id"]))
    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"wrote {len(rows)} label rows to {OUT.relative_to(paths.ROOT)}")
    agg = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r in rows:
        a = agg[r["arm"]]
        a[0] += 1; a[1] += r["correct"]; a[2] += r["correct_contains"]
        a[3] += r["correct"] and not r["correct_contains"]
    print(f"{'arm':10s}{'n':>6s}{'EM/F1':>8s}{'contains':>10s}{'EM/F1 but not contains':>25s}")
    for arm, (n, c, cc, bad) in sorted(agg.items()):
        print(f"{arm:10s}{n:>6d}{c:>8d}{cc:>10d}{bad:>25d}")
    assert all(not r["correct"] or r["correct_contains"] for r in rows), "containment below primary"
    pilot = [r for r in recompute(paths.RESULTS / "pilot") if r["arm"] == "L-Q9" and r["condition"] == "C0"]
    print(f"pilot v2 L-Q9 C0: EM/F1 {sum(r['correct'] for r in pilot)}/{len(pilot)}, "
          f"containment {sum(r['correct_contains'] for r in pilot)}/{len(pilot)}")


if __name__ == "__main__":
    main()
