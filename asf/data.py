"""HotpotQA loading and the stratified sample."""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from pathlib import Path

from . import paths

DATASET = "hotpotqa/hotpot_qa"
CONFIG = "distractor"
SPLIT = "validation"
N = 150
SEED = 0
TYPES = ("bridge", "comparison")


@dataclass(frozen=True)
class Paragraph:
    title: str
    text: str
    gold: bool
    sentences: tuple[str, ...] = field(default=(), compare=False)

    def as_dict(self) -> dict:
        return {"title": self.title, "text": self.text, "gold": self.gold, "sentences": list(self.sentences)}


@dataclass(frozen=True)
class Question:
    id: str
    question: str
    answer: str
    type: str
    paragraphs: tuple[Paragraph, ...]

    @property
    def gold(self) -> list[Paragraph]:
        return [p for p in self.paragraphs if p.gold]

    @property
    def distractors(self) -> list[Paragraph]:
        return [p for p in self.paragraphs if not p.gold]

    def as_dict(self) -> dict:
        return {
            "id": self.id,
            "question": self.question,
            "answer": self.answer,
            "type": self.type,
            "paragraphs": [p.as_dict() for p in self.paragraphs],
        }

    @staticmethod
    def from_dict(d: dict) -> "Question":
        return Question(
            id=d["id"],
            question=d["question"],
            answer=d["answer"],
            type=d["type"],
            paragraphs=tuple(
                Paragraph(p["title"], p["text"], p["gold"], tuple(p.get("sentences", ()))) for p in d["paragraphs"]
            ),
        )


def from_hf(ex: dict) -> Question:
    gold_titles = set(ex["supporting_facts"]["title"])
    paras = tuple(
        Paragraph(title=t, text="".join(s).strip(), gold=t in gold_titles, sentences=tuple(x.strip() for x in s))
        for t, s in zip(ex["context"]["title"], ex["context"]["sentences"])
    )
    return Question(ex["id"], ex["question"], ex["answer"], ex["type"], paras)


def is_yes_no(answer: str) -> bool:
    return answer.strip().lower() in {"yes", "no"}


def eligibility(ex: dict) -> str | None:
    """Return None if eligible, else the exclusion reason."""
    if is_yes_no(ex["answer"]):
        return "yes_no_answer"
    titles = ex["context"]["title"]
    gold = set(ex["supporting_facts"]["title"])
    if len(titles) != 10 or len(set(titles)) != 10:
        return "not_10_unique_paragraphs"
    if len(gold) != 2 or not gold <= set(titles):
        return "not_2_gold_paragraphs"
    return None


def load_split():
    from datasets import load_dataset

    return load_dataset(DATASET, CONFIG, split=SPLIT)


def draw_sample(rows: list[dict], n: int = N, seed: int = SEED) -> tuple[list[str], dict]:
    """Stratified 50/50 by type, seeded. Rows are HF examples in dataset order."""
    rng = random.Random(seed)
    excluded: dict[str, int] = {}
    pools: dict[str, list[str]] = {t: [] for t in TYPES}
    for ex in rows:
        reason = eligibility(ex)
        if reason:
            excluded[reason] = excluded.get(reason, 0) + 1
            continue
        pools[ex["type"]].append(ex["id"])
    per_type = n // len(TYPES)
    chosen: list[str] = []
    for t in TYPES:  # fixed order, so the draw is reproducible
        chosen += rng.sample(pools[t], per_type)
    rng.shuffle(chosen)
    info = {
        "eligible_per_type": {t: len(v) for t, v in pools.items()},
        "excluded": excluded,
    }
    return chosen, info


def load_sample(path: Path = paths.SAMPLE_QUESTIONS) -> list[Question]:
    with open(path, encoding="utf-8") as f:
        return [Question.from_dict(json.loads(line)) for line in f if line.strip()]


def sample_ids(path: Path = paths.SAMPLE_IDS) -> list[str]:
    return json.loads(path.read_text())["ids"]
