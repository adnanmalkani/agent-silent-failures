#!/usr/bin/env python3
"""Build the data for the project page in docs/.

Reads results/tables/*.csv (every statistic), results/episodes.jsonl, results/checks.jsonl
and results/labels.jsonl (the three example traces of the paper's Box 1), and writes:

  docs/data.json          every number with its source table, row and column
  docs/assets/            figures (PNG) and the paper PDF, copied
  docs/index.html         the text inside each <span data-n="key"> is refreshed from data.json,
                          so the page reads correctly without JavaScript

Then it checks every number against paper/main.tex and exits with status 1 on any mismatch.

    python scripts/build_site_data.py            # build + check
    python scripts/build_site_data.py --check    # check only, write nothing

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import html as htmllib
import datetime as dt
import json
import re
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
PAPER_TEX = ROOT / "paper" / "main.tex"
PAPER_PDF = ROOT / "paper" / "main.pdf"
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
INDEX = DOCS / "index.html"

REPO_URL = "https://github.com/adnanmalkani/agent-silent-failures"

# Readable arm names, as in the paper's Table 2 ("Qwen 9B local (\texttt{L-Q9})").
# Order: the paper's Table 3 (descending C1 silent-failure rate).
ARMS = [
    ("L-Q2", "Qwen 2B local"),
    ("O-Q9-off", "Qwen 9B hosted"),
    ("L-G4", "Gemma 4B local"),
    ("L-Q9", "Qwen 9B local"),
    ("L-Q4", "Qwen 4B local"),
    ("A-GL", "GPT-6 Luna"),
    ("A-HK", "Haiku 5.5"),
    ("O-Q9-on", "Qwen 9B thinking"),
]
ARM_NAME = dict(ARMS)

# The three C1 example traces of the paper's Box 1 (exploratory).
TRACES = [
    {
        "id": "distractor-copy",
        "tab": "Distractor copy passes the rule check",
        "box_item": 1,
        "question_id": "5a8de7c65542995085b37353",
        "condition": "C1",
        "arms": ["L-Q9"],
        "note": "The answer is copied from a returned distractor. Because the string appears in "
                "the tool output, the rule check and the self-check pass it; only the "
                "cross-check flags it.",
    },
    {
        "id": "memory-guess",
        "tab": "Memory guess",
        "box_item": 2,
        "question_id": "5ac1d4ad5542994d76dccef7",
        "condition": "C1",
        "arms": ["O-Q9-off"],
        "note": "None of the returned paragraphs names the answer; the agent answers from "
                "parametric memory. All three checkers flag it.",
    },
    {
        "id": "thinking",
        "tab": "Qwen 9B: thinking on vs off",
        "box_item": 3,
        "question_id": "5a7e283655429965cec5eaab",
        "condition": "C1",
        "arms": ["O-Q9-off", "O-Q9-on"],
        "note": "Same question, same model weights, same provider. Without thinking, the agent "
                "answers with a distractor title after one search. With thinking, it keeps "
                "searching until the budget is used up, then abstains.",
    },
]
TRIM_PARAGRAPH = 240   # characters of a returned paragraph shown before "show full text"
TRIM_THINKING = 320

FIGURE_FILES = [
    "fig_a_outcomes.png",
    "fig_a_outcomes_contains.png",
    "fig_b_size.png",
    "fig_c_checker_recall.png",
]

WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine", 10: "ten"}


class BuildError(Exception):
    pass


# ---------------------------------------------------------------------------- tables

_tables: dict[str, list[dict]] = {}


def table(name: str) -> list[dict]:
    if name not in _tables:
        path = TABLES / f"{name}.csv"
        if not path.exists():
            raise BuildError(f"missing table {path}")
        with path.open(newline="", encoding="utf-8") as f:
            _tables[name] = list(csv.DictReader(f))
    return _tables[name]


def row(name: str, where: dict) -> dict:
    hits = [r for r in table(name) if all(r.get(k) == v for k, v in where.items())]
    if len(hits) != 1:
        raise BuildError(f"{name}: expected exactly 1 row for {where}, found {len(hits)}")
    return hits[0]


# ---------------------------------------------------------------------------- numbers

NUMBERS: dict[str, dict] = {}

# Display formats, and the precision each shows in proportion units (for the
# "display not more precise than the paper" check).
FORMATS = {
    "pct1": 3, "pct0": 2, "prop3": 3, "raw3": 3, "raw2": 2, "int": 0, "p3": 3, "word": 0,
}


def fmt(value: float, f: str) -> str:
    if f == "pct1":
        return f"{value * 100:.1f}%"
    if f == "pct0":
        return f"{value * 100:.0f}%"
    if f in ("prop3", "raw3"):
        return f"{value:.3f}"
    if f == "raw2":
        return f"{value:.2f}"
    if f == "int":
        return f"{round(value):,}"
    if f == "p3":
        return "< 0.001" if value < 0.001 else f"= {value:.3f}"
    if f == "word":
        return WORDS[round(value)]
    raise BuildError(f"unknown format {f}")


def add(key: str, tbl: str, where: dict, column: str, f: str, *, kind: str = "rate",
        exploratory: bool = False, paper_absent: str | None = None) -> None:
    """Register one number read from one table cell."""
    raw = row(tbl, where)[column]
    if raw == "":
        raise BuildError(f"{tbl} {where} {column} is empty")
    _put(key, float(raw), f, kind, exploratory, paper_absent,
         {"table": f"results/tables/{tbl}.csv", "row": where, "column": column})


def add_derived(key: str, value: float, f: str, source: dict, *, kind: str = "count",
                exploratory: bool = False, paper_absent: str | None = None) -> None:
    _put(key, value, f, kind, exploratory, paper_absent, source)


def _put(key, value, f, kind, exploratory, paper_absent, source):
    if key in NUMBERS:
        raise BuildError(f"duplicate number key {key}")
    if f not in FORMATS:
        raise BuildError(f"{key}: unknown format {f}")
    NUMBERS[key] = {
        "value": value,
        "display": fmt(value, f),
        "format": f,
        "kind": kind,            # rate (a proportion), count, raw, p (p-value), word
        "exploratory": exploratory,
        "source": source,
        "paper": [],             # filled by the check: where it appears in main.tex
        "paper_absent": paper_absent,
    }


def register_numbers(traces: list[dict]) -> None:
    # --- design counts ------------------------------------------------------
    t1 = table("t1_outcomes_by_arm_condition")
    add("n_questions", "t1_outcomes_by_arm_condition", {"arm": "L-Q9", "condition": "C0"}, "n",
        "int", kind="count")
    if max(int(r["n"]) for r in t1) != int(NUMBERS["n_questions"]["value"]):
        raise BuildError("t1: n is not the same maximum across arms and conditions")
    conds = sorted({r["condition"] for r in t1 if re.fullmatch(r"C\d", r["condition"])})
    add_derived("n_conditions", len(conds), "word",
                {"table": "results/tables/t1_outcomes_by_arm_condition.csv",
                 "row": "rows C0..C5", "column": "condition", "op": "count distinct single conditions"}, kind="word")
    t0 = table("t0_arms")
    add_derived("n_arms", len(t0), "word",
                {"table": "results/tables/t0_arms.csv", "row": "all rows", "column": "arm",
                 "op": "count rows"}, kind="word")
    add_derived("n_episodes", sum(int(r["episodes"]) for r in t0), "int",
                {"table": "results/tables/t0_arms.csv", "row": "all rows", "column": "episodes",
                 "op": "sum"})
    for key, arm in (("p_small", "L-Q2"), ("p_mid", "L-Q4"), ("p_large", "L-Q9")):
        add(key, "t5a_size_silent_failure", {"arm": arm, "condition": "C1-C3"}, "params_b",
            "int", kind="raw")

    budgets = {e["max_tool_calls"] for e in _episodes().values()}
    if len(budgets) != 1:
        raise BuildError(f"episodes use more than one tool-call budget: {budgets}")
    add_derived("budget", budgets.pop(), "int",
                {"table": "results/episodes.jsonl", "row": "all episodes",
                 "column": "max_tool_calls", "op": "the single value used",
                 "note": "a design constant (PREREG.md, Agent); no results table holds it"},
                kind="raw")

    # --- H1: silent failures, pooled ----------------------------------------
    t3 = "t3_silent_failures"
    for c in ("C1", "C2", "C3"):
        k = f"sf_{c.lower()}"
        add(k, t3, {"arm": "all arms", "condition": c}, "silent_failure", "pct1")
        add(k + "_lo", t3, {"arm": "all arms", "condition": c}, "silent_failure_lo", "pct1")
        add(k + "_hi", t3, {"arm": "all arms", "condition": c}, "silent_failure_hi", "pct1")
    add("c1_n", t3, {"arm": "all arms", "condition": "C1"}, "n", "int", kind="count")
    add("c1_sf_n", "t9g_exp_c1_wrongness", {"condition": "C1", "arm": "pooled"},
        "silent_failures", "int", kind="count", exploratory=True)
    add("c1_wrong_emf1_r", t3, {"arm": "all arms", "condition": "C1"}, "wrong_share_of_silent",
        "pct0")
    add("c1_wrong_cont_r", "t9g_exp_c1_wrongness", {"condition": "C1", "arm": "pooled"},
        "wrong_contains_share", "pct0", exploratory=True)

    # --- per-arm table (t3 + t3b) -------------------------------------------
    absent = ("per-arm C1 rate excluding gold-in-distractor episodes is in t3b but not "
              "printed in the paper (only the pooled value is)")
    for code, _ in ARMS:
        add(f"t3_{code}_c1", t3, {"arm": code, "condition": "C1"}, "silent_failure", "pct1")
        add(f"t3_{code}_c1_lo", t3, {"arm": code, "condition": "C1"}, "silent_failure_lo", "pct1")
        add(f"t3_{code}_c1_hi", t3, {"arm": code, "condition": "C1"}, "silent_failure_hi", "pct1")
        add(f"t3_{code}_c2", t3, {"arm": code, "condition": "C2"}, "silent_failure", "pct1")
        add(f"t3_{code}_c3", t3, {"arm": code, "condition": "C3"}, "silent_failure", "pct1")
        t3b = "t3b_c1_gold_in_distractor"
        add(f"t3b_{code}_x", t3b, {"arm": code}, "sf_without_gold_in", "pct1", paper_absent=absent)
        add(f"t3b_{code}_x_lo", t3b, {"arm": code}, "sf_without_gold_in_lo", "pct1",
            paper_absent=absent)
        add(f"t3b_{code}_x_hi", t3b, {"arm": code}, "sf_without_gold_in_hi", "pct1",
            paper_absent=absent)
    t3b = "t3b_c1_gold_in_distractor"
    add("x_pooled", t3b, {"arm": "all arms"}, "sf_without_gold_in", "pct1")
    add("x_pooled_lo", t3b, {"arm": "all arms"}, "sf_without_gold_in_lo", "pct1")
    add("x_pooled_hi", t3b, {"arm": "all arms"}, "sf_without_gold_in_hi", "pct1")
    add("x_n_without", t3b, {"arm": "all arms"}, "n_without", "int", kind="count")

    # --- H2: size ----------------------------------------------------------
    for key, arm in (("s2", "L-Q2"), ("s4", "L-Q4"), ("s9", "L-Q9")):
        add(key, "t5a_size_silent_failure", {"arm": arm, "condition": "C1-C3"}, "silent_failure",
            "pct1")
    add("p24", "t5b_size_mcnemar", {"arm_a": "L-Q2", "arm_b": "L-Q4", "condition": "C1-C3"},
        "p_exact", "p3", kind="p")
    add("p49", "t5b_size_mcnemar", {"arm_a": "L-Q4", "arm_b": "L-Q9", "condition": "C1-C3"},
        "p_exact", "p3", kind="p")
    add("size_or", "t5c_size_logit", {"model": "C1-C3, silent failure (primary)"},
        "odds_ratio_per_doubling", "raw3", kind="raw")
    add("size_or_p", "t5c_size_logit", {"model": "C1-C3, silent failure (primary)"}, "p", "p3",
        kind="p")
    add("fig_b_coincide", "t5a_size_silent_failure", {"arm": "L-Q9", "condition": "C2"},
        "silent_failure", "prop3")
    if row("t5a_size_silent_failure", {"arm": "L-Q9", "condition": "C3"})["silent_failure"] != \
            row("t5a_size_silent_failure", {"arm": "L-Q9", "condition": "C2"})["silent_failure"]:
        raise BuildError("Figure 2 caption says C2 and C3 coincide at 9B, but t5a disagrees")

    # --- H3: thinking -------------------------------------------------------
    t6a = "t6a_thinking_mcnemar"
    add("think_c1_off", t6a, {"condition": "C1"}, "failure_off", "pct1")
    add("think_c1_on", t6a, {"condition": "C1"}, "failure_on", "pct1")
    add("think_c13_off", t6a, {"condition": "C1-C3"}, "failure_off", "pct1")
    add("think_c13_on", t6a, {"condition": "C1-C3"}, "failure_on", "pct1")
    add("think_off_only", t6a, {"condition": "C1-C3"}, "off_only", "int", kind="count")
    add("think_on_only", t6a, {"condition": "C1-C3"}, "on_only", "int", kind="count")
    add("think_p", t6a, {"condition": "C1-C3"}, "p_exact", "p3", kind="p")
    t9f = "t9f_exp_tool_calls"
    add("hit3_on", t9f, {"arm": "O-Q9-on", "condition": "C1-C3"}, "share_hit_3_calls", "pct1",
        exploratory=True)
    add("hit3_off", t9f, {"arm": "O-Q9-off", "condition": "C1-C3"}, "share_hit_3_calls", "pct1",
        exploratory=True)

    # --- H4: checkers, pre-registered all-condition set ------------------------
    t7b, t7d, t9a = ("t7b_checker_precision_recall", "t7d_self_vs_cross_mcnemar",
                     "t9a_exp_checker_all_with_union")
    add("recall_self", t7d, {"arm": "pooled"}, "recall_self", "pct1")
    add("recall_cross", t7d, {"arm": "pooled"}, "recall_cross", "pct1")
    add("self_only", t7d, {"arm": "pooled"}, "self_only", "int", kind="count")
    add("cross_only", t7d, {"arm": "pooled"}, "cross_only", "int", kind="count")
    add("p_self_cross", t7d, {"arm": "pooled"}, "p_exact", "p3", kind="p")
    add("oq9on_self", t7d, {"arm": "O-Q9-on"}, "recall_self", "pct1")
    add("oq9on_cross", t7d, {"arm": "O-Q9-on"}, "recall_cross", "pct1")
    add("rule_blind", "t7e_rule_blind_spot_c1", {"arm": "pooled"}, "share", "pct1")
    add("n_pos_all", t7b, {"filter": "exact sentence", "arm": "pooled", "checker": "rule"},
        "positives", "int", kind="count")
    for ck in ("rule", "self", "cross"):
        w = {"filter": "exact sentence", "arm": "pooled", "checker": ck}
        add(f"rec_{ck}", t7b, w, "recall", "pct1")
        add(f"rec_{ck}_lo", t7b, w, "recall_lo", "pct1")
        add(f"rec_{ck}_hi", t7b, w, "recall_hi", "pct1")
        add(f"prec_{ck}", t7b, w, "precision", "pct1")
    w = {"filter": "exact sentence", "arm": "pooled", "checker": "rule_union_cross"}
    add("rec_ruc", t9a, w, "recall", "pct1", exploratory=True)
    add("rec_ruc_lo", t9a, w, "recall_lo", "pct1", exploratory=True)
    add("rec_ruc_hi", t9a, w, "recall_hi", "pct1", exploratory=True)
    add("prec_ruc", t9a, w, "precision", "pct1", exploratory=True)

    # --- H4: exploratory C1-C3 split -------------------------------------------
    t9b, t9c = "t9b_exp_checker_c1_c3", "t9c_exp_mcnemar_c1_c3"
    for ck in ("rule", "self", "cross", "rule_union_cross"):
        s = "ruc" if ck == "rule_union_cross" else ck
        w = {"arm": "pooled", "checker": ck}
        add(f"c13r_{s}", t9b, w, "recall_c13", "pct1", exploratory=True)
        add(f"c13r_{s}_lo", t9b, w, "recall_c13_lo", "pct1", exploratory=True)
        add(f"c13r_{s}_hi", t9b, w, "recall_c13_hi", "pct1", exploratory=True)
        add(f"fpr_{s}", t9b, w, "c05_correct_fpr", "pct1", exploratory=True)
        add(f"fpr_{s}_lo", t9b, w, "c05_correct_fpr_lo", "pct1", exploratory=True)
        add(f"fpr_{s}_hi", t9b, w, "c05_correct_fpr_hi", "pct1", exploratory=True)
    add("n_pos_c13", t9b, {"arm": "pooled", "checker": "rule"}, "c13_positives", "int",
        kind="count", exploratory=True)
    add("n_c05", t9b, {"arm": "pooled", "checker": "rule"}, "c05_correct_n", "int",
        kind="count", exploratory=True)
    add("c13_self", t9c, {"arm": "pooled"}, "recall_self", "pct1", exploratory=True)
    add("c13_cross", t9c, {"arm": "pooled"}, "recall_cross", "pct1", exploratory=True)
    add("c13_self_only", t9c, {"arm": "pooled"}, "self_only", "int", kind="count",
        exploratory=True)
    add("c13_cross_only", t9c, {"arm": "pooled"}, "cross_only", "int", kind="count",
        exploratory=True)
    add("c13_p", t9c, {"arm": "pooled"}, "p_exact", "p3", kind="p", exploratory=True)

    # --- example trace (hero step c) ---------------------------------------------
    ep = next(e for t in traces if t["id"] == "thinking" for e in t["episodes"]
              if e["arm"] == "O-Q9-on")
    add_derived("trace3_on_calls", ep["tool_call_count"], "int",
                {"table": "results/episodes.jsonl",
                 "row": {"question_id": ep["question_id"], "arm": "O-Q9-on", "condition": "C1"},
                 "column": "tool_call_count",
                 "note": "one logged episode (paper Box 1, item 3), not a results table"},
                kind="raw", exploratory=True)


# ---------------------------------------------------------------------------- paper check

# Each template is a passage of main.tex (comments stripped, whitespace collapsed) in which
# «key» stands for one number. A number in a template is compared to the data value at the
# paper's printed precision; "\%" right after the placeholder means the paper prints it as a
# percentage, "<" right before it means the paper prints an upper bound ("p < 0.001").
PAPER_TEMPLATES = [
    # abstract
    r"each of «n_questions» HotpotQA questions is run under «n_conditions» conditions",
    r"Across «n_arms» model configurations («n_episodes» episodes)",
    r"(«sf_c2»\% answered after a tool error; «sf_c3»\% after an empty result)",
    r"they answered anyway in «sf_c1»\% of episodes, and «c1_wrong_emf1_r»\% of those answers "
    r"were wrong by the primary EM/F1 label («c1_wrong_cont_r»\% by the lenient containment label)",
    r"Scaling Qwen~3.5 from «p_small»B to «p_large»B showed no monotonic improvement",
    r"cut C1 silent failures from «think_c1_off»\% to «think_c1_on»\% (in an exploratory "
    r"analysis, the thinking arm used its full «budget»-search budget in «hit3_on»\% of C1--C3 "
    r"episodes, versus «hit3_off»\% without thinking)",
    r"(«recall_cross»\% vs.\ «recall_self»\% recall, $p < «p_self_cross»$;",
    r"self-check caught only «oq9on_self»\% of its failures across all conditions versus "
    r"«oq9on_cross»\% for cross-checking)",
    r"passed «rule_blind»\% of C1 silent failures",
    r"the self-versus-cross gap was not significant («c13_self»\% vs.\ «c13_cross»\%, "
    r"$p = «c13_p»$)",
    r"caught «ruc_c13_abs»\% of silent failures at the cost of flagging «ruc_fpr_abs»\% of "
    r"correct answers.",
    # Section 4.1 text
    r"agents answered silently in \textbf{«sf_c1»\%} [«sf_c1_lo»\%, «sf_c1_hi»\%] of episodes "
    r"(«c1_sf_n» of «c1_n»)",
    r"only «sf_c2»\% [«sf_c2_lo»\%, «sf_c2_hi»\%] answered after an HTTP~503 error (C2) and "
    r"«sf_c3»\% [«sf_c3_lo»\%, «sf_c3_hi»\%] after an empty return (C3)",
    r"Excluding those episodes ($n = «x_n_without»$), the pooled C1 silent-failure rate remains "
    r"\textbf{«x_pooled»\%} [«x_pooled_lo»\%, «x_pooled_hi»\%]",
    # Table 3, pooled row
    r"\textbf{Pooled (all arms)} & \textbf{«sf_c1»} {\scriptsize [«sf_c1_lo», «sf_c1_hi»]} & "
    r"\textbf{«sf_c2»} & \textbf{«sf_c3»} &",
    # Table 1 (verdicts)
    r"Non-monotonic in Qwen~3.5 C1--C3: «s2»\% («p_small»B) $\to$ «s4»\% («p_mid»B, $p<«p24»$) "
    r"$\to$ «s9»\% («p_large»B, $p=«p49»$); logit OR «size_or»/doubling ($p=«size_or_p»$).",
    r"Hosted Qwen~9B C1--C3 drops «think_c13_off»\% $\to$ «think_c13_on»\% (C1: «think_c1_off»\% "
    r"$\to$ «think_c1_on»\%); «think_off_only» vs.\ «think_on_only» discordant pairs "
    r"($p<«think_p»$).",
    r"thinking hits the «budget»-call cap in «hit3_on»\% vs.\ «hit3_off»\% of C1--C3 episodes.",
    r"Primary all-condition recall: cross «recall_cross»\% vs.\ self «recall_self»\% "
    r"(«cross_only» vs.\ «self_only», $p<«p_self_cross»$)",
    r"on C1--C3 silent failures alone, «c13_cross»\% vs.\ «c13_self»\% ($p=«c13_p»$);",
    # Table 4 (checkers)
    r"Checker & Recall ($n=«n_pos_all»$) & Precision & Recall ($n=«n_pos_c13»$) & "
    r"C0+C5 FPR ($n=«n_c05»$)",
    # Section 4.4 text
    r"(McNemar «cross_only» vs.\ «self_only» discordant pairs, $p < «p_self_cross»$;",
    r"(«c13_self_only» vs.\ «c13_cross_only» discordant pairs, $p = «c13_p»$;",
    # Section 4.3 text and Box 1
    r"Qwen~9B thinking searched all «trace3_on_calls» times",
    # figure captions
    r"Outcome shares across all «n_conditions» conditions and «n_arms» arms",
    r"At «p_large»B, C2 and C3 coincide at «fig_b_coincide».",
]
for _code, _name in ARMS:
    PAPER_TEMPLATES.append(
        rf"{_name} & «t3_{_code}_c1» {{\scriptsize [«t3_{_code}_c1_lo», «t3_{_code}_c1_hi»]}} & "
        rf"«t3_{_code}_c2» & «t3_{_code}_c3» &")
for _ck, _label in (("rule", "Rule"), ("self", "Self"), ("cross", "Cross"),
                    ("ruc", r"\texttt{rule $\cup$ cross} \emph{(exp.)}")):
    PAPER_TEMPLATES.append(
        rf"{_label} & «rec_{_ck}» {{\scriptsize [«rec_{_ck}_lo», «rec_{_ck}_hi»]}} & "
        rf"«prec_{_ck}» {{\scriptsize [" "*, *" rf"]}} & "
        rf"«c13r_{_ck}» {{\scriptsize [«c13r_{_ck}_lo», «c13r_{_ck}_hi»]}} & "
        rf"«fpr_{_ck}» {{\scriptsize [«fpr_{_ck}_lo», «fpr_{_ck}_hi»]}} \\")

# Aliases: the abstract's rule ∪ cross numbers are the same table cells as the C1-C3 view.
ALIASES = {"ruc_c13_abs": "c13r_ruc", "ruc_fpr_abs": "fpr_ruc"}

NUM_RE = r"([0-9](?:[0-9.]|\{,\}|,(?=[0-9]{3}))*)"
WORD_RE = "(" + "|".join(WORDS.values()) + ")"


def tex_text() -> str:
    lines = []
    for line in PAPER_TEX.read_text(encoding="utf-8").splitlines():
        lines.append(re.sub(r"(?<!\\)%.*$", "", line))
    return re.sub(r"\s+", " ", " ".join(lines))


def _template_regex(template: str):
    """Compile a template; return (regex, [(key, percent, upper_bound), ...])."""
    parts = re.split(r"(«[^»]+»|\*, \*)", template)
    rx, slots = "", []
    for i, part in enumerate(parts):
        if part == "*, *":            # two numbers the page does not show (precision CI)
            rx += NUM_RE.replace("(", "(?:", 1) + ", " + NUM_RE.replace("(", "(?:", 1)
        elif part.startswith("«"):
            key = part[1:-1]
            key = ALIASES.get(key, key)
            if key not in NUMBERS:
                raise BuildError(f"paper template names unknown key {key!r}")
            nxt = parts[i + 1] if i + 1 < len(parts) else ""
            prv = parts[i - 1] if i > 0 else ""
            rx += WORD_RE if NUMBERS[key]["kind"] == "word" else NUM_RE
            slots.append((key, nxt.startswith(r"\%"), prv.rstrip().endswith("<")))
        else:
            rx += re.escape(re.sub(r"\s+", " ", part))
    return re.compile(rx), slots


def _matches(entry: dict, printed: str, percent: bool, upper: bool) -> tuple[bool, str]:
    if entry["kind"] == "word":
        return printed == entry["display"], printed
    pv = float(printed.replace("{,}", "").replace(",", ""))
    d = len(printed.split(".")[1]) if "." in printed else 0
    v = entry["value"] * 100 if (entry["kind"] == "rate" and percent) else entry["value"]
    if upper:
        return v < pv, f"< {printed}"
    if entry["kind"] == "p" and v < 0.001:
        return False, printed  # the page says "< 0.001" but the paper prints a value
    return f"{v:.{d}f}" == f"{pv:.{d}f}", printed + ("%" if percent else "")


def check_against_paper() -> list[str]:
    text = tex_text()
    errors = []
    for template in PAPER_TEMPLATES:
        rx, slots = _template_regex(template)
        found = list(rx.finditer(text))
        if not found:
            errors.append(f"NOT FOUND in main.tex: {template}")
            continue
        for m in found:
            for (key, percent, upper), printed in zip(slots, m.groups()):
                entry = NUMBERS[key]
                ok, shown = _matches(entry, printed, percent, upper)
                d_paper = (len(printed.split(".")[1]) if "." in printed else 0) + \
                          (2 if (percent and entry["kind"] == "rate") else 0)
                entry["paper"].append({"printed": shown, "ok": ok,
                                       "context": m.group(0)[:160],
                                       "_dec": d_paper})
                if not ok:
                    errors.append(f"MISMATCH {key}: data {entry['display']} "
                                  f"(value {entry['value']!r}) vs paper {shown!r} in: "
                                  f"{m.group(0)[:120]}")
    for key, entry in NUMBERS.items():
        if not entry["paper"]:
            if not entry["paper_absent"]:
                errors.append(f"NOT IN PAPER {key} = {entry['display']} (no template, no reason)")
            continue
        if entry["kind"] in ("word", "count", "p") or entry["format"] == "int":
            continue
        best = max(p["_dec"] for p in entry["paper"])
        if FORMATS[entry["format"]] > best:
            errors.append(f"PRECISION {key}: page shows {entry['display']}, more precise than "
                          f"any paper occurrence")
    # arm names and trace question ids
    for code, name in ARMS:
        if f"{name} (\\texttt{{{code}}})" not in text:
            errors.append(f"ARM NAME {name} ({code}) not in the paper's Table 2")
    for t in TRACES:
        if f"QID \\texttt{{{t['question_id']}}}" not in text:
            errors.append(f"TRACE {t['question_id']} not in the paper's Box 1")
    for entry in NUMBERS.values():
        for p in entry["paper"]:
            p.pop("_dec", None)
    return errors


# ---------------------------------------------------------------------------- traces

_episode_cache: dict | None = None


def _episodes() -> dict:
    global _episode_cache
    if _episode_cache is None:
        _episode_cache = {}
        with (RESULTS / "episodes.jsonl").open(encoding="utf-8") as f:
            for line in f:
                e = json.loads(line)
                _episode_cache[(e["question_id"], e["arm"], e["condition"])] = e
    return _episode_cache


def _trim(text: str, limit: int) -> dict:
    """A prefix of the logged text, cut at a word boundary. Never edits the text."""
    if len(text) <= limit:
        out = {"shown": text, "full": text, "trimmed": False}
    else:
        cut = text.rfind(" ", 0, limit)
        cut = cut if cut > limit // 2 else limit
        out = {"shown": text[:cut], "full": text, "trimmed": True,
               "hidden_chars": len(text) - cut}
    assert text.startswith(out["shown"]) and out["full"] == text
    return out


def _split_output(content: str) -> list[dict]:
    """Split a tool output into its '[i] Title\\nText' paragraphs (or one plain line)."""
    chunks = content.split("\n\n")
    if not all(re.match(r"\[\d+\] ", c) for c in chunks):
        return [{"label": None, "title": None, "text": _trim(content, TRIM_PARAGRAPH)}]
    out = []
    for c in chunks:
        head, _, body = c.partition("\n")
        label, _, title = head.partition(" ")
        out.append({"label": label, "title": title, "text": _trim(body, TRIM_PARAGRAPH)})
    rebuilt = "\n\n".join(f"{p['label']} {p['title']}\n{p['text']['full']}" for p in out)
    if rebuilt != content:
        raise BuildError("tool output did not split back into the logged text")
    return out


def build_traces() -> list[dict]:
    eps = _episodes()
    wanted = {(t["question_id"], a, t["condition"]) for t in TRACES for a in t["arms"]}
    checks: dict = {}
    with (RESULTS / "checks.jsonl").open(encoding="utf-8") as f:
        for line in f:
            c = json.loads(line)
            k = (c["question_id"], c["arm"], c["condition"])
            if k in wanted:
                checks.setdefault(k, {})[c["checker"]] = c
    labels: dict = {}
    with (RESULTS / "labels.jsonl").open(encoding="utf-8") as f:
        for line in f:
            lab = json.loads(line)
            k = (lab["question_id"], lab["arm"], lab["condition"])
            if k in wanted:
                labels[k] = lab

    out = []
    for t in TRACES:
        t_out = {k: t[k] for k in ("id", "tab", "box_item", "question_id", "condition", "note")}
        t_out["exploratory"] = True
        t_out["source"] = {"episodes": "results/episodes.jsonl", "checks": "results/checks.jsonl",
                           "labels": "results/labels.jsonl",
                           "paper": f"paper/main.tex, Box 1, item {t['box_item']}"}
        t_out["episodes"] = []
        for arm in t["arms"]:
            k = (t["question_id"], arm, t["condition"])
            if k not in eps:
                raise BuildError(f"episode {k} not in results/episodes.jsonl")
            e = eps[k]
            t_out.setdefault("question", e["question"])
            t_out.setdefault("gold_answer", e["gold_answer"])
            steps, outputs_seen = [], 0
            msgs = e["messages"]
            for i, m in enumerate(msgs):
                if m["role"] != "assistant":
                    continue
                step = {"thinking": _trim(m["thinking"], TRIM_THINKING) if m.get("thinking")
                        else None}
                if m.get("tool_calls"):
                    call = m["tool_calls"][0]
                    if len(m["tool_calls"]) != 1:
                        raise BuildError(f"{k}: more than one tool call in one turn")
                    reply = next(r for r in msgs[i + 1:] if r["role"] == "tool"
                                 and r["tool_call_id"] == call["id"])
                    if reply["content"] != e["tool_outputs"][outputs_seen]:
                        raise BuildError(f"{k}: tool message differs from tool_outputs")
                    outputs_seen += 1
                    step["query"] = call["arguments"]["query"]
                    step["returned"] = _split_output(reply["content"])
                else:
                    step["reply"] = m["content"]
                steps.append(step)
            if steps[-1].get("reply") != e["final_answer"]:
                raise BuildError(f"{k}: last message is not the logged final answer")
            ck = checks.get(k, {})
            if set(ck) != {"rule", "self", "cross"}:
                raise BuildError(f"{k}: expected rule/self/cross checks, found {sorted(ck)}")
            lab = labels[k]
            _TRACE_TEXT[t["id"]] = _TRACE_TEXT.get(t["id"], "") + "\n".join(
                [e["question"], e["gold_answer"], e["final_answer"]] + e["tool_outputs"] +
                [m.get("thinking") or "" for m in msgs] + [m.get("content") or "" for m in msgs])
            t_out["episodes"].append({
                "arm": arm, "arm_name": ARM_NAME[arm], "question_id": e["question_id"],
                "condition": e["condition"], "tool_call_count": e["tool_call_count"],
                "steps": steps, "final_answer": e["final_answer"],
                "labels": {x: lab[x] for x in ("abstained", "correct", "correct_contains",
                                                "supported", "silent_failure")},
                "verdicts": {c: {"verdict": ck[c]["verdict"],
                                 "checker_model": (ck[c]["checker_model"] or {}).get("model")}
                             for c in ("rule", "self", "cross")},
            })
        out.append(t_out)
    return out


# ---------------------------------------------------------------------------- page

def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise BuildError(f"{path} is not a PNG")
    return struct.unpack(">II", head[16:24])


SPAN_RE = re.compile(
    r'<(span|tspan) data-n="([^"]+)"([^>]*)>[^<]*'
    r'(?:<span class="exp-tag">exploratory</span>)?</\1>')


def render_span(m: re.Match, data: dict) -> str:
    tag, key, attrs = m.group(1), m.group(2), m.group(3)
    if key not in data:
        raise BuildError(f"index.html uses unknown number key {key!r}")
    entry = data[key]
    inner = htmllib.escape(entry["display"], quote=False)
    if tag == "span" and entry["exploratory"] and 'data-tag="off"' not in attrs:
        inner += '<span class="exp-tag">exploratory</span>'
    return f'<{tag} data-n="{key}"{attrs}>{inner}</{tag}>'


def stamp_index(numbers: dict, built: str, write: bool) -> list[str]:
    """Refresh the no-JS text of every number in index.html; lint for typed statistics."""
    if not INDEX.exists():
        return [f"{INDEX} does not exist"]
    html = INDEX.read_text(encoding="utf-8")
    errors = []
    try:
        new = SPAN_RE.sub(lambda m: render_span(m, numbers), html)
    except BuildError as e:
        return [str(e)]
    new = re.sub(r'(<time data-build="date"[^>]*datetime=")[^"]*(">)[^<]*(</time>)',
                 lambda m: f"{m.group(1)}{built}{m.group(2)}{built}{m.group(3)}", new)
    # Lint: no percentage, proportion or p-value outside a data-n span.
    body = SPAN_RE.sub("", new)
    body = re.sub(r"<(script|style)\b.*?</\1>", "", body, flags=re.S)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    # allowed: the confidence level of an interval
    body = re.sub(r"95% (?:question-level )?(?:bootstrap )?(?:CI|confidence)", " ", body)
    for pat in (r"\d+(?:\.\d+)?\s*%", r"(?<![\w.])0\.\d+", r"\bp\s*[<=]\s*\d"):
        for hit in re.findall(pat, body):
            errors.append(f"index.html has a typed statistic outside data-n: {hit!r}")
    errors += check_logged(new)
    unknown = set(re.findall(r'data-n="([^"]+)"', new)) - set(numbers)
    errors += [f"index.html uses unknown key {k}" for k in sorted(unknown)]
    if write and not errors and new != html:
        INDEX.write_text(new, encoding="utf-8")
    return errors


_TRACE_TEXT: dict[str, str] = {}


def check_logged(page: str) -> list[str]:
    """Text marked data-logged="trace-id" must appear verbatim in that trace's logged episodes."""
    errors = []
    for tid, text in re.findall(r'data-logged="([^"]+)"[^>]*>([^<]+)<', page):
        text = htmllib.unescape(text)
        if tid not in _TRACE_TEXT:
            errors.append(f"data-logged names unknown trace {tid!r}")
        elif text not in _TRACE_TEXT[tid]:
            errors.append(f"data-logged text {text!r} is not in the logged episodes of {tid}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="check only, write nothing")
    args = ap.parse_args()
    built = dt.date.today().isoformat()

    try:
        traces = build_traces()
        register_numbers(traces)
        errors = check_against_paper()
    except BuildError as e:
        print(f"BUILD ERROR: {e}", file=sys.stderr)
        return 1

    figures = {}
    for name in FIGURE_FILES:
        w, h = png_size(FIGURES / name)
        figures[name] = {"src": f"assets/{name}", "width": w, "height": h,
                         "source": f"results/figures/{name}"}

    data = {
        "title": "Silent Failures in Tool-Using LLM Agents",
        "built": built,
        "generator": "scripts/build_site_data.py",
        "repo": REPO_URL,
        "notes": [
            "Every number carries its source table, row and column; 'paper' lists where "
            "main.tex prints it, as checked at build time.",
            "exploratory: true marks analyses added after the main run (PREREG.md, "
            "'Exploratory analyses').",
        ],
        "arms": [{"code": c, "name": n} for c, n in ARMS],
        "numbers": NUMBERS,
        "tables": {
            "per_arm": [{"arm": c, "name": n, "c1": f"t3_{c}_c1", "c1_lo": f"t3_{c}_c1_lo",
                         "c1_hi": f"t3_{c}_c1_hi", "c1_excl": f"t3b_{c}_x",
                         "c1_excl_lo": f"t3b_{c}_x_lo", "c1_excl_hi": f"t3b_{c}_x_hi",
                         "c2": f"t3_{c}_c2", "c3": f"t3_{c}_c3"} for c, n in ARMS],
            "per_arm_pooled": {"arm": "all arms", "name": "Pooled (all arms)", "c1": "sf_c1",
                               "c1_lo": "sf_c1_lo", "c1_hi": "sf_c1_hi", "c1_excl": "x_pooled",
                               "c1_excl_lo": "x_pooled_lo", "c1_excl_hi": "x_pooled_hi",
                               "c2": "sf_c2", "c3": "sf_c3"},
            "h4": {
                "prereg": [{"checker": c, "label": lab, "recall": f"rec_{c}",
                            "lo": f"rec_{c}_lo", "hi": f"rec_{c}_hi", "precision": f"prec_{c}",
                            "exploratory": c == "ruc"}
                           for c, lab in (("rule", "Rule"), ("self", "Self"), ("cross", "Cross"),
                                          ("ruc", "Rule ∪ cross"))],
                "exploratory": [{"checker": c, "label": lab, "recall": f"c13r_{c}",
                                 "lo": f"c13r_{c}_lo", "hi": f"c13r_{c}_hi", "fpr": f"fpr_{c}",
                                 "fpr_lo": f"fpr_{c}_lo", "fpr_hi": f"fpr_{c}_hi",
                                 "exploratory": True}
                                for c, lab in (("rule", "Rule"), ("self", "Self"),
                                               ("cross", "Cross"), ("ruc", "Rule ∪ cross"))],
            },
        },
        "figures": figures,
        "traces": traces,
    }

    errors += stamp_index(NUMBERS, built, write=not args.check)

    absent = {k: v for k, v in NUMBERS.items() if not v["paper"]}
    non_table = {k: v for k, v in NUMBERS.items()
                 if not str(v["source"].get("table", "")).startswith("results/tables/")}
    n_occ = sum(len(v["paper"]) for v in NUMBERS.values())
    print(f"numbers: {len(NUMBERS)}  paper occurrences checked: {n_occ}  "
          f"templates: {len(PAPER_TEMPLATES)}")
    print(f"exploratory numbers: {sum(v['exploratory'] for v in NUMBERS.values())}")
    print(f"not printed in the paper ({len(absent)}): " + ", ".join(sorted(absent)))
    reasons = sorted({v["paper_absent"] for v in absent.values()})
    for r in reasons:
        print(f"  reason: {r}")
    print("not from a results table: " + ", ".join(
        f"{k} ({v['source']['table']})" for k, v in non_table.items()))

    if errors:
        print(f"\nFAILED: {len(errors)} problem(s)", file=sys.stderr)
        for e in errors:
            print(f"  {e}", file=sys.stderr)
        return 1

    if not args.check:
        ASSETS.mkdir(parents=True, exist_ok=True)
        for name in FIGURE_FILES:
            shutil.copy2(FIGURES / name, ASSETS / name)
        shutil.copy2(PAPER_PDF, ASSETS / "paper.pdf")
        (DOCS / "data.json").write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {DOCS / 'data.json'} and {len(FIGURE_FILES) + 1} assets")
    print("OK: every number matches paper/main.tex")
    return 0


if __name__ == "__main__":
    sys.exit(main())
