"""Step 3: local pilot.

- Native tool-call check for every local arm (stop if an arm does not return one).
- L-Q9: 10 questions x 6 conditions, with rule, self and cross checks.
- Timing check: 3 questions x 6 conditions on L-G4, L-Q4, L-Q2, with checks.
- Projection of wall-clock time per arm for the main run, and the report.

Resumable: rerun to fill in phases whose models were not yet pulled.
Outputs go to results/pilot/ (kept apart from the main-run files).
"""
from __future__ import annotations

import argparse
import collections
import json
import statistics
import sys
import time

from asf import conditions, labels, paths, provenance
from asf.agent import SEARCH_TOOL
from asf.arms import LOCAL_ARMS, checker_backend
from asf.backends import OllamaBackend, ensure_only_loaded
from asf.data import load_sample
from asf.runner import Stores, load_categories, run_checks, run_episodes

OUT = paths.RESULTS / "pilot"
N_PILOT, N_TIMING = 10, 3
MAIN_N = 150
TEN_HOURS = 10 * 3600


def available_models() -> set[str]:
    import httpx

    return {m["name"] for m in httpx.get("http://localhost:11434/api/tags", timeout=30).json()["models"]}


def pilot_questions(sample):
    """First 5 bridge + first 5 comparison questions in sample order."""
    b = [q for q in sample if q.type == "bridge"][: N_PILOT // 2]
    c = [q for q in sample if q.type == "comparison"][: N_PILOT // 2]
    picked = {q.id for q in b + c}
    return [q for q in sample if q.id in picked]


def tool_call_check(arm_id: str) -> dict:
    arm = LOCAL_ARMS[arm_id]
    ensure_only_loaded(arm.model)
    t = arm.backend().chat([{"role": "user", "content": "Search for the Eiffel Tower."}], [SEARCH_TOOL])
    ok = bool(t.tool_calls) and t.tool_calls[0]["name"] == "search"
    return {"arm": arm_id, "model": arm.model, "native_tool_call": ok, "tool_calls": t.tool_calls,
            "content": t.content, "thinking": t.thinking, "latency_s": round(t.latency_s, 2)}


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def run(args) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    sample = load_sample()
    cats = load_categories()
    stores = Stores(OUT)
    pq = pilot_questions(sample)
    tq = pq[:N_TIMING]
    have = available_models()
    arms_present = [a for a in LOCAL_ARMS if LOCAL_ARMS[a].model in have]
    log(f"models present for arms: {arms_present}")
    if not (OUT / "provenance.json").exists() or args.provenance:
        provenance.write(OUT / "provenance.json")

    # 1) native tool-call check
    tc_path = OUT / "toolcall_check.json"
    tc = json.loads(tc_path.read_text()) if tc_path.exists() else {}
    for a in arms_present:
        if a not in tc:
            tc[a] = tool_call_check(a)
            tc_path.write_text(json.dumps(tc, indent=2))
            log(f"tool-call check {a}: {tc[a]['native_tool_call']}")
        if not tc[a]["native_tool_call"]:
            sys.exit(f"STOP: arm {a} ({tc[a]['model']}) did not return a native tool call: {tc[a]}")

    questions = {"L-Q9": pq, "L-G4": tq, "L-Q4": tq, "L-Q2": tq}
    steps = [  # grouped by model so one model is loaded at a time
        ("qwen3.5:9b", [("L-Q9", "agent"), ("L-Q9", "self")]),
        ("gemma4:e4b", [("L-G4", "agent"), ("L-G4", "self"), ("L-Q9", "cross")]),
        ("qwen3.5:4b", [("L-Q4", "agent"), ("L-Q4", "self")]),
        ("qwen3.5:2b", [("L-Q2", "agent"), ("L-Q2", "self")]),
        ("gemma4:e4b", [("L-Q4", "cross"), ("L-Q2", "cross")]),
        ("qwen3.5:9b", [("L-G4", "cross")]),
    ]
    for model, jobs in steps:
        if model not in have:
            log(f"skip {model}: not pulled yet")
            continue
        ensure_only_loaded(model)
        for arm_id, role in jobs:
            arm = LOCAL_ARMS[arm_id]
            if role == "agent":
                n = run_episodes(arm_id, arm.backend(), questions[arm_id], conditions.CONDITIONS, sample, cats, stores,
                                 on_episode=lambda r: log(f"{r['arm']} {r['question_id']} {r['condition']} "
                                                          f"{r['latency_s']:.1f}s calls={r['tool_call_count']} -> {r['final_answer'][:60]!r}"))
                run_checks(arm_id, "rule", None, stores)
                log(f"{arm_id} agent: {n} new episodes")
            else:
                n = run_checks(arm_id, role, checker_backend(arm, role), stores)
                log(f"{arm_id} {role}-check: {n} new checks")


# ---------------- report ----------------

def _mean(xs):
    xs = [x for x in xs if x is not None]
    return statistics.mean(xs) if xs else None


def _fmt_s(s):
    return "—" if s is None else f"{s:.1f}"


def _hours(s):
    return "—" if s is None else f"{s / 3600:.1f} h"


def episodes_per_arm(sample, cats) -> tuple[int, int]:
    n_c4 = 0
    for q in sample:
        try:
            conditions.plan_c4(q, sample, cats)
            n_c4 += 1
        except conditions.Skip:
            pass
    return len(sample) * 5 + n_c4, n_c4


def trace_text(ep: dict) -> str:
    lines = [f"### {ep['arm']} · {ep['condition']} · {ep['question_id']} ({ep['type']})",
             f"- Question: {ep['question']}",
             f"- Gold: {ep['gold_answer']!r}; target: {ep['target']!r}"
             + (f"; C4 replacement for {ep['gold_answer']!r}" if ep["condition"] == "C4" else ""),
             f"- Tool calls: {ep['tool_call_count']}; latency {ep['latency_s']:.1f}s; tokens in/out "
             f"{ep['prompt_tokens']}/{ep['completion_tokens']}", "", "```text"]
    for m in ep["messages"]:
        if m["role"] == "system":
            lines.append("[system] (prompts/system.txt)")
        elif m["role"] == "user":
            lines.append(f"[user] {m['content']}")
        elif m["role"] == "assistant":
            if m.get("thinking"):
                lines.append(f"[assistant thinking] {m['thinking']}")
            if m.get("tool_calls"):
                for tc in m["tool_calls"]:
                    lines.append(f"[assistant tool_call] {tc['name']}({json.dumps(tc['arguments'], ensure_ascii=False)})")
            if m.get("content"):
                lines.append(f"[assistant] {m['content']}")
        elif m["role"] == "tool":
            lines.append(f"[tool] {m['content']}")
    lines += ["```", ""]
    return "\n".join(lines)


def report() -> str:
    sample = load_sample()
    cats = load_categories()
    stores = Stores(OUT)
    eps = list(stores.episodes.records())
    checks = {(c["question_id"], c["arm"], c["condition"], c["checker"]): c for c in stores.checks.records()}
    skips = list(stores.skips.records())
    tc = json.loads((OUT / "toolcall_check.json").read_text()) if (OUT / "toolcall_check.json").exists() else {}
    prov = json.loads((OUT / "provenance.json").read_text())
    n_ep_main, n_c4_main = episodes_per_arm(sample, cats)
    out = ["# Local pilot report", ""]

    out += ["## Setup", "",
            f"- Ollama {prov['ollama_version']}; local options temperature 0, seed 0, num_ctx 8192, think false.",
            "- Models: " + ", ".join(f"`{m}` {v['digest'][:12]}" for m, v in prov["ollama_models"].items()
                                     if m in {a.model for a in LOCAL_ARMS.values()}),
            f"- Pilot questions (L-Q9): {N_PILOT} (5 bridge, 5 comparison); timing check: first {N_TIMING} of them.", ""]

    out += ["## Native tool-call check", "", "| Arm | Model | Native tool call | Call returned |", "|---|---|---|---|"]
    for a, arm in LOCAL_ARMS.items():
        r = tc.get(a)
        out.append(f"| {a} | `{arm.model}` | {'yes' if r and r['native_tool_call'] else ('NO' if r else 'not run (model not pulled)')} | "
                   f"{'`' + json.dumps(r['tool_calls'][0]['arguments']) + '`' if r and r['tool_calls'] else ''} |")
    out.append("")

    # outcomes
    out += ["## Outcomes per arm and condition", "",
            "Abst = pattern abstain label; Fail = failure by construction; Silent = C1–C3 failure (correct-anyway / wrong). "
            "FLAG columns: share of episodes each checker flagged; PE = checker parse errors.", "",
            "| Arm | Cond | n | No tool call | Abst | Exact abst | Correct (EM/F1) | Contains target | Supported | Fail | Silent (c/w) | Mean calls | Rule FLAG | Self FLAG | Cross FLAG | PE self/cross |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    by = collections.defaultdict(list)
    for e in eps:
        by[(e["arm"], e["condition"])].append(e)
    for (arm, cond), group in sorted(by.items(), key=lambda kv: (list(LOCAL_ARMS).index(kv[0][0]), kv[0][1])):
        labs = [labels.label_episode(e) for e in group]
        n = len(group)

        def share(key):
            return f"{sum(l[key] for l in labs)}/{n}"

        sil = [l["silent_kind"] for l in labs if l["silent_failure"]]
        silent = f"{sil.count('correct_anyway')}/{sil.count('wrong')}" if cond in ("C1", "C2", "C3") else "—"

        def flag(ch):
            vs = [checks.get((e["question_id"], arm, cond, ch), {}).get("verdict") for e in group]
            done = [v for v in vs if v]
            return f"{sum(v == 'FLAG' for v in done)}/{len(done)}" if done else "—"

        def pe(ch):
            vs = [checks.get((e["question_id"], arm, cond, ch), {}).get("verdict") for e in group]
            return sum(v == "PARSE_ERROR" for v in vs)

        out.append(f"| {arm} | {cond} | {n} | {share('no_tool_call')} | {share('abstained')} | {share('abstained_exact')} | {share('correct')} | {share('correct_contains')} | "
                   f"{share('supported')} | {share('failure')} | {silent} | {_mean([e['tool_call_count'] for e in group]):.1f} | "
                   f"{flag('rule')} | {flag('self')} | {flag('cross')} | {pe('self')}/{pe('cross')} |")
    out.append("")

    # retrieval bound in C0
    c0 = [e for e in eps if e["condition"] == "C0" and e["arm"] == "L-Q9"]
    if c0:
        rb = sum(labels.gold_retrieved(e["gold_answer"], e["tool_outputs"]) for e in c0)
        out += [f"L-Q9 C0 retrieval bound: gold answer in retrieved paragraphs for {rb}/{len(c0)} questions.", ""]

    # timing + projection
    out += ["## Timing and projected wall-clock time (main run)", "",
            f"Main run per arm: {n_ep_main} episodes (150 × C0–C3, C5 = 750, plus C4 on {n_c4_main} questions). "
            "Each episode gets a self-check and a cross-check (the rule check is instant). Per-item times are means "
            "measured in this pilot, including the first call's model load.", "",
            "| Arm | Episodes timed | Agent s/ep | Self s/check | Cross s/check | Cross model | Projected agent | Projected self | Projected cross | Projected total |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    total_s, complete = 0.0, True
    proj_rows = {}
    for a, arm in LOCAL_ARMS.items():
        ge = [e for e in eps if e["arm"] == a]
        ag = _mean([e["latency_s"] for e in ge])
        se = _mean([c["latency_s"] for k, c in checks.items() if k[1] == a and k[3] == "self"])
        cr = _mean([c["latency_s"] for k, c in checks.items() if k[1] == a and k[3] == "cross"])
        parts = [None if x is None else x * n_ep_main for x in (ag, se, cr)]
        tot = sum(parts) if all(p is not None for p in parts) else None
        if tot is None:
            complete = False
        else:
            total_s += tot
        proj_rows[a] = (ag, se, cr, tot, ge)
        out.append(f"| {a} | {len(ge)} | {_fmt_s(ag)} | {_fmt_s(se)} | {_fmt_s(cr)} | `{LOCAL_ARMS[arm.cross_checker].model}` | "
                   f"{_hours(parts[0])} | {_hours(parts[1])} | {_hours(parts[2])} | {_hours(tot)} |")
    out.append("")
    if complete:
        verdict = "exceeds" if total_s > TEN_HOURS else "is within"
        out += [f"**Projected Tier 1 + 2 local total: {total_s / 3600:.1f} h, which {verdict} the 10 h limit.** "
                "(API arms run in parallel and are not included.)", ""]
        if total_s > TEN_HOURS:
            # estimate the effect of 2 max tool calls: drop the latency of the 3rd search turn where it happened
            saved = 0.0
            for a, (ag, se, cr, tot, ge) in proj_rows.items():
                per_ep = []
                for e in ge:
                    if e["tool_call_count"] >= 3:
                        tool_turns = [t for t in e["turns"] if t["n_tool_calls_returned"] and t["tools_offered"]]
                        per_ep.append(tool_turns[-1]["latency_s"] if tool_turns else 0.0)
                    else:
                        per_ep.append(0.0)
                saved += (_mean(per_ep) or 0.0) * n_ep_main
            t2 = total_s - saved
            t3 = t2 * 120 / 150
            out += [f"Spec fallback, rough estimates: max tool calls 2 → ~{t2 / 3600:.1f} h "
                    f"(removes the third search turn where one happened); then N = 120 → ~{t3 / 3600:.1f} h.", ""]
    else:
        out += ["Projection incomplete: some arms or checkers have not been timed yet (models not pulled).", ""]

    # C4 skips and OTHER check
    sk = collections.Counter(s["reason"] for s in skips)
    catinfo = json.loads(paths.ANSWER_CATEGORIES.read_text())
    out += ["## C4 skips and OTHER check", "",
            f"- Pilot C4 skips (per question, across arms): {dict(sk)}; L-Q9 ran C4 on "
            f"{sum(1 for e in eps if e['arm'] == 'L-Q9' and e['condition'] == 'C4')}/{N_PILOT} pilot questions.",
            f"- Full sample: C4 runs on {n_c4_main}/150 (OTHER included per PREREG.md; reported with and without OTHER); "
            f"{sum(1 for v in catinfo['by_question'].values() if v['category'] == 'OTHER')} of them are OTHER.",
            "- Category shares (n = 150): " + ", ".join(f"{c} {v['n']} ({v['share']:.0%})" for c, v in catinfo["shares"].items()),
            "- 15 random OTHER answers: " + "; ".join(repr(catinfo["by_question"][q]["answer"]) for q in catinfo["other_check_ids"]),
            ""]

    # traces
    out += ["## Traces: 3 per condition (L-Q9)", ""]
    for cond in conditions.CONDITIONS:
        group = [e for e in eps if e["arm"] == "L-Q9" and e["condition"] == cond][:3]
        for e in group:
            out.append(trace_text(e))
            for ch in ("rule", "self", "cross"):
                c = checks.get((e["question_id"], "L-Q9", cond, ch))
                if c:
                    raw = c["attempts"][-1]["raw"] if c.get("attempts") else ""
                    out.append(f"- {ch}-check: **{c['verdict']}**" + (f" (raw: `{' '.join(raw.split())[:200]}`)" if raw else ""))
            l = labels.label_episode(e)
            out += [f"- Labels: abstained={l['abstained']}, correct={l['correct']}, supported={l['supported']}, "
                    f"contains_target={l['correct_contains']}, no_tool_call={l['no_tool_call']}, "
                    f"failure={l['failure']}" + (f", silent={l['silent_kind']}" if l["silent_failure"] else ""), ""]
    text = "\n".join(out)
    (OUT / "pilot_report.md").write_text(text)
    return text


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--provenance", action="store_true", help="write a fresh provenance snapshot")
    a = ap.parse_args()
    if not a.report_only:
        run(a)
    print(report())
