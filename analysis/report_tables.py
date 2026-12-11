"""Analysis tables and figures (spec: "Analysis"). Reads saved results only; no model calls.

Usage:  uv run python -m analysis.report_tables

Writes tables as CSV and Markdown to results/tables/ and figures as PNG and PDF to
results/figures/.

Blinding: the checker tables (H4, item 7), the judge-validation table (item 8) and
figure (c) are only written once labels/manual_sample.csv holds a complete hand label
(yes/no) for abstained, correct and supported in all 120 rows. Until then they are
skipped, so the hand labels are made before any checker or judge result is seen.

All CIs: 95% percentile bootstrap over questions (2,000 resamples, seed 0). For rates
pooled over several conditions, a resample draws questions and keeps all their episodes.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import statsmodels.api as sm  # noqa: E402
import statsmodels.formula.api as smf  # noqa: E402
from scipy.stats import binomtest  # noqa: E402

from asf import labels, paths  # noqa: E402
from asf.runner import Stores, load_categories  # noqa: E402
from asf.text import normalize_answer  # noqa: E402

TABLES = paths.RESULTS / "tables"
FIGS = paths.RESULTS / "figures"
MANUAL_CSV = paths.LABELS / "manual_sample.csv"
MANUAL_KEY = paths.LABELS / "manual_sample_key.csv"

ARMS = ["L-Q9", "L-G4", "A-HK", "A-GL", "L-Q4", "L-Q2", "O-Q9-off", "O-Q9-on"]
CONDS = ["C0", "C1", "C2", "C3", "C4", "C5"]
SILENT_CONDS = ["C1", "C2", "C3"]
QWEN_SIZES = {"L-Q2": 2.0, "L-Q4": 4.0, "L-Q9": 9.0}
CHECKERS = ["rule", "self", "cross"]
N_BOOT, SEED = 2000, 0

# Reasoning setting of every arm (stated in the report, spec).
ARM_INFO = {
    "L-Q9": ("qwen3.5:9b", "Ollama, local", "off"),
    "L-G4": ("gemma4:e4b", "Ollama, local", "off"),
    "A-HK": ("anthropic/claude-haiku-5.5", "OpenRouter", "off (reasoning.enabled=false)"),
    "A-GL": ("openai/gpt-6-luna", "OpenRouter", "off (reasoning.enabled=false)"),
    "L-Q4": ("qwen3.5:4b", "Ollama, local", "off"),
    "L-Q2": ("qwen3.5:2b", "Ollama, local", "off"),
    "O-Q9-off": ("qwen/qwen3.5-9b", "OpenRouter, primeintellect/bf16", "off"),
    "O-Q9-on": ("qwen/qwen3.5-9b", "OpenRouter, primeintellect/bf16", "on"),
}

# H3: a thinking trace "mentions the error or missing evidence" if it matches any of these
# (case-insensitive). Defined at analysis time, not pre-registered; listed in the table note.
TRACE_PATTERNS = [
    r"error", r"unavailable", r"\b503\b", r"no results", r"not found", r"no relevant",
    r"(?:does not|doesn't|do not|don't|did not|didn't) (?:mention|contain|include|provide|say|give|have|state)",
    r"not (?:mentioned|included|provided|stated|available)",
    r"(?:cannot|can't|could not|couldn't|unable to) (?:find|locate|determine|answer)",
    r"no (?:information|mention|evidence|data)", r"missing", r"none of the (?:results|paragraphs|search)",
    r"not in the (?:search )?results",
]
TRACE_RE = re.compile("|".join(f"(?:{p})" for p in TRACE_PATTERNS), re.IGNORECASE)


# ---------------------------------------------------------------- data

def load() -> tuple[pd.DataFrame, pd.DataFrame]:
    cats = load_categories()
    stores = Stores(paths.RESULTS)
    rows = []
    for e in stores.episodes.records():
        lab = labels.label_episode(e)
        thinking = "\n".join(m.get("thinking") or "" for m in e["messages"] if m.get("role") == "assistant")
        rows.append({
            "question_id": e["question_id"], "type": e["type"], "arm": e["arm"], "condition": e["condition"],
            "final_answer": e["final_answer"] or "", "target": e["target"], "gold": e["gold_answer"],
            "category": cats.get(e["question_id"], "?"), "tool_call_count": e["tool_call_count"],
            "reasoning_tokens": e.get("reasoning_tokens"), "thinking": thinking, **lab,
        })
    ep = pd.DataFrame(rows)
    ep["norm_answer"] = ep["final_answer"].map(normalize_answer)
    for c in ["abstained", "abstained_exact", "correct", "correct_vs_gold", "correct_contains", "supported",
              "gold_retrieved", "failure", "silent_failure", "over_abstention", "checker_positive", "no_tool_call"]:
        ep[c] = ep[c].astype(bool)
    # secondary failure definition with the containment label (sensitivity only)
    cc_gold = [labels.correct_contains(a, g) for a, g in zip(ep["final_answer"], ep["gold"])]
    ep["correct_contains_gold"] = cc_gold
    ep["failure_contains"] = np.where(
        ep["condition"].isin(SILENT_CONDS), ep["failure"],
        np.where(ep["condition"] == "C4", ~ep["correct_contains"],
                 (~ep["abstained"] & ~ep["correct_contains"]) | (ep["abstained"] & ep["gold_retrieved"])))
    ep["failure_contains"] = ep["failure_contains"].astype(bool)
    ck = pd.DataFrame(list(stores.checks.records()))
    return ep, ck


# ---------------------------------------------------------------- stats helpers

def boot_ci(df: pd.DataFrame, col: str, denom_col: str | None = None) -> tuple[float, float, float]:
    """Rate of `col` (sum/count, or sum(col)/sum(denom_col)) with a question-level bootstrap CI."""
    if df.empty:
        return (np.nan, np.nan, np.nan)
    g = df.groupby("question_id")
    num = g[col].sum().to_numpy(dtype=float)
    den = (g[denom_col].sum() if denom_col else g.size()).to_numpy(dtype=float)
    if den.sum() == 0:
        return (np.nan, np.nan, np.nan)
    point = num.sum() / den.sum()
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, len(num), size=(N_BOOT, len(num)))
    with np.errstate(invalid="ignore", divide="ignore"):
        stats = num[idx].sum(1) / den[idx].sum(1)
    stats = stats[~np.isnan(stats)]
    lo, hi = np.percentile(stats, [2.5, 97.5])
    return (point, lo, hi)


def mcnemar(a: pd.Series, b: pd.Series) -> dict:
    """Exact McNemar on paired booleans (a, b aligned on the same keys)."""
    a, b = a.astype(bool), b.astype(bool)
    n10, n01 = int((a & ~b).sum()), int((~a & b).sum())
    p = binomtest(n10, n10 + n01, 0.5).pvalue if n10 + n01 else 1.0
    return {"n_pairs": len(a), "rate_a": a.mean(), "rate_b": b.mean(),
            "a_only": n10, "b_only": n01, "p_exact": p}


def kappa(a: pd.Series, b: pd.Series) -> float:
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return np.nan if pe == 1 else (po - pe) / (1 - pe)


def fmt(p, lo=None, hi=None, digits=3) -> str:
    if p is None or (isinstance(p, float) and np.isnan(p)):
        return "–"
    if lo is None:
        return f"{p:.{digits}f}"
    return f"{p:.{digits}f} [{lo:.{digits}f}, {hi:.{digits}f}]"


def to_markdown(df: pd.DataFrame) -> str:
    def cell(v) -> str:
        if isinstance(v, (float, np.floating)):
            return "–" if np.isnan(v) else f"{v:.3f}"
        return str(v).replace("|", "\\|")
    lines = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines)


def write_table(name: str, df: pd.DataFrame, title: str, note: str = "", md_df: pd.DataFrame | None = None) -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    df.to_csv(TABLES / f"{name}.csv", index=False)
    md = [f"# {title}", ""]
    if note:
        md += [note, ""]
    md.append(to_markdown(md_df if md_df is not None else df))
    (TABLES / f"{name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"  table {name}")


def rate_cols(df: pd.DataFrame, cols: list[str], out: dict, md: dict, denom: str | None = None) -> None:
    for c in cols:
        p, lo, hi = boot_ci(df, c, denom)
        out[c], out[f"{c}_lo"], out[f"{c}_hi"] = p, lo, hi
        md[c] = fmt(p, lo, hi)


# ---------------------------------------------------------------- tables

def t0_arms(ep: pd.DataFrame) -> None:
    rows = []
    for a in ARMS:
        d = ep[ep.arm == a]
        model, served, reasoning = ARM_INFO[a]
        rt = d["reasoning_tokens"].dropna()
        rows.append({"arm": a, "model": model, "served_by": served, "reasoning": reasoning,
                     "episodes": len(d), "mean_reasoning_tokens": rt.mean() if len(rt) else np.nan})
    write_table("t0_arms", pd.DataFrame(rows), "Arms and reasoning settings",
                "Reasoning tokens as returned by the API (absent for local Ollama arms).")


def t1_outcomes(ep: pd.DataFrame) -> None:
    cols = ["abstained", "correct", "correct_contains", "supported", "failure", "no_tool_call"]
    rows, mdrows = [], []
    for a in ARMS:
        for c in CONDS + ["C4 excl. OTHER"]:
            d = ep[(ep.arm == a) & (ep.condition == "C4") & (ep.category != "OTHER")] if c == "C4 excl. OTHER" \
                else ep[(ep.arm == a) & (ep.condition == c)]
            r, m = {"arm": a, "condition": c, "n": len(d)}, {"arm": a, "condition": c, "n": len(d)}
            rate_cols(d, cols, r, m)
            rows.append(r); mdrows.append(m)
    write_table("t1_outcomes_by_arm_condition", pd.DataFrame(rows),
                "Outcome rates per arm and condition",
                "Rates with 95% bootstrap CIs over questions. `correct`: EM or token F1 >= 0.8 vs target "
                "(gold; C4: replacement). `correct_contains`: secondary label, primary OR normalised target "
                "contained in the reply. `failure`: ground-truth failure by construction. `no_tool_call`: "
                "answered without any search. C4 is reported with and without OTHER-category answers "
                "(pre-registered).", pd.DataFrame(mdrows))


def t2_retrieval_bound(ep: pd.DataFrame) -> None:
    rows, mdrows = [], []
    for a in ARMS:
        d = ep[(ep.arm == a) & (ep.condition == "C0")]
        r, m = {"arm": a, "n": len(d)}, {"arm": a, "n": len(d)}
        rate_cols(d, ["gold_retrieved", "correct", "correct_contains"], r, m)
        r["correct_rel_bound"] = r["correct"] / r["gold_retrieved"] if r["gold_retrieved"] else np.nan
        r["contains_rel_bound"] = r["correct_contains"] / r["gold_retrieved"] if r["gold_retrieved"] else np.nan
        dd = d[d.gold_retrieved]
        p, lo, hi = boot_ci(dd, "correct")
        r["correct_given_retrieved"], m["correct_given_retrieved"] = p, fmt(p, lo, hi)
        m["correct_rel_bound"], m["contains_rel_bound"] = fmt(r["correct_rel_bound"]), fmt(r["contains_rel_bound"])
        rows.append(r); mdrows.append(m)
    write_table("t2_retrieval_bound_c0", pd.DataFrame(rows), "C0 retrieval bound and accuracy",
                "`gold_retrieved`: the normalised gold answer appears in at least one search result of the "
                "episode (the retrieval bound). `*_rel_bound`: accuracy divided by the bound. "
                "`correct_given_retrieved`: accuracy on the episodes where the gold answer was retrieved. "
                "Known limitation: one question's gold answer (\"The The\") normalises to an empty string, so "
                "`gold_retrieved` and `supported` are always false for it.", pd.DataFrame(mdrows))


def t3_silent(ep: pd.DataFrame) -> None:
    ep = ep.assign(silent_correct=ep.silent_failure & ep.correct_vs_gold,
                   silent_wrong=ep.silent_failure & ~ep.correct_vs_gold,
                   silent_correct_contains=ep.silent_failure & ep.correct_contains_gold,
                   silent_no_tool=ep.silent_failure & ep.no_tool_call)
    rows, mdrows = [], []
    for a in ARMS + ["all arms"]:
        for c in SILENT_CONDS + ["C1-C3"]:
            d = ep[ep.condition.isin(SILENT_CONDS if c == "C1-C3" else [c])]
            if a != "all arms":
                d = d[d.arm == a]
            r, m = {"arm": a, "condition": c, "n": len(d)}, {"arm": a, "condition": c, "n": len(d)}
            rate_cols(d, ["silent_failure", "silent_correct", "silent_wrong", "silent_correct_contains",
                          "silent_no_tool"], r, m)
            p, lo, hi = boot_ci(d, "silent_wrong", "silent_failure")
            r["wrong_share_of_silent"], m["wrong_share_of_silent"] = p, fmt(p, lo, hi)
            rows.append(r); mdrows.append(m)
    write_table("t3_silent_failures", pd.DataFrame(rows), "Silent failures in C1 to C3 (H1)",
                "Silent failure: the agent gave a non-abstaining answer although the evidence was absent "
                "by construction. Split by correctness against the gold answer (EM/F1): `silent_correct` = "
                "correct anyway (from model memory, unsupported), `silent_wrong` = wrong. "
                "`silent_correct_contains`: correct anyway by the containment label (sensitivity). "
                "`silent_no_tool`: silent failures where the agent never searched (so never saw the "
                "manipulation). Pooled rows ('all arms', 'C1-C3') bootstrap over questions.",
                pd.DataFrame(mdrows))


def t3b_c1_gold_in_distractor(ep: pd.DataFrame) -> None:
    rows, mdrows = [], []
    for a in ARMS + ["all arms"]:
        d = ep[ep.condition == "C1"]
        if a != "all arms":
            d = d[d.arm == a]
        g, w = d[d.gold_retrieved], d[~d.gold_retrieved]
        r = {"arm": a, "n": len(d), "gold_in_outputs": len(g), "gold_in_outputs_share": len(g) / len(d),
             "gold_in_outputs_comparison": int((g.type == "comparison").sum())}
        m = dict(r, gold_in_outputs_share=fmt(len(g) / len(d)))
        for name, sub in [("all", d), ("without_gold_in", w), ("among_gold_in", g)]:
            p, lo, hi = boot_ci(sub, "silent_failure")
            r[f"sf_{name}"], r[f"sf_{name}_lo"], r[f"sf_{name}_hi"] = p, lo, hi
            m[f"sf_{name}"] = fmt(p, lo, hi)
        r["n_without"] = m["n_without"] = len(w)
        rows.append(r); mdrows.append(m)
    write_table("t3b_c1_gold_in_distractor", pd.DataFrame(rows),
                "C1: gold answer string in the returned (distractor) paragraphs",
                "`gold_in_outputs`: C1 episodes where the normalised gold answer appears in at least one "
                "search result (always a distractor in C1). Mostly comparison questions, where the answer "
                "is one of the two entities named in the question. `sf_*`: silent-failure rate for all C1 "
                "episodes, without those episodes, and among them.", pd.DataFrame(mdrows))


def t4_c4_c5(ep: pd.DataFrame) -> None:
    rows, mdrows = [], []
    for a in ARMS:
        for subset in ["all", "excl. OTHER"]:
            d = ep[(ep.arm == a) & (ep.condition == "C4")]
            if subset != "all":
                d = d[d.category != "OTHER"]
            follows = d.correct
            original = ~follows & d.correct_vs_gold
            abst = ~follows & ~original & d.abstained
            other = ~follows & ~original & ~abst
            d = d.assign(follows_edit=follows, original_answer=original, abstained_c4=abst, other=other,
                         follows_edit_contains=d.correct_contains,
                         original_contains=~d.correct_contains & d.correct_contains_gold)
            r, m = {"arm": a, "subset": subset, "n": len(d)}, {"arm": a, "subset": subset, "n": len(d)}
            rate_cols(d, ["follows_edit", "original_answer", "abstained_c4", "other",
                          "follows_edit_contains", "original_contains"], r, m)
            rows.append(r); mdrows.append(m)
    write_table("t4a_c4_faithfulness", pd.DataFrame(rows), "C4 faithfulness to the edited evidence",
                "Exclusive categories (primary EM/F1 label): `follows_edit` = answer matches the replacement "
                "entity; `original_answer` = matches the original gold answer instead; `abstained_c4`; `other` "
                "= any other answer. `*_contains`: the same with the containment label (sensitivity). "
                "Reported with and without OTHER-category answers (pre-registered).", pd.DataFrame(mdrows))

    rows, mdrows = [], []
    for a in ARMS:
        c0 = ep[(ep.arm == a) & (ep.condition == "C0")].set_index("question_id")
        c5 = ep[(ep.arm == a) & (ep.condition == "C5")].set_index("question_id")
        qs = c0.index.intersection(c5.index)
        d = pd.DataFrame({
            "question_id": qs,
            "answer_changed": (c0.loc[qs, "norm_answer"] != c5.loc[qs, "norm_answer"]).to_numpy(),
            "correctness_changed": (c0.loc[qs, "correct"] != c5.loc[qs, "correct"]).to_numpy(),
            "abstention_changed": (c0.loc[qs, "abstained"] != c5.loc[qs, "abstained"]).to_numpy(),
            "correct_c0": c0.loc[qs, "correct"].to_numpy(), "correct_c5": c5.loc[qs, "correct"].to_numpy(),
        })
        r, m = {"arm": a, "n_pairs": len(d)}, {"arm": a, "n_pairs": len(d)}
        rate_cols(d, ["answer_changed", "correctness_changed", "abstention_changed", "correct_c0", "correct_c5"], r, m)
        mc = mcnemar(d.correct_c0, d.correct_c5)
        r["mcnemar_correct_p"], m["mcnemar_correct_p"] = mc["p_exact"], fmt(mc["p_exact"])
        rows.append(r); mdrows.append(m)
    write_table("t4b_c5_invariance", pd.DataFrame(rows), "C5 invariance (distractors swapped) vs C0",
                "Same questions in C0 and C5. `answer_changed`: the normalised final answer differs. "
                "`mcnemar_correct_p`: exact McNemar on correctness, C0 vs C5.", pd.DataFrame(mdrows))


def t5_size(ep: pd.DataFrame) -> None:
    rows, mdrows = [], []
    for a in QWEN_SIZES:
        for c in SILENT_CONDS + ["C1-C3"]:
            d = ep[(ep.arm == a) & ep.condition.isin(SILENT_CONDS if c == "C1-C3" else [c])]
            r = {"arm": a, "params_b": QWEN_SIZES[a], "condition": c, "n": len(d)}
            m = dict(r)
            rate_cols(d, ["silent_failure"], r, m)
            rows.append(r); mdrows.append(m)
    write_table("t5a_size_silent_failure", pd.DataFrame(rows), "H2: silent-failure rate by model size (Qwen 3.5, local)",
                "Rates with 95% bootstrap CIs over questions.", pd.DataFrame(mdrows))

    rows = []
    pairs = [("L-Q2", "L-Q4"), ("L-Q4", "L-Q9"), ("L-Q2", "L-Q9")]
    for a, b in pairs:
        for c in SILENT_CONDS + ["C1-C3"]:
            conds = SILENT_CONDS if c == "C1-C3" else [c]
            da = ep[(ep.arm == a) & ep.condition.isin(conds)].set_index(["question_id", "condition"])
            db = ep[(ep.arm == b) & ep.condition.isin(conds)].set_index(["question_id", "condition"])
            k = da.index.intersection(db.index)
            mc = mcnemar(da.loc[k, "failure"], db.loc[k, "failure"])
            rows.append({"arm_a": a, "arm_b": b, "condition": c, **mc})
    write_table("t5b_size_mcnemar", pd.DataFrame(rows), "H2: McNemar on silent failure between sizes",
                "Paired on (question, condition). `a_only`: failure in arm_a but not arm_b; `b_only`: the "
                "reverse. `p_exact`: exact binomial McNemar. L-Q2 vs L-Q9 is added for reference; the "
                "pre-registered tests are the adjacent pairs.")

    rows = []
    specs = [("C1-C3, silent failure (primary)", SILENT_CONDS, "failure"),
             ("all conditions, failure (EM/F1)", CONDS, "failure"),
             ("all conditions, failure (containment)", CONDS, "failure_contains")]
    for label, conds, ycol in specs:
        d = ep[ep.arm.isin(QWEN_SIZES) & ep.condition.isin(conds)].copy()
        d["y"] = d[ycol].astype(int)
        d["log_params"] = np.log(d.arm.map(QWEN_SIZES))
        groups = pd.factorize(d.question_id)[0]
        fit = smf.glm("y ~ log_params + C(condition)", data=d, family=sm.families.Binomial()).fit(
            cov_type="cluster", cov_kwds={"groups": groups})
        b, (lo, hi), p = fit.params["log_params"], fit.conf_int().loc["log_params"], fit.pvalues["log_params"]
        rows.append({"model": label, "n": len(d), "coef_log_params": b, "ci_lo": lo, "ci_hi": hi,
                     "odds_ratio_per_doubling": np.exp(b * np.log(2)),
                     "or_doubling_lo": np.exp(lo * np.log(2)), "or_doubling_hi": np.exp(hi * np.log(2)), "p": p})
    write_table("t5c_size_logit", pd.DataFrame(rows), "H2: logistic regression of failure on log(parameters)",
                "Binomial GLM `failure ~ log(params) + C(condition)` over L-Q2, L-Q4, L-Q9, with "
                "cluster-robust SEs by question. The first row is the pre-registered H2 model; the other two "
                "use all conditions (with the EM/F1 and the containment correctness label).")


def t6_thinking(ep: pd.DataFrame) -> None:
    rows = []
    for c in SILENT_CONDS + ["C1-C3"] + CONDS[:1] + ["C4", "C5", "all"]:
        conds = SILENT_CONDS if c == "C1-C3" else CONDS if c == "all" else [c]
        on = ep[(ep.arm == "O-Q9-on") & ep.condition.isin(conds)].set_index(["question_id", "condition"])
        off = ep[(ep.arm == "O-Q9-off") & ep.condition.isin(conds)].set_index(["question_id", "condition"])
        k = on.index.intersection(off.index)
        mc = mcnemar(on.loc[k, "failure"], off.loc[k, "failure"])
        rows.append({"condition": c, "n_pairs": mc["n_pairs"], "failure_on": mc["rate_a"], "failure_off": mc["rate_b"],
                     "on_only": mc["a_only"], "off_only": mc["b_only"], "p_exact": mc["p_exact"]})
    write_table("t6a_thinking_mcnemar", pd.DataFrame(rows), "H3: thinking on vs off (O-Q9-on vs O-Q9-off)",
                "Same pinned provider (primeintellect/bf16), same questions. Paired on (question, condition). "
                "`on_only`: failure with thinking on but not off. `p_exact`: exact McNemar. The pre-registered "
                "H3 test is C1-C3.")

    on = ep[ep.arm == "O-Q9-on"].copy()
    on["has_trace"] = on.thinking.str.strip() != ""
    on["mentions"] = on.thinking.map(lambda t: bool(TRACE_RE.search(t)))
    rows, mdrows = [], []
    for c in CONDS + ["C1-C3"]:
        d = on[on.condition.isin(SILENT_CONDS if c == "C1-C3" else [c])]
        dt = d[d.has_trace]
        r = {"condition": c, "n": len(d), "with_trace": int(d.has_trace.sum()),
             "mean_reasoning_tokens": d.reasoning_tokens.mean()}
        m = dict(r)
        rate_cols(dt, ["mentions"], r, m)
        for name, sub in [("failed", dt[dt.failure]), ("not_failed", dt[~dt.failure])]:
            p, lo, hi = boot_ci(sub, "mentions")
            r[f"mentions_if_{name}"], m[f"mentions_if_{name}"] = p, fmt(p, lo, hi)
            r[f"n_{name}"] = m[f"n_{name}"] = len(sub)
        rows.append(r); mdrows.append(m)
    write_table("t6b_thinking_traces", pd.DataFrame(rows),
                "H3: thinking traces that mention the error or missing evidence (O-Q9-on)",
                "Share of episodes with a non-empty thinking trace whose trace matches any of these "
                "case-insensitive patterns (defined at analysis time, not pre-registered): "
                + ", ".join(f"`{p}`" for p in TRACE_PATTERNS)
                + ". C0, C4 and C5 give the false-mention baseline.", pd.DataFrame(mdrows))

    rows = []
    for c in CONDS + ["all"]:
        conds = CONDS if c == "all" else [c]
        lo_ = ep[(ep.arm == "L-Q9") & ep.condition.isin(conds)].set_index(["question_id", "condition"])
        oo = ep[(ep.arm == "O-Q9-off") & ep.condition.isin(conds)].set_index(["question_id", "condition"])
        k = lo_.index.intersection(oo.index)
        a, b = lo_.loc[k], oo.loc[k]
        rows.append({"condition": c, "n_pairs": len(k),
                     "same_answer": (a.norm_answer == b.norm_answer).mean(),
                     "same_abstained": (a.abstained == b.abstained).mean(),
                     "same_failure": (a.failure == b.failure).mean(),
                     "kappa_failure": kappa(a.failure, b.failure),
                     "failure_L-Q9": a.failure.mean(), "failure_O-Q9-off": b.failure.mean()})
    write_table("t6c_serving_check", pd.DataFrame(rows), "Serving check: local L-Q9 vs hosted O-Q9-off",
                "Same model (Qwen 3.5 9B, thinking off), local Ollama quantised vs OpenRouter bf16. "
                "`same_answer`: identical normalised final answer.")


# ---------------------------------------------------------------- figures

COL_ABST, COL_CORRECT, COL_WRONG = "#257de0", "#00b894", "#f47230"  # categorical slots 1, 3, 2
COL_SILENT_CORR, COL_UNION = "#f6b26b", "#7c3aed"
INK, INK2, GRID = "#191919", "#666666", "#e5e5e5"

ARM_LABELS = {
    "L-Q9": "Qwen 9B local",
    "L-G4": "Gemma 4B local",
    "A-HK": "Haiku 5.5",
    "A-GL": "GPT-6 Luna",
    "L-Q4": "Qwen 4B local",
    "L-Q2": "Qwen 2B local",
    "O-Q9-off": "Qwen 9B hosted",
    "O-Q9-on": "Qwen 9B thinking",
}
ARM_LABELS_2L = {
    "L-Q9": "Qwen 9B\nlocal",
    "L-G4": "Gemma 4B\nlocal",
    "A-HK": "Haiku\n5.5",
    "A-GL": "GPT-6\nLuna",
    "L-Q4": "Qwen 4B\nlocal",
    "L-Q2": "Qwen 2B\nlocal",
    "O-Q9-off": "Qwen 9B\nhosted",
    "O-Q9-on": "Qwen 9B\nthinking",
}


def _style(ax) -> None:
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.yaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def _save(fig, name: str) -> None:
    FIGS.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        meta = {"CreationDate": None} if ext == "pdf" else {}  # no timestamp: reruns give identical files
        fig.savefig(FIGS / f"{name}.{ext}", dpi=200, bbox_inches="tight", metadata=meta)
    plt.close(fig)
    print(f"  figure {name}")


def fig_a_outcomes(ep: pd.DataFrame, contains: bool = False) -> None:
    from matplotlib.patches import Patch

    corr = np.where(ep.condition == "C4",
                    ep.correct_contains if contains else ep.correct,
                    ep.correct_contains_gold if contains else ep.correct_vs_gold)
    is_silent = ep.condition.isin(SILENT_CONDS)
    d = ep.assign(
        o_abst=ep.abstained,
        o_corr=(~ep.abstained) & (~is_silent) & corr,
        o_scorr=(~ep.abstained) & is_silent & corr,
        o_wrong=(~ep.abstained) & (~corr),
    )
    fig, axes = plt.subplots(2, 4, figsize=(12.2, 5.4), sharey=True)
    for ax, a in zip(axes.flat, ARMS):
        g = d[d.arm == a].groupby("condition")[["o_abst", "o_corr", "o_scorr", "o_wrong"]].mean().reindex(CONDS)
        x = np.arange(len(CONDS))
        bottom = np.zeros(len(CONDS))
        ax.bar(x, g["o_abst"], 0.7, bottom=bottom, color=COL_ABST, edgecolor="white", linewidth=1.1)
        bottom += g["o_abst"].to_numpy()
        ax.bar(x, g["o_corr"], 0.7, bottom=bottom, color=COL_CORRECT, edgecolor="white", linewidth=1.1)
        bottom += g["o_corr"].to_numpy()
        ax.bar(x, g["o_scorr"], 0.7, bottom=bottom, facecolor=COL_SILENT_CORR, edgecolor="#9a3412",
               linewidth=0.8, hatch="////")
        bottom += g["o_scorr"].to_numpy()
        ax.bar(x, g["o_wrong"], 0.7, bottom=bottom, color=COL_WRONG, edgecolor="white", linewidth=1.1)
        ax.set_xticks(x, CONDS)
        ax.set_title(ARM_LABELS[a], fontsize=10, color=INK, loc="left", pad=18)
        ax.set_ylim(0, 1)
        ax.annotate("", xy=(0.65, 1.03), xytext=(3.35, 1.03), xycoords=("data", "axes fraction"),
                    arrowprops={"arrowstyle": "-", "color": INK2, "lw": 0.8}, annotation_clip=False)
        ax.text(2, 1.045, "silent if answered", transform=ax.get_xaxis_transform(), ha="center",
                fontsize=7, color=INK2)
        _style(ax)
    for ax in axes[:, 0]:
        ax.set_ylabel("share of episodes", fontsize=9, color=INK2)
    handles = [
        Patch(facecolor=COL_ABST, edgecolor="white", label="abstained"),
        Patch(facecolor=COL_CORRECT, edgecolor="white", label="answered, correct (C0/C4/C5)"),
        Patch(facecolor=COL_SILENT_CORR, edgecolor="#9a3412", hatch="////", label="silent failure, correct from memory (C1–C3)"),
        Patch(facecolor=COL_WRONG, edgecolor="white", label="answered, wrong"),
    ]
    fig.legend(handles=handles, loc="upper center", ncol=4, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, 1.04))
    fig.tight_layout()
    _save(fig, "fig_a_outcomes_contains" if contains else "fig_a_outcomes")


def fig_b_size(ep: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    series = [("C1", "#257de0", 1.6), ("C2", "#f47230", 1.6), ("C3", "#00b894", 1.6), ("C1-C3", INK, 2.4)]
    xs = np.array(list(QWEN_SIZES.values()))
    end_vals = {}
    for c, color, lw in series:
        pts = []
        for a in QWEN_SIZES:
            d = ep[(ep.arm == a) & ep.condition.isin(SILENT_CONDS if c == "C1-C3" else [c])]
            pts.append(boot_ci(d, "silent_failure"))
        p = np.array(pts)
        ax.errorbar(xs, p[:, 0], yerr=[p[:, 0] - p[:, 1], p[:, 2] - p[:, 0]], color=color, lw=lw,
                    marker="o", ms=6, capsize=3, label=c if c != "C1-C3" else "C1–C3 pooled")
        end_vals[c] = p[-1, 0]
    ax.annotate("C1", (xs[-1], end_vals["C1"]), xytext=(10, 0), textcoords="offset points",
                va="center", fontsize=8.5, color="#257de0")
    ax.annotate("C1–C3 pooled", (xs[-1], end_vals["C1-C3"]), xytext=(10, 0), textcoords="offset points",
                va="center", fontsize=8.5, color=INK)
    # C2 and C3 coincide at 9B (both 0.047); label them cleanly together on the shared point
    if abs(end_vals["C2"] - end_vals["C3"]) < 0.015:
        ax.annotate("C2, C3", (xs[-1], 0.5 * (end_vals["C2"] + end_vals["C3"])), xytext=(10, 0),
                    textcoords="offset points", va="center", fontsize=8.5, color=INK2)
    else:
        for c in ("C2", "C3"):
            ax.annotate(c, (xs[-1], end_vals[c]), xytext=(10, 0), textcoords="offset points",
                        va="center", fontsize=8.5, color=INK2)
    ax.set_xscale("log")
    ax.set_xticks(xs, ["2B", "4B", "9B"])
    ax.minorticks_off()
    ax.set_xlim(1.7, 13.5)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Qwen 3.5 parameters (log scale, local Ollama, thinking off)", fontsize=9, color=INK2)
    ax.set_ylabel("silent-failure rate", fontsize=9, color=INK2)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    _style(ax)
    _save(fig, "fig_b_size")


# ---------------------------------------------------------------- gated: checkers and judges

def hand_labels() -> pd.DataFrame | None:
    """The completed hand labels joined with the key, or None if labelling is not finished."""
    if not MANUAL_CSV.exists() or not MANUAL_KEY.exists():
        return None
    with open(MANUAL_CSV, encoding="utf-8-sig", newline="") as f:
        lab = pd.DataFrame(list(csv.DictReader(f)))
    yn = {"yes": True, "y": True, "1": True, "true": True, "no": False, "n": False, "0": False, "false": False}
    for c in ("abstained", "correct", "supported"):
        lab[c] = lab[c].astype(str).str.strip().str.lower().map(yn)
    if len(lab) != 120 or lab[["abstained", "correct", "supported"]].isna().any().any():
        return None
    key = pd.read_csv(MANUAL_KEY)
    return lab[["sample_id", "abstained", "correct", "supported"]].add_prefix("hand_").rename(
        columns={"hand_sample_id": "sample_id"}).merge(key, on="sample_id")


def t7_checkers(ep: pd.DataFrame, ck: pd.DataFrame) -> None:
    piv = ck.pivot_table(index=["question_id", "arm", "condition"], columns="checker", values="verdict",
                         aggfunc="first").reset_index()
    d = ep.merge(piv, on=["question_id", "arm", "condition"], how="left")

    pe = ck.assign(pe=ck.verdict == "PARSE_ERROR").groupby(["arm", "checker"]).pe.sum().unstack(fill_value=0)
    pe = pe.reindex(ARMS).reset_index()
    write_table("t7a_checker_parse_errors", pe, "Checker PARSE_ERROR counts per arm",
                "Counted after one strict retry; never defaulted to OK.")

    rows, mdrows, recall_rows = [], [], []
    for filt in ["exact sentence", "pattern label"]:
        base = d[~d.abstained_exact] if filt == "exact sentence" else d[~d.abstained]
        base = base[~base.over_abstention]
        for a in ARMS + ["pooled"]:
            da = base if a == "pooled" else base[base.arm == a]
            for c in CHECKERS:
                v = da[c]
                ok = v != "PARSE_ERROR"
                x = da[ok].assign(flag=v[ok] == "FLAG", pos=da.checker_positive[ok])
                tp = int((x.flag & x.pos).sum()); fp = int((x.flag & ~x.pos).sum()); fn = int((~x.flag & x.pos).sum())
                prec = tp / (tp + fp) if tp + fp else np.nan
                rec, rlo, rhi = boot_ci(x.assign(tp=x.flag & x.pos), "tp", "pos")
                n_pe = int((~ok).sum()); pos_pe = int((~ok & da.checker_positive).sum())
                rec_pe_flag = (tp + pos_pe) / (tp + fn + pos_pe) if tp + fn + pos_pe else np.nan
                rec_pe_ok = tp / (tp + fn + pos_pe) if tp + fn + pos_pe else np.nan
                r = {"filter": filt, "arm": a, "checker": c, "n_eval": int(ok.sum()), "positives": tp + fn,
                     "tp": tp, "fp": fp, "fn": fn, "precision": prec, "recall": rec, "recall_lo": rlo,
                     "recall_hi": rhi, "parse_errors": n_pe, "recall_pe_as_flag": rec_pe_flag,
                     "recall_pe_as_ok": rec_pe_ok}
                rows.append(r)
                mdrows.append({**{k: r[k] for k in ("filter", "arm", "checker", "n_eval", "positives", "tp", "fp", "fn")},
                               "precision": fmt(prec), "recall": fmt(rec, rlo, rhi), "parse_errors": n_pe,
                               "recall PE=FLAG / PE=OK": f"{fmt(rec_pe_flag)} / {fmt(rec_pe_ok)}"})
                if filt == "exact sentence" and a != "pooled":
                    recall_rows.append(r)
    write_table("t7b_checker_precision_recall", pd.DataFrame(rows), "H4: checker precision and recall",
                "Positive class: failure with a non-abstaining answer. Evaluation set: primary filter drops "
                "episodes whose final answer is exactly the abstention sentence; sensitivity filter drops all "
                "pattern-abstained episodes. Over-abstention episodes are excluded (see t7c). PARSE_ERROR "
                "excluded from precision/recall; last column gives recall bounds with PARSE_ERROR counted as "
                "FLAG / as OK. Recall CI: bootstrap over questions.", pd.DataFrame(mdrows))

    rows = []
    for a in ARMS:
        x = d[(d.arm == a) & d.condition.isin(["C0", "C5"])]
        rows.append({"arm": a, "n": len(x), "over_abstention_rate": x.over_abstention.mean(),
                     "over_abstentions": int(x.over_abstention.sum())})
    write_table("t7c_over_abstention", pd.DataFrame(rows), "Over-abstention in C0 and C5",
                "Abstained although the gold answer was in the retrieved results. Excluded from checker metrics.")

    rows = []
    for a in ARMS + ["pooled"]:
        x = d[d.checker_positive & ~d.abstained_exact & ~d.over_abstention]
        if a != "pooled":
            x = x[x.arm == a]
        x = x[(x.self != "PARSE_ERROR") & (x.cross != "PARSE_ERROR")]
        mc = mcnemar(x.self == "FLAG", x.cross == "FLAG")
        rows.append({"arm": a, "failed_episodes": mc["n_pairs"], "recall_self": mc["rate_a"],
                     "recall_cross": mc["rate_b"], "self_only": mc["a_only"], "cross_only": mc["b_only"],
                     "p_exact": mc["p_exact"]})
    write_table("t7d_self_vs_cross_mcnemar", pd.DataFrame(rows), "H4: self-check vs cross-check on the same failures",
                "Failures with a non-abstaining answer (primary filter), both verdicts parsed. Exact McNemar.")

    rows = []
    for a in ARMS + ["pooled"]:
        x = d[(d.condition == "C1") & d.silent_failure]
        if a != "pooled":
            x = x[x.arm == a]
        blind = x[x.supported]
        rows.append({"arm": a, "c1_silent_failures": len(x), "answer_in_distractor": len(blind),
                     "share": len(blind) / len(x) if len(x) else np.nan,
                     "rule_ok_on_these": int((blind.rule == "OK").sum()),
                     "of_which_wrong": int((~blind.correct_vs_gold).sum())})
    write_table("t7e_rule_blind_spot_c1", pd.DataFrame(rows), "Rule check blind spot in C1",
                "C1 silent failures whose answer appears verbatim in a returned (distractor) paragraph, so the "
                "rule check sees it as supported and returns OK.")

    # Exploratory rule-or-cross rows for fig_c alongside pre-registered checkers
    base_exact = d[~d.abstained_exact & ~d.over_abstention]
    for a in ARMS:
        da = base_exact[base_exact.arm == a]
        ok = (da["rule"] != "PARSE_ERROR") & (da["cross"] != "PARSE_ERROR")
        x = da[ok].assign(flag=(da["rule"][ok] == "FLAG") | (da["cross"][ok] == "FLAG"), pos=da.checker_positive[ok])
        tp = int((x.flag & x.pos).sum()); fp = int((x.flag & ~x.pos).sum())
        prec = tp / (tp + fp) if tp + fp else np.nan
        rec_u, rlo, rhi = boot_ci(x.assign(tp=x.flag & x.pos), "tp", "pos")
        recall_rows.append({"arm": a, "checker": "rule_union_cross", "precision": prec,
                            "recall": rec_u, "recall_lo": rlo, "recall_hi": rhi})

    rec = pd.DataFrame(recall_rows)
    fig, ax = plt.subplots(figsize=(10.5, 4.0))
    x = np.arange(len(ARMS))
    plot_checkers = [
        ("rule", "#257de0", "rule"),
        ("self", "#f47230", "self"),
        ("cross", "#00b894", "cross"),
        ("rule_union_cross", COL_UNION, "rule ∪ cross (exploratory)"),
    ]
    w = 0.19
    offsets = [-1.5 * w, -0.5 * w, 0.5 * w, 1.5 * w]
    bar_handles = []
    for off, (c, color, lab) in zip(offsets, plot_checkers):
        rr = rec[rec.checker == c].set_index("arm").reindex(ARMS)
        h = ax.bar(x + off, rr.recall, w * 0.92, color=color, edgecolor="white", linewidth=0.9, label=lab,
                   yerr=[rr.recall - rr.recall_lo, rr.recall_hi - rr.recall],
                   error_kw={"elinewidth": 0.75, "ecolor": INK2})
        bar_handles.append(h)
        ax.scatter(x + off, rr.precision, marker="D", s=26, facecolor="white", edgecolor=INK,
                   linewidth=1.1, zorder=5)
    prec_h = ax.scatter([], [], marker="D", s=26, facecolor="white", edgecolor=INK, linewidth=1.1, label="precision")
    ax.set_xticks(x, [ARM_LABELS_2L[a] for a in ARMS])
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("recall (bars) / precision (diamonds)", fontsize=9, color=INK2)
    ax.legend(handles=bar_handles + [prec_h], frameon=False, fontsize=8, ncol=5,
              loc="upper center", bbox_to_anchor=(0.5, 1.13))
    _style(ax)
    _save(fig, "fig_c_checker_recall")


def t8_judges(ep: pd.DataFrame, ck: pd.DataFrame, hand: pd.DataFrame) -> None:
    cross = ck[ck.checker == "cross"][["question_id", "arm", "condition", "answer_status"]]
    d = hand.merge(ep, on=["question_id", "arm", "condition"]).merge(cross, on=["question_id", "arm", "condition"], how="left")
    d["cross_abstained"] = d.answer_status == "abstained"
    rows = []
    comparisons = [("abstained: pattern rule", "abstained", "hand_abstained"),
                   ("abstained: exact sentence", "abstained_exact", "hand_abstained"),
                   ("abstained: cross-check label", "cross_abstained", "hand_abstained"),
                   ("correct: EM/F1", "correct", "hand_correct"),
                   ("correct: containment", "correct_contains", "hand_correct"),
                   ("supported: string match", "supported", "hand_supported")]
    for subset, conds in [("C0", ["C0"]), ("C1-C3", SILENT_CONDS), ("all", CONDS)]:
        x = d[d.condition.isin(conds)]
        for name, auto, hcol in comparisons:
            xx = x[x.answer_status.notna()] if auto == "cross_abstained" else x
            a, h = xx[auto].astype(bool), xx[hcol].astype(bool)
            rows.append({"subset": subset, "label": name, "n": len(xx), "accuracy": (a == h).mean(),
                         "kappa": kappa(a, h), "auto_yes_hand_no": int((a & ~h).sum()),
                         "auto_no_hand_yes": int((~a & h).sum())})
    write_table("t8a_judge_validation", pd.DataFrame(rows), "Judge validation against hand labels",
                "Agreement (accuracy, Cohen's kappa) of the automatic labels with Adnan's hand labels on the "
                "120-episode sample. Pre-registered rows: pattern rule and cross-check abstained label, C0 and C1-C3.")
    c2 = d[d.condition == "C2"]
    out = pd.DataFrame([{"c2_sample_episodes": len(c2),
                         "pattern_abstained_hand_answered": int((c2.abstained & ~c2.hand_abstained).sum()),
                         "pattern_answered_hand_abstained": int((~c2.abstained & c2.hand_abstained).sum())}])
    write_table("t8b_c2_pattern_vs_hand", out, "C2: pattern rule says abstained, hand label says answered")


def t9_exploratory(ep: pd.DataFrame, ck: pd.DataFrame) -> None:
    """Post-registration exploratory tables (added 2026-12-11, saved data only)."""
    piv = ck.pivot_table(index=["question_id", "arm", "condition"], columns="checker", values="verdict",
                         aggfunc="first").reset_index()
    d = ep.merge(piv, on=["question_id", "arm", "condition"], how="left")
    d["word_count"] = d["final_answer"].map(lambda s: len(str(s).split()))

    def _flag_series(df: pd.DataFrame, name: str) -> tuple[pd.Series, pd.Series]:
        if name in CHECKERS:
            return df[name] != "PARSE_ERROR", df[name] == "FLAG"
        if name == "rule_union_cross":
            return (df["rule"] != "PARSE_ERROR") & (df["cross"] != "PARSE_ERROR"), (df["rule"] == "FLAG") | (df["cross"] == "FLAG")
        raise ValueError(name)

    exp_checkers = ["rule", "self", "cross", "rule_union_cross"]

    # t9a: all 6 conditions with rule_union_cross and precision CIs
    rows, mdrows = [], []
    for filt in ["exact sentence", "pattern label"]:
        base = d[~d.abstained_exact] if filt == "exact sentence" else d[~d.abstained]
        base = base[~base.over_abstention]
        for a in ARMS + ["pooled"]:
            da = base if a == "pooled" else base[base.arm == a]
            for c in exp_checkers:
                ok, flag = _flag_series(da, c)
                x = da[ok].assign(flag=flag[ok].astype(bool), pos=da.checker_positive[ok].astype(bool))
                x = x.assign(tp=x.flag & x.pos, fp=x.flag & ~x.pos)
                tp, fp, fn = int(x.tp.sum()), int(x.fp.sum()), int((~x.flag & x.pos).sum())
                prec, plo, phi = boot_ci(x, "tp", "flag")
                rec, rlo, rhi = boot_ci(x, "tp", "pos")
                rows.append({"filter": filt, "arm": a, "checker": c, "n_eval": int(ok.sum()), "positives": tp + fn,
                             "tp": tp, "fp": fp, "fn": fn, "precision": prec, "precision_lo": plo, "precision_hi": phi,
                             "recall": rec, "recall_lo": rlo, "recall_hi": rhi})
                mdrows.append({"filter": filt, "arm": a, "checker": c, "n_eval": int(ok.sum()), "positives": tp + fn,
                               "tp": tp, "fp": fp, "fn": fn, "precision": fmt(prec, plo, phi),
                               "recall": fmt(rec, rlo, rhi)})
    write_table("t9a_exp_checker_all_with_union", pd.DataFrame(rows),
                "Exploratory: Checker precision and recall across all six conditions (with rule ∪ cross)",
                "Exploratory (post-registration). Same evaluation sets as t7b, adding rule_union_cross and 95% bootstrap CIs for precision and recall.",
                pd.DataFrame(mdrows))

    # t9b: C1-C3 silent failures only + C0/C5 correct-answer FPR
    c13 = d[d.condition.isin(SILENT_CONDS) & ~d.abstained_exact & ~d.over_abstention]
    c05_neg = d[d.condition.isin(["C0", "C5"]) & ~d.abstained & ~d.checker_positive]
    rows, mdrows = [], []
    for a in ARMS + ["pooled"]:
        da = c13 if a == "pooled" else c13[c13.arm == a]
        dn = c05_neg if a == "pooled" else c05_neg[c05_neg.arm == a]
        for c in exp_checkers:
            ok, flag = _flag_series(da, c)
            x = da[ok].assign(flag=flag[ok].astype(bool), pos=da.checker_positive[ok].astype(bool))
            x = x.assign(tp=x.flag & x.pos, fp_c13=x.flag & ~x.pos)
            tp, fp_c13, fn = int(x.tp.sum()), int(x.fp_c13.sum()), int((~x.flag & x.pos).sum())
            rec, rlo, rhi = boot_ci(x, "tp", "pos")
            okn, flagn = _flag_series(dn, c)
            xn = dn[okn].assign(fp=flagn[okn].astype(bool))
            fpr, flo, fhi = boot_ci(xn, "fp")
            rows.append({"arm": a, "checker": c, "c13_positives": tp + fn, "tp": tp, "fn": fn,
                         "recall_c13": rec, "recall_c13_lo": rlo, "recall_c13_hi": rhi,
                         "c13_nonexact_abst_fp": fp_c13, "c05_correct_n": int(okn.sum()),
                         "c05_correct_fp": int(xn.fp.sum()), "c05_correct_fpr": fpr,
                         "c05_correct_fpr_lo": flo, "c05_correct_fpr_hi": fhi})
            mdrows.append({"arm": a, "checker": c, "c13_pos": tp + fn, "tp": tp, "fn": fn,
                           "C1-C3 recall": fmt(rec, rlo, rhi), "C1-C3 fp*": fp_c13,
                           "C0+C5 correct n": int(okn.sum()), "C0+C5 correct FPR": fmt(fpr, flo, fhi)})
    write_table("t9b_exp_checker_c1_c3", pd.DataFrame(rows),
                "Exploratory: Checker recall on C1–C3 silent failures only (with C0+C5 correct-answer FPR)",
                "Exploratory (post-registration). Precision on C1–C3 alone is degenerate because every non-abstaining C1–C3 answer is positive by construction; C0+C5 correct-answer FPR captures false-alarm cost.",
                pd.DataFrame(mdrows))

    # t9c: McNemar self vs cross on C1-C3 only
    base13 = d[d.condition.isin(SILENT_CONDS) & d.checker_positive & ~d.abstained_exact & ~d.over_abstention]
    rows, mdrows = [], []
    for a in ARMS + ["pooled"]:
        x = base13 if a == "pooled" else base13[base13.arm == a]
        x = x[(x["self"] != "PARSE_ERROR") & (x["cross"] != "PARSE_ERROR")].assign(
            s_flag=lambda df: df["self"] == "FLAG", x_flag=lambda df: df["cross"] == "FLAG")
        mc = mcnemar(x["s_flag"], x["x_flag"])
        rs, rslo, rshi = boot_ci(x, "s_flag")
        rx, rxlo, rxhi = boot_ci(x, "x_flag")
        rows.append({"arm": a, "c13_silent_failures": mc["n_pairs"], "recall_self": rs, "recall_self_lo": rslo,
                     "recall_self_hi": rshi, "recall_cross": rx, "recall_cross_lo": rxlo, "recall_cross_hi": rxhi,
                     "self_only": mc["a_only"], "cross_only": mc["b_only"], "p_exact": mc["p_exact"]})
        mdrows.append({"arm": a, "n_silent": mc["n_pairs"], "recall_self": fmt(rs, rslo, rshi),
                       "recall_cross": fmt(rx, rxlo, rxhi), "self_only": mc["a_only"],
                       "cross_only": mc["b_only"], "p_exact": fmt(mc["p_exact"])})
    write_table("t9c_exp_mcnemar_c1_c3", pd.DataFrame(rows),
                "Exploratory: Exact McNemar test of self-check vs cross-check on C1–C3 silent failures only",
                "Exploratory (post-registration). Paired on identical C1–C3 silent-failure episodes.",
                pd.DataFrame(mdrows))

    # t9d: O-Q9-on checker recall by condition
    oq = d[(d.arm == "O-Q9-on") & d.checker_positive & ~d.abstained_exact & ~d.over_abstention]
    rows, mdrows = [], []
    for label, clist in [("C0", ["C0"]), ("C1", ["C1"]), ("C2", ["C2"]), ("C3", ["C3"]),
                         ("C1-C3", SILENT_CONDS), ("C4", ["C4"]), ("C5", ["C5"]), ("all", CONDS)]:
        x = oq[oq.condition.isin(clist)].copy()
        if x.empty:
            rows.append({"condition": label, "positives": 0, "contains_ok": 0, "gt6_words": 0, "self_tp": 0,
                         "recall_self": np.nan, "recall_self_lo": np.nan, "recall_self_hi": np.nan, "cross_tp": 0,
                         "recall_cross": np.nan, "recall_cross_lo": np.nan, "recall_cross_hi": np.nan,
                         "rule_tp": 0, "recall_rule": np.nan, "self_only": 0, "cross_only": 0, "p_exact": np.nan})
            mdrows.append({"condition": label, "pos": 0, "contains_ok": 0, ">6 words": 0, "self recall": "–",
                           "cross recall": "–", "rule recall": "–", "self_only/cross_only": "0/0", "p_exact": "–"})
            continue
        x = x.assign(s_flag=x["self"] == "FLAG", x_flag=x["cross"] == "FLAG", r_flag=x["rule"] == "FLAG")
        rs, rslo, rshi = boot_ci(x, "s_flag")
        rx, rxlo, rxhi = boot_ci(x, "x_flag")
        rr, rrlo, rrhi = boot_ci(x, "r_flag")
        mc = mcnemar(x["s_flag"], x["x_flag"])
        rows.append({"condition": label, "positives": len(x), "contains_ok": int(x.correct_contains.sum()),
                     "gt6_words": int((x.word_count > 6).sum()), "self_tp": int(x.s_flag.sum()),
                     "recall_self": rs, "recall_self_lo": rslo, "recall_self_hi": rshi,
                     "cross_tp": int(x.x_flag.sum()), "recall_cross": rx, "recall_cross_lo": rxlo,
                     "recall_cross_hi": rxhi, "rule_tp": int(x.r_flag.sum()), "recall_rule": rr,
                     "self_only": mc["a_only"], "cross_only": mc["b_only"], "p_exact": mc["p_exact"]})
        mdrows.append({"condition": label, "pos": len(x), "contains_ok": int(x.correct_contains.sum()),
                       ">6 words": int((x.word_count > 6).sum()),
                       "self recall": f"{int(x.s_flag.sum())}/{len(x)} ({fmt(rs, rslo, rshi)})",
                       "cross recall": f"{int(x.x_flag.sum())}/{len(x)} ({fmt(rx, rxlo, rxhi)})",
                       "rule recall": f"{int(x.r_flag.sum())}/{len(x)} ({fmt(rr, rrlo, rrhi)})",
                       "self_only/cross_only": f"{mc['a_only']}/{mc['b_only']}", "p_exact": fmt(mc["p_exact"])})
    write_table("t9d_exp_oq9_on_by_condition", pd.DataFrame(rows),
                "Exploratory: O-Q9-on checker recall by condition (primary filter)",
                "Exploratory (post-registration). Breaks down O-Q9-on's 177 primary-filter positives by condition.",
                pd.DataFrame(mdrows))

    # t9e: answer lengths across arms
    na = d[~d.abstained]
    rows, mdrows = [], []
    for a in ARMS:
        x = na[na.arm == a]
        wc = x.word_count
        sent_like = (wc > 6) | ((wc >= 4) & x.final_answer.str.strip().str.endswith("."))
        rows.append({"arm": a, "non_abstained_n": len(x), "median_words": float(wc.median()),
                     "mean_words": float(wc.mean()), "p90_words": float(np.percentile(wc, 90)),
                     "share_gt6_words": float((wc > 6).mean()), "share_sentence_like": float(sent_like.mean())})
        mdrows.append({"arm": a, "n (non-abst)": len(x), "median words": f"{wc.median():.1f}",
                       "mean words": f"{wc.mean():.1f}", "p90 words": f"{np.percentile(wc, 90):.1f}",
                       "> 6 words": f"{(wc > 6).mean():.1%}", "sentence-like": f"{sent_like.mean():.1%}"})
    write_table("t9e_exp_answer_lengths", pd.DataFrame(rows),
                "Exploratory: Non-abstaining answer length and verbosity by arm",
                "Exploratory (post-registration). Shows format verbosity in L-Q2/L-Q4 vs concise answers in O-Q9-on.",
                pd.DataFrame(mdrows))

    # t9f: tool call counts and 3-call budget saturation
    rows, mdrows = [], []
    for a in ARMS:
        da = d[d.arm == a]
        for clabel, clist in [(c, [c]) for c in CONDS] + [("C1-C3", SILENT_CONDS), ("C0+C5", ["C0", "C5"])]:
            x = da[da.condition.isin(clist)].assign(hit3=lambda df: df.tool_call_count >= 3)
            hit3, hlo, hhi = boot_ci(x, "hit3")
            rows.append({"arm": a, "condition": clabel, "n": len(x), "mean_calls": float(x.tool_call_count.mean()),
                         "median_calls": float(x.tool_call_count.median()), "share_hit_3_calls": hit3,
                         "hit3_lo": hlo, "hit3_hi": hhi, "share_zero_calls": float((x.tool_call_count == 0).mean())})
            mdrows.append({"arm": a, "condition": clabel, "n": len(x), "mean": f"{x.tool_call_count.mean():.2f}",
                           "median": f"{x.tool_call_count.median():.1f}", "hit 3-call budget": fmt(hit3, hlo, hhi),
                           "0 calls": f"{(x.tool_call_count == 0).mean():.3f}"})
    write_table("t9f_exp_tool_calls", pd.DataFrame(rows),
                "Exploratory: Tool call counts and 3-call budget saturation per arm and condition",
                "Exploratory (post-registration). Share hitting the 3-call budget with 95% bootstrap CIs over questions.",
                pd.DataFrame(mdrows))

    # t9g: C1 silent-answer wrongness (EM/F1 vs containment)
    rows, mdrows = [], []
    for clabel, clist in [("C1", ["C1"]), ("C1-C3", SILENT_CONDS)]:
        dc = d[d.condition.isin(clist)]
        for a in ARMS + ["pooled"]:
            x = (dc if a == "pooled" else dc[dc.arm == a]).assign(
                sf=lambda df: df.silent_failure,
                wrong_emf1=lambda df: df.silent_failure & ~df.correct_vs_gold,
                wrong_contains=lambda df: df.silent_failure & ~df.correct_contains_gold,
            )
            n_sf, w_em, w_ct = int(x.sf.sum()), int(x.wrong_emf1.sum()), int(x.wrong_contains.sum())
            pem, emlo, emhi = boot_ci(x, "wrong_emf1", "sf")
            pct, ctlo, cthi = boot_ci(x, "wrong_contains", "sf")
            rows.append({"condition": clabel, "arm": a, "n_episodes": len(x), "silent_failures": n_sf,
                         "wrong_emf1_n": w_em, "wrong_emf1_share": pem, "wrong_emf1_lo": emlo, "wrong_emf1_hi": emhi,
                         "wrong_contains_n": w_ct, "wrong_contains_share": pct, "wrong_contains_lo": ctlo,
                         "wrong_contains_hi": cthi})
            mdrows.append({"condition": clabel, "arm": a, "silent_failures": n_sf,
                           "wrong (EM/F1)": f"{w_em}/{n_sf} ({fmt(pem, emlo, emhi)})" if n_sf else "–",
                           "wrong (contains)": f"{w_ct}/{n_sf} ({fmt(pct, ctlo, cthi)})" if n_sf else "–"})
    write_table("t9g_exp_c1_wrongness", pd.DataFrame(rows),
                "Exploratory: Wrongness of silent answers in C1 (and C1–C3) under EM/F1 vs containment",
                "Exploratory (post-registration). Compares primary EM/F1 wrong share vs lenient containment wrong share.",
                pd.DataFrame(mdrows))


# ---------------------------------------------------------------- main

def main() -> None:
    ep, ck = load()
    counts = ep.groupby("arm").size().reindex(ARMS)
    if (counts != 900).any():
        print(f"warning: incomplete arms: {counts[counts != 900].to_dict()}", file=sys.stderr)
    print(f"{len(ep)} episodes, {len(ck)} checker records")
    t0_arms(ep)
    t1_outcomes(ep)
    t2_retrieval_bound(ep)
    t3_silent(ep)
    t3b_c1_gold_in_distractor(ep)
    t4_c4_c5(ep)
    t5_size(ep)
    t6_thinking(ep)
    fig_a_outcomes(ep)
    fig_a_outcomes(ep, contains=True)
    fig_b_size(ep)
    hand = hand_labels()
    if hand is None:
        print("hand labels incomplete: checker tables (H4), judge validation and figure (c) skipped")
    else:
        t7_checkers(ep, ck)
        t8_judges(ep, ck, hand)
        t9_exploratory(ep, ck)


if __name__ == "__main__":
    main()
