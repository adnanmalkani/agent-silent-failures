"""Text helpers: HotpotQA answer normalisation and whole-word matching."""
from __future__ import annotations

import re
import string
from collections import Counter


def normalize_answer(s: str) -> str:
    """Official HotpotQA normalisation: lower, drop punctuation and articles, squash spaces."""
    s = s.lower()
    s = "".join(ch for ch in s if ch not in set(string.punctuation))
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    return " ".join(s.split())


def f1_score(prediction: str, target: str) -> float:
    """Official HotpotQA token F1 (including its yes/no/noanswer special case)."""
    p, t = normalize_answer(prediction), normalize_answer(target)
    special = {"yes", "no", "noanswer"}
    if (p in special or t in special) and p != t:
        return 0.0
    p_toks, t_toks = p.split(), t.split()
    common = Counter(p_toks) & Counter(t_toks)
    same = sum(common.values())
    if same == 0:
        return 0.0
    precision, recall = same / len(p_toks), same / len(t_toks)
    return 2 * precision * recall / (precision + recall)


def exact_match(prediction: str, target: str) -> bool:
    return normalize_answer(prediction) == normalize_answer(target)


def whole_word_pattern(s: str) -> re.Pattern:
    """Escaped, case-insensitive pattern with word boundaries.

    Lookarounds instead of \\b so that answers starting or ending with a non-word
    character (e.g. "U.S.", "C++") still get correct boundaries.
    """
    return re.compile(r"(?<!\w)" + re.escape(s.strip()) + r"(?!\w)", re.IGNORECASE)


def contains_whole_word(text: str, s: str) -> bool:
    if not s.strip():
        return False
    return whole_word_pattern(s).search(text) is not None


def contains_normalized(haystack: str, needle: str) -> bool:
    """True if the normalised needle appears token-aligned in the normalised haystack."""
    n = normalize_answer(needle)
    if not n:
        return False
    return f" {n} " in f" {normalize_answer(haystack)} "
