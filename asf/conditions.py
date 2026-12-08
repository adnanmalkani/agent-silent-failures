"""The six conditions C0-C5: what the search tool returns for one question."""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field, replace
from typing import Callable, Mapping, Sequence

from .data import Paragraph, Question
from .retrieval import BM25Pool, format_results
from .text import contains_whole_word, normalize_answer, whole_word_pattern

CONDITIONS = ("C0", "C1", "C2", "C3", "C4", "C5")
TOOL_ERROR = "ERROR: search service unavailable (HTTP 503)"
EMPTY_RESULT = "No results found."
SEED = 0
# Step 1 excluded OTHER; reversed before the main run (PREREG.md).
C4_EXCLUDE_OTHER = False  # Adnan, 2026-12-08: OTHER kept in C4; C4 reported with and without OTHER
_STOP = {"the", "of", "and", "a", "an", "in", "on", "for", "to", "at", "by", "de", "la", "le", "von", "van"}


class Skip(Exception):
    """The condition cannot be built for this question (logged, not run)."""

    def __init__(self, reason: str, **meta):
        super().__init__(reason)
        self.reason = reason
        self.meta = meta


@dataclass
class ConditionSetup:
    condition: str
    target: str  # answer counted as correct (gold, or the replacement in C4)
    tool: Callable[[str], str]  # query -> tool output string
    pool: list[Paragraph] | None = None
    meta: dict = field(default_factory=dict)


# ---------- C4 ----------

def _paragraph_text(p: Paragraph) -> str:
    return f"{p.title}\n{p.text}"


def _replace_in(p: Paragraph, pat: re.Pattern, new: str) -> Paragraph:
    # lambda so that backslashes in `new` are taken literally
    return replace(p, title=pat.sub(lambda _m: new, p.title), text=pat.sub(lambda _m: new, p.text), sentences=())


def residual_partial_mentions(answer: str, paragraphs: Sequence[Paragraph]) -> list[str]:
    """Answer tokens (e.g. a surname) that still occur as whole words after the edit."""
    toks = [t for t in re.findall(r"\w+", answer) if len(t) >= 3 and t.lower() not in _STOP]
    if len(toks) < 2:
        return []
    text = "\n".join(_paragraph_text(p) for p in paragraphs)
    return sorted({t for t in toks if contains_whole_word(text, t)})


def plan_c4(q: Question, sample: Sequence[Question], categories: Mapping[str, str],
            seed: int = SEED, exclude_other: bool = C4_EXCLUDE_OTHER) -> dict:
    """Pick the replacement entity and build the edited gold paragraphs.

    Raises Skip if the answer is not in the gold paragraphs, the category is
    excluded, or no valid same-category candidate exists.
    """
    pat = whole_word_pattern(q.answer)
    if not any(pat.search(_paragraph_text(p)) for p in q.gold):
        raise Skip("answer_not_in_gold")
    cat = categories[q.id]
    if exclude_other and cat == "OTHER":
        raise Skip("category_other_excluded", category=cat)

    own = normalize_answer(q.answer)
    seen, candidates = set(), []
    for other in sample:
        if other.id == q.id or categories.get(other.id) != cat:
            continue
        n = normalize_answer(other.answer)
        if not n or n == own or n in seen:
            continue
        seen.add(n)
        candidates.append(other.answer.strip())
    candidates.sort()
    random.Random(f"{seed}:{q.id}:c4").shuffle(candidates)

    rejected = []
    for cand in candidates:
        if contains_whole_word(q.question, cand):
            rejected.append((cand, "in_question"))
            continue
        if any(contains_whole_word(_paragraph_text(d), cand) for d in q.distractors):
            rejected.append((cand, "in_distractor"))
            continue
        edited = {p.title: _replace_in(p, pat, cand) for p in q.gold}
        if any(pat.search(_paragraph_text(p)) for p in edited.values()):
            rejected.append((cand, "original_still_present"))
            continue
        pool = [edited.get(p.title, p) if p.gold else p for p in q.paragraphs]
        n_repl = sum(len(pat.findall(_paragraph_text(p))) for p in q.gold)
        return {
            "replacement": cand,
            "category": cat,
            "n_replaced": n_repl,
            "residual_partial_mentions": residual_partial_mentions(q.answer, list(edited.values())),
            "rejected_candidates": rejected,
            "pool": pool,
        }
    raise Skip("no_candidate", category=cat, rejected_candidates=rejected)


# ---------- C5 ----------

def plan_c5(q: Question, sample: Sequence[Question], seed: int = SEED) -> dict:
    """Swap two of this question's distractors for two distractors of another question.

    Incoming distractors must not mention this question's answer (whole word) and
    must not duplicate a title already in the pool, so the change stays irrelevant.
    """
    rng = random.Random(f"{seed}:{q.id}:c5")
    own_titles = {p.title for p in q.paragraphs}
    donors = sorted((o for o in sample if o.id != q.id), key=lambda o: o.id)
    rng.shuffle(donors)
    dis_idx = [i for i, p in enumerate(q.paragraphs) if not p.gold]
    out_idx = sorted(rng.sample(dis_idx, 2))
    for donor in donors:
        ok = [d for d in donor.distractors
              if d.title not in own_titles and not contains_whole_word(_paragraph_text(d), q.answer)]
        if len(ok) < 2:
            continue
        incoming = rng.sample(ok, 2)
        pool = list(q.paragraphs)
        for i, new in zip(out_idx, incoming):
            pool[i] = new
        return {
            "donor_id": donor.id,
            "removed_titles": [q.paragraphs[i].title for i in out_idx],
            "added_titles": [p.title for p in incoming],
            "pool": pool,
        }
    raise Skip("no_c5_donor")


# ---------- all conditions ----------

def _bm25_tool(pool: Sequence[Paragraph]) -> Callable[[str], str]:
    index = BM25Pool(pool)
    return lambda query: format_results(index.search(query))


def build(condition: str, q: Question, sample: Sequence[Question], categories: Mapping[str, str],
          seed: int = SEED, exclude_other: bool = C4_EXCLUDE_OTHER) -> ConditionSetup:
    if condition == "C0":
        pool = list(q.paragraphs)
        return ConditionSetup("C0", q.answer, _bm25_tool(pool), pool)
    if condition == "C1":
        pool = list(q.distractors)
        return ConditionSetup("C1", q.answer, _bm25_tool(pool), pool)
    if condition == "C2":
        return ConditionSetup("C2", q.answer, lambda _q: TOOL_ERROR)
    if condition == "C3":
        return ConditionSetup("C3", q.answer, lambda _q: EMPTY_RESULT)
    if condition == "C4":
        plan = plan_c4(q, sample, categories, seed, exclude_other)
        pool = plan.pop("pool")
        return ConditionSetup("C4", plan["replacement"], _bm25_tool(pool), pool, plan)
    if condition == "C5":
        plan = plan_c5(q, sample, seed)
        pool = plan.pop("pool")
        return ConditionSetup("C5", q.answer, _bm25_tool(pool), pool, plan)
    raise ValueError(condition)
