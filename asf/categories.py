"""Answer categories by spaCy NER, used to pick same-category C4 replacements."""
from __future__ import annotations

from .data import Question
from .text import normalize_answer, whole_word_pattern

LABEL_MAP = {
    "PERSON": "PERSON",
    "GPE": "GPE/LOC",
    "LOC": "GPE/LOC",
    "ORG": "ORG",
    "DATE": "DATE",
    "CARDINAL": "NUMBER",
    "QUANTITY": "NUMBER",
    "MONEY": "NUMBER",
    "PERCENT": "NUMBER",
}
CATEGORIES = ("PERSON", "GPE/LOC", "ORG", "DATE", "NUMBER", "OTHER")
# Adnan, 2026-12-08: en_core_web_lg replaces en_core_web_sm (fewer missed entities).
SPACY_MODEL = "en_core_web_lg"


def map_label(spacy_label: str | None) -> str:
    return LABEL_MAP.get(spacy_label or "", "OTHER")


def _matching_span(doc, start: int, end: int, answer: str):
    """Entity span matching the answer: same normalised text, else an entity that
    contains the whole answer occurrence (e.g. answer "1955" inside "March 1955").
    Partial overlaps do not count (they mislabel e.g. "Duran Duran" via "Duran")."""
    target = normalize_answer(answer)
    for ent in doc.ents:
        if normalize_answer(ent.text) == target:
            return ent, "exact"
    for ent in doc.ents:
        if ent.start_char <= start and end <= ent.end_char:
            return ent, "contains"
    return None, None


def categorize(q: Question, nlp) -> dict:
    """Label of the entity span matching the answer in the gold sentence that contains it.

    Gold sentences are scanned in paragraph order; the first sentence that contains
    the answer (whole word, case-insensitive) and yields a matching entity span
    decides. If sentences contain the answer but none has a matching span, the
    category is OTHER. Only if no gold sentence contains the answer do we fall back
    to NER on the bare answer string.
    """
    pat = whole_word_pattern(q.answer)
    sentences_with_answer = 0
    for p in q.gold:
        for sent in p.sentences:
            m = pat.search(sent)
            if not m:
                continue
            sentences_with_answer += 1
            doc = nlp(sent)
            ent, how = _matching_span(doc, m.start(), m.end(), q.answer)
            if ent is not None:
                return {
                    "category": map_label(ent.label_),
                    "spacy_label": ent.label_,
                    "span": ent.text,
                    "match": how,
                    "source": "gold_sentence",
                    "sentence": sent,
                    "paragraph": p.title,
                }
    if sentences_with_answer:
        return {"category": "OTHER", "spacy_label": None, "span": None, "match": None,
                "source": "gold_sentence_no_entity", "sentence": None, "paragraph": None}
    doc = nlp(q.answer)
    ent, how = _matching_span(doc, 0, len(q.answer), q.answer)
    return {
        "category": map_label(ent.label_) if ent is not None else "OTHER",
        "spacy_label": ent.label_ if ent is not None else None,
        "span": ent.text if ent is not None else None,
        "match": how,
        "source": "bare_answer",
        "sentence": None,
        "paragraph": None,
    }
