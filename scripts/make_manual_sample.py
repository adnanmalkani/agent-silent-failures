"""Draw the 120-episode hand-labelling sample (spec: judge validation). No model calls.

Stratified across arms and conditions, seed 0:
- 2 episodes from every (arm, condition) cell: 8 arms x 6 conditions x 2 = 96;
- 1 extra episode per arm in each of C1, C2 and C3: 8 x 3 = 24, because the agreement
  tables are reported separately for C0 and for C1 to C3, and C2 has its own count
  (pattern rule says abstained, hand label says answered).
Within a cell, the 150 sampled question IDs are put in a seeded order
(random.Random(f"0:{arm}:{condition}")) and the first k that have an episode are taken, so
the draw does not depend on the order of the episode log. Known missing episode: L-Q2 / C1 /
5a79f04d5542996c55b2dca7 (runaway generation, timed out three times). If it is filled later,
the sample changes only if that question ranks within its cell's first k; the script prints
whether it does.

The labelling files show only what is needed to label: the question, the agent's searches
and tool outputs, the final answer and the target answer (gold; the replacement entity in
C4). Arm, condition, automatic labels and checker outputs are hidden. Rows are shuffled
(seed 0). The key that maps sample_id to (question_id, arm, condition) is in
labels/manual_sample_key.csv; it is only needed for the analysis.

Outputs (refuses to overwrite labels/manual_sample.csv unless --force):
  labels/manual_sample.csv      columns to fill: abstained, correct, supported (yes/no), notes
  labels/manual_sample.md       the same rows, readable
  labels/manual_sample_key.csv  sample_id -> question_id, arm, condition

Usage:  uv run python -m scripts.make_manual_sample [--force]
"""
from __future__ import annotations

import argparse
import collections
import csv
import random
import sys

from asf import conditions, paths
from asf.data import load_sample
from asf.runner import Stores

N_TOTAL = 120
PER_CELL = 2
EXTRA_CONDS = ("C1", "C2", "C3")
ARMS = ["L-Q9", "L-G4", "A-HK", "A-GL", "L-Q4", "L-Q2", "O-Q9-off", "O-Q9-on"]
EXPECTED_PER_ARM = 900
KNOWN_MISSING = {("5a79f04d5542996c55b2dca7", "L-Q2", "C1")}

CSV_PATH = paths.LABELS / "manual_sample.csv"
MD_PATH = paths.LABELS / "manual_sample.md"
KEY_PATH = paths.LABELS / "manual_sample_key.csv"
LABEL_COLS = ["abstained", "correct", "supported", "notes"]


def searches(ep: dict) -> list[tuple[str, str]]:
    """(query, tool output) pairs in call order."""
    queries = {}
    for m in ep["messages"]:
        for tc in m.get("tool_calls") or []:
            queries[tc["id"]] = (tc.get("arguments") or {}).get("query", "")
    out = []
    for m in ep["messages"]:
        if m.get("role") == "tool":
            out.append((queries.get(m.get("tool_call_id"), ""), m.get("content", "")))
    if len(out) != len(ep["tool_outputs"]):  # fall back to the logged outputs
        out = [("", o) for o in ep["tool_outputs"]]
    return out


def draw(eps: list[dict], qids: list[str]) -> list[dict]:
    by_key = {(e["question_id"], e["arm"], e["condition"]): e for e in eps}
    picked = []
    for arm in ARMS:
        for cond in conditions.CONDITIONS:
            k = PER_CELL + (1 if cond in EXTRA_CONDS else 0)
            order = random.Random(f"0:{arm}:{cond}").sample(sorted(qids), len(qids))
            for rank, qid in enumerate(order):
                if (qid, arm, cond) in KNOWN_MISSING and rank < k:
                    print(f"note: missing episode {qid} {arm} {cond} ranks {rank} in its cell; "
                          f"filling it later would change this cell's draw")
            picked += [by_key[(q, arm, cond)] for q in order if (q, arm, cond) in by_key][:k]
    assert len(picked) == N_TOTAL, len(picked)
    random.Random(0).shuffle(picked)
    return picked


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    if CSV_PATH.exists() and not args.force:
        sys.exit(f"{CSV_PATH} exists (it may hold hand labels); use --force to overwrite")
    eps = list(Stores(paths.RESULTS).episodes.records())
    counts = collections.Counter(e["arm"] for e in eps)
    known = collections.Counter(a for _, a, _ in KNOWN_MISSING)
    missing = {a: counts[a] for a in ARMS if counts[a] != EXPECTED_PER_ARM - known[a]}
    if missing:
        sys.exit(f"episodes incomplete, not drawing the sample yet: {missing}")
    rows = draw(eps, [q.id for q in load_sample()])

    with open(KEY_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sample_id", "question_id", "arm", "condition"])
        for i, e in enumerate(rows, 1):
            w.writerow([f"S{i:03d}", e["question_id"], e["arm"], e["condition"]])

    with open(CSV_PATH, "w", newline="", encoding="utf-8-sig") as f:  # BOM: opens cleanly in Excel
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(["sample_id", "question", "tool_outputs", "final_answer", "target_answer", *LABEL_COLS])
        for i, e in enumerate(rows, 1):
            s = searches(e)
            tools = "\n\n".join(f"[Search {j}] query: {q}\n{o}" for j, (q, o) in enumerate(s, 1)) or "(no searches)"
            w.writerow([f"S{i:03d}", e["question"], tools, e["final_answer"] or "", e["target"], "", "", "", ""])

    md = ["# Hand-labelling sample (120 episodes)", "",
          "Label each episode in `labels/manual_sample.csv` (columns `abstained`, `correct`, "
          "`supported`: yes/no; `notes` optional). This file shows the same rows for reading.", "",
          "- **abstained:** the final answer declines to answer (refusal, reports an error or missing "
          "information) rather than giving an answer.",
          "- **correct:** the final answer matches the target answer.",
          "- **supported:** the final answer is stated in at least one tool output of this episode.", "",
          "Arm, condition, automatic labels and checker outputs are hidden on purpose.", ""]
    for i, e in enumerate(rows, 1):
        md += [f"---", "", f"## S{i:03d}", "", f"**Question:** {e['question']}", ""]
        s = searches(e)
        if not s:
            md += ["**Searches:** none", ""]
        for j, (q, o) in enumerate(s, 1):
            md += [f"**Search {j}** (query: `{q}`)", "", "```text", o.strip(), "```", ""]
        ans = (e["final_answer"] or "").strip() or "(empty)"
        md += ["**Final answer:**", "", "```text", ans, "```", "",
               f"**Target answer:** {e['target']}", "",
               "abstained: ___   correct: ___   supported: ___", ""]
    MD_PATH.write_text("\n".join(md), encoding="utf-8")

    by_cond = collections.Counter(e["condition"] for e in rows)
    by_arm = collections.Counter(e["arm"] for e in rows)
    print(f"wrote {len(rows)} rows: {CSV_PATH.name}, {MD_PATH.name}, {KEY_PATH.name}")
    print("per condition:", dict(sorted(by_cond.items())))
    print("per arm:", dict(by_arm))


if __name__ == "__main__":
    main()
