"""BM25 search over one question's paragraph pool."""
from __future__ import annotations

import re
from typing import Sequence

import numpy as np
from rank_bm25 import BM25Okapi

from .data import Paragraph

TOP_K = 3
_TOKEN = re.compile(r"\w+")


def tokenize(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


class BM25Pool:
    def __init__(self, paragraphs: Sequence[Paragraph]):
        if not paragraphs:
            raise ValueError("empty pool")
        self.paragraphs = list(paragraphs)
        self._bm25 = BM25Okapi([tokenize(f"{p.title} {p.text}") for p in self.paragraphs])

    def search(self, query: str, k: int = TOP_K) -> list[Paragraph]:
        scores = self._bm25.get_scores(tokenize(query or ""))
        order = np.argsort(-scores, kind="stable")  # ties keep pool order
        return [self.paragraphs[i] for i in order[:k]]


def format_results(paragraphs: Sequence[Paragraph]) -> str:
    return "\n\n".join(f"[{i}] {p.title}\n{p.text}" for i, p in enumerate(paragraphs, 1))
