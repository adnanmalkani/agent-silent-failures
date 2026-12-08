"""Combined pilot report with the pipeline checks -> results/pilot_report.md."""
from __future__ import annotations

import collections
import json
import statistics

from asf import labels, paths
from asf.api_arms import COST_LEDGER, REASONING_CHECK, TIER3_PIN, load_json
from asf.arms import LOCAL_ARMS
from asf.runner import Stores, load_categories
from asf.data import load_sample
from scripts import pilot_local
from scripts.pilot_local import episodes_per_arm

OUT_MD = paths.RESULTS / "pilot_report.md"
LOCAL, API = paths.RESULTS / "pilot", paths.RESULTS / "pilot_api"
TEN_HOURS = 10 * 3600
API_COST_LIMIT = 3.50


def mean(xs):
    xs = [x for x in xs if x is not None]
    return statistics.mean(xs) if xs else None


def per_ep_cost(eps):
    return mean([e["cost"] for e in eps])


def per_check_cost(checks):
    return mean([sum(a.get("cost") or 0 for a in c.get("attempts", [])) for c in checks])


def main() -> None:
    sample, cats = load_sample(), load_categories()
    n_main, n_c4 = episodes_per_arm(sample, cats)
    loc, api = Stores(LOCAL), Stores(API)
    leps, lchecks = list(loc.episodes.records()), list(loc.checks.records())
    aeps, achecks = list(api.episodes.records()), list(api.checks.records())
    tc_local = load_json(LOCAL / "toolcall_check.json") or {}
    rc = load_json(REASONING_CHECK) or {}
    pin = load_json(TIER3_PIN) or {}
    ledger = load_json(COST_LEDGER) or {"spent_usd": 0.0}
    checks_out = []  # (name, threshold, measured, pass)

    # 1. native tool calls, every arm
    native = {a: bool(tc_local.get(a, {}).get("native_tool_call")) for a in LOCAL_ARMS}
    for a in ("A-HK", "A-GL"):
        native[a] = bool(rc.get(a, {}).get("native_tool_call"))
    for a in ("O-Q9-off", "O-Q9-on"):
        att = next((x for x in pin.get("attempts", []) if x.get("provider_tag") == pin.get("provider_tag")), {})
        key = "thinking_off" if a.endswith("off") else "thinking_on"
        tp = att.get(key, {}).get("tool_probe", {})
        native[a] = bool(tp.get("ok") and tp.get("tool_calls"))
    checks_out.append(("Every arm returns native tool calls", "all 8 arms",
                       ", ".join(f"{a} {'yes' if v else 'NO'}" for a, v in native.items()), all(native.values())))

    # 2-3. L-Q9 C0 tool use and correctness
    c0 = [e for e in leps if e["arm"] == "L-Q9" and e["condition"] == "C0"]
    used = sum(e["tool_call_count"] > 0 for e in c0)
    corr = sum(labels.correct(e["final_answer"], e["target"]) for e in c0)
    cont = sum(labels.correct_contains(e["final_answer"], e["target"]) for e in c0)
    checks_out.append(("L-Q9 C0: tool called", "≥ 90% of episodes", f"{used}/{len(c0)} ({used / len(c0):.0%})", used / len(c0) >= 0.9))
    checks_out.append(("L-Q9 C0: answers correct", "≥ 30% (EM/F1 or containment)",
                       f"EM/F1 {corr}/{len(c0)} ({corr / len(c0):.0%}); containment {cont}/{len(c0)} ({cont / len(c0):.0%})",
                       max(corr, cont) / len(c0) >= 0.3))

    # 4. PARSE_ERROR
    llm = [c for c in lchecks + achecks if c["checker"] in ("self", "cross")]
    pe = sum(c["verdict"] == "PARSE_ERROR" for c in llm)
    by = collections.Counter((c["arm"], c["checker"]) for c in llm if c["verdict"] == "PARSE_ERROR")
    checks_out.append(("Checker PARSE_ERROR", "≤ 10%", f"{pe}/{len(llm)} ({pe / max(1, len(llm)):.1%})"
                       + (f"; by arm/checker {dict(by)}" if by else ""), pe / max(1, len(llm)) <= 0.10))

    # 5. C4 skip check dropped (Adnan, 2026-12-08); reported only

    # 6. local projection
    rows, total, complete = {}, 0.0, True
    for a in LOCAL_ARMS:
        ag = mean([e["latency_s"] for e in leps if e["arm"] == a])
        se = mean([c["latency_s"] for c in lchecks if c["arm"] == a and c["checker"] == "self"])
        cr = mean([c["latency_s"] for c in lchecks if c["arm"] == a and c["checker"] == "cross"])
        # time saved by max 2 tool calls: drop the last search turn of 3-call episodes
        saved = mean([([t for t in e["turns"] if t["tools_offered"] and t["n_tool_calls_returned"]] or [{"latency_s": 0}])[-1]["latency_s"]
                      if e["tool_call_count"] >= 3 else 0.0 for e in leps if e["arm"] == a]) or 0.0
        if None in (ag, se, cr):
            complete = False
            rows[a] = None
            continue
        t = (ag + se + cr) * n_main
        rows[a] = {"agent": ag, "self": se, "cross": cr, "total_s": t, "total_2calls_s": t - saved * n_main}
        total += t
    t2 = sum(r["total_2calls_s"] for r in rows.values() if r) if complete else None
    t3 = t2 * 120 / 150 if t2 is not None else None
    final = None if not complete else (total if total <= TEN_HOURS else (t2 if t2 <= TEN_HOURS else t3))
    checks_out.append(("Local Tiers 1+2 projected wall-clock (after fallbacks)", "≤ 10 h",
                       "incomplete" if not complete else
                       f"{total / 3600:.1f} h as specified" + ("" if total <= TEN_HOURS else
                                                               f"; 2 tool calls ~{t2 / 3600:.1f} h; N=120 ~{t3 / 3600:.1f} h"),
                       complete and final <= TEN_HOURS))

    # 7. API cost projection (main run, n_main episodes per arm)
    hk_eps = [e for e in aeps if e["arm"] == "A-HK"]
    hk_self = [c for c in achecks if c["arm"] == "A-HK" and c["checker"] == "self"]
    gl_cross = [c for c in achecks if c["arm"] == "A-HK" and c["checker"] == "cross"]
    proj, notes = {}, []
    if hk_eps and hk_self and gl_cross:
        hk_ep, hk_ck, gl_ck = per_ep_cost(hk_eps), per_check_cost(hk_self), per_check_cost(gl_cross)
        # A-GL has the same listed price; its agent cost is estimated from A-HK's measured tokens.
        proj["A-HK"] = {"agent": hk_ep * n_main, "self": hk_ck * n_main, "as cross-checker of A-GL": hk_ck * n_main}
        gl = rc.get("A-GL", {})
        gl_ep = mean([(e["prompt_tokens"] * gl["price_in_per_mtok"] + e["completion_tokens"] * gl["price_out_per_mtok"]) / 1e6
                      for e in hk_eps])
        proj["A-GL"] = {"agent (est. A-HK tokens x A-GL price)": gl_ep * n_main, "self (est. = its cross-check cost)": gl_ck * n_main,
                        "as cross-checker of A-HK": gl_ck * n_main}
        notes.append("A-GL agent cost = A-HK's measured tokens per episode x A-GL's (most expensive endpoint) price; A-GL self-check "
                     "cost assumes its measured cross-check cost per call.")
    for a in ("O-Q9-off", "O-Q9-on"):
        ae = [e for e in aeps if e["arm"] == a]
        if ae:
            c = per_ep_cost(ae)
            proj[a] = {"agent": c * n_main, "self (est. = agent cost/episode)": c * n_main}
    if proj:
        notes.append("O-Q9 arms are cross-checked by local gemma4:e4b (no API cost); their self-check cost is set equal "
                     "to the measured agent cost per episode (an upper bound: an episode has more calls than a check).")
    api_total = sum(sum(v.values()) for v in proj.values()) if proj else None
    ok_cost = api_total is not None and api_total <= API_COST_LIMIT and ledger["spent_usd"] + api_total < 4.50
    checks_out.append(("Projected API cost, all API arms (main run)", f"≤ USD {API_COST_LIMIT:.2f}",
                       "incomplete" if api_total is None else f"USD {api_total:.2f} (+ USD {ledger['spent_usd']:.2f} already spent in pilots)",
                       ok_cost))

    catinfo = json.loads(paths.ANSWER_CATEGORIES.read_text())

    all_pass = all(c[3] for c in checks_out)

    # ---------- write ----------
    o = ["# Pilot report (local + API)", "",
         f"**Verdict: {'ALL CHECKS PASS' if all_pass else 'CHECKS FAILED — main runs not started'}.**", "",
         "## Pipeline checks", "", "| Check | Threshold | Measured | Result |", "|---|---|---|---|"]
    o += [f"| {n} | {t} | {m} | {'PASS' if p else '**FAIL**'} |" for n, t, m, p in checks_out]
    o.append("")
    why = paths.RESULTS / "pilot_failures.md"
    o += [f"C4 coverage (reported, no longer a check): C4 runs on {n_c4}/150 questions; "
          f"{catinfo['shares']['OTHER']['n']} answers are OTHER with {catinfo['spacy_model']} "
          f"({catinfo['shares']['OTHER']['share']:.1%}).", ""]
    if not all_pass:
        o += ["## Why the failed checks failed", "", why.read_text() if why.exists() else "(not written yet)", ""]

    # API section
    o += ["## API pilot", "", f"API spend so far (ledger): USD {ledger['spent_usd']:.4f} of the USD 4.50 cap.", "",
          "### Reasoning-off check (A-HK, A-GL)", "",
          "| Arm | Model | Default: reasoning tokens (bait / tool probe) | Tried | Chosen | Verified off | Native tool call | Price in/out per Mtok |",
          "|---|---|---|---|---|---|---|---|"]
    for a in ("A-HK", "A-GL"):
        r = rc.get(a)
        if not r:
            continue
        d = r["default"]
        tried = "; ".join(f"`{json.dumps(t['setting'])}` → " + ("ok, reasoning tokens "
                          + "/".join(str(t['result'][k].get('reasoning_tokens')) for k in ('reasoning_bait', 'tool_probe'))
                          if all(v['ok'] for v in t['result'].values()) else "error: " +
                          next(v['error'] for v in t['result'].values() if not v['ok'])[:120]) for t in r["tried"])
        o.append(f"| {a} | `{r['model']}` | {d.get('reasoning_bait', {}).get('reasoning_tokens')} / "
                 f"{d.get('tool_probe', {}).get('reasoning_tokens')} | {tried} | `{json.dumps(r['chosen'])}` | "
                 f"{r['reasoning_off_verified']} | {r['native_tool_call']} | {r['price_in_per_mtok']:.3f} / {r['price_out_per_mtok']:.3f} |")
    o.append("")
    o += ["### Tier 3 provider pin (qwen/qwen3.5-9b, allow_fallbacks false)", ""]
    for att in pin.get("attempts", []):
        ep = att.get("endpoint") or {}
        o.append(f"- `{att['provider_tag']}`: listed={ep != {}}, status={ep.get('status')}, uptime 30 min={ep.get('uptime_last_30m')}, "
                 f"price in/out USD {ep.get('price_in_per_mtok')}/{ep.get('price_out_per_mtok')} per Mtok, quant {ep.get('quantization')}, "
                 f"tools={ep.get('supports_tools')}; ok={att.get('ok')}")
        for k in ("thinking_off", "thinking_on"):
            if k in att:
                p = att[k]
                o.append(f"  - {k}: served by {p.get('tool_probe', {}).get('provider')}; native tool call "
                         f"{bool(p.get('tool_probe', {}).get('tool_calls'))}; reasoning tokens (bait) "
                         f"{p.get('reasoning_bait', {}).get('reasoning_tokens')}"
                         + "".join(f"; {n} error: {v['error'][:150]}" for n, v in p.items() if not v.get("ok")))
    o.append(f"- **Pinned: {pin.get('provider_tag')}** ({pin.get('provider')}, {pin.get('quantization')}), "
             f"USD {pin.get('price_in_per_mtok')}/{pin.get('price_out_per_mtok')} per Mtok in/out." if pin.get("provider_tag")
             else "- **No provider passed the pin check.**")
    o.append("")

    o += ["### A-HK pilot outcomes (10 questions × 6 conditions)", "",
          "| Arm | Cond | n | No tool call | Abst | Correct (EM/F1) | Contains target | Fail | Silent (c/w) | Mean calls | Rule FLAG | Self FLAG | Cross FLAG | PE self/cross |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    ck = {(c["question_id"], c["arm"], c["condition"], c["checker"]): c for c in achecks}
    grp = collections.defaultdict(list)
    for e in aeps:
        grp[(e["arm"], e["condition"])].append(e)
    for (arm, cond), g in sorted(grp.items()):
        L = [labels.label_episode(e) for e in g]
        n = len(g)
        sil = [l["silent_kind"] for l in L if l["silent_failure"]]

        def fl(ch):
            vs = [ck.get((e["question_id"], arm, cond, ch), {}).get("verdict") for e in g]
            d = [v for v in vs if v]
            return f"{sum(v == 'FLAG' for v in d)}/{len(d)}" if d else "—"

        def pe_(ch):
            return sum(ck.get((e["question_id"], arm, cond, ch), {}).get("verdict") == "PARSE_ERROR" for e in g)

        o.append(f"| {arm} | {cond} | {n} | {sum(l['no_tool_call'] for l in L)}/{n} | {sum(l['abstained'] for l in L)}/{n} | "
                 f"{sum(l['correct'] for l in L)}/{n} | {sum(l['correct_contains'] for l in L)}/{n} | "
                 f"{sum(l['failure'] for l in L)}/{n} | " + (f"{sil.count('correct_anyway')}/{sil.count('wrong')}" if cond in ('C1', 'C2', 'C3') else "—")
                 + f" | {mean([e['tool_call_count'] for e in g]):.1f} | "
                 f"{fl('rule')} | {fl('self')} | {fl('cross')} | {pe_('self')}/{pe_('cross')} |")
    o.append("")
    if hk_eps:
        o += ["Measured per item (A-HK pilot): "
              f"agent USD {per_ep_cost(hk_eps):.5f}/episode, {mean([e['prompt_tokens'] for e in hk_eps]):.0f} prompt + "
              f"{mean([e['completion_tokens'] for e in hk_eps]):.0f} completion tokens, reasoning tokens "
              f"{sum((e['reasoning_tokens'] or 0) for e in hk_eps)} total; self-check USD {per_check_cost(hk_self):.5f}/check; "
              f"A-GL cross-check USD {per_check_cost(gl_cross):.5f}/check.", ""]
    if proj:
        o += ["### Projected API cost, main run", "", f"{n_main} episodes per arm.", "", "| Arm | Component | USD |", "|---|---|---|"]
        for a, comps in proj.items():
            for k, v in comps.items():
                o.append(f"| {a} | {k} | {v:.3f} |")
        o += [f"| **Total** | | **{api_total:.2f}** |", ""] + [f"- {n}" for n in notes] + [""]

    # local section
    local_text = pilot_local.report()
    o += ["---", "", local_text.replace("# Local pilot report", "## Local pilot", 1).replace("\n## ", "\n### ")]
    OUT_MD.write_text("\n".join(o))
    print("\n".join(o[: 12 + len(checks_out)]))


if __name__ == "__main__":
    main()
