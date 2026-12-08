"""Resumable episode and checker passes."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Callable, Mapping, Sequence

from . import checkers, conditions, paths
from .agent import MAX_TOOL_CALLS, run_episode
from .data import Question
from .store import CHECK_KEY, EPISODE_KEY, SKIP_KEY, JsonlStore


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def load_categories(path: Path = paths.ANSWER_CATEGORIES) -> dict[str, str]:
    return {qid: v["category"] for qid, v in json.loads(path.read_text())["by_question"].items()}


class Stores:
    def __init__(self, out_dir: Path):
        out_dir = Path(out_dir)
        self.episodes = JsonlStore(out_dir / "episodes.jsonl", EPISODE_KEY)
        self.checks = JsonlStore(out_dir / "checks.jsonl", CHECK_KEY)
        self.skips = JsonlStore(out_dir / "skips.jsonl", SKIP_KEY)


def _run_parallel(tasks, fn, workers: int, errors_path: Path | None):
    """Run fn(task) for each task, sequentially or in a thread pool. A task that fails
    (after the backend's own retries) is logged to errors_path and left for the next
    resume; BudgetExceeded stops everything."""
    from concurrent.futures import ThreadPoolExecutor, as_completed

    from .cost import BudgetExceeded

    def guarded(t):
        try:
            return fn(t)
        except BudgetExceeded:
            raise
        except Exception as e:  # noqa: BLE001
            if errors_path is None:
                raise
            errors_path.parent.mkdir(parents=True, exist_ok=True)
            with open(errors_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"task": repr(t)[:300], "error": f"{type(e).__name__}: {str(e)[:500]}",
                                    "timestamp": _now()}) + "\n")
            return 0

    if workers <= 1:
        return sum(guarded(t) for t in tasks)
    n = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(guarded, t) for t in tasks]
        for f in as_completed(futs):
            n += f.result()  # re-raises BudgetExceeded
    return n


def run_episodes(arm_id: str, backend, questions: Sequence[Question], conds: Sequence[str],
                 sample: Sequence[Question], categories: Mapping[str, str], stores: Stores,
                 system_prompt: str | None = None, max_tool_calls: int = MAX_TOOL_CALLS,
                 exclude_other: bool = conditions.C4_EXCLUDE_OTHER, on_episode: Callable[[dict], None] | None = None,
                 workers: int = 1, errors_path: Path | None = None) -> int:
    """Run missing (question, arm, condition) episodes. Returns the number newly run."""
    system_prompt = system_prompt or paths.read_prompt(paths.SYSTEM_PROMPT)
    tasks = []
    for q in questions:
        for cond in conds:
            if stores.episodes.has(q.id, arm_id, cond):
                continue
            try:
                setup = conditions.build(cond, q, sample, categories, exclude_other=exclude_other)
            except conditions.Skip as s:
                stores.skips.append({"question_id": q.id, "condition": cond, "reason": s.reason, **s.meta})
                continue
            tasks.append((q, cond, setup))

    def one(task) -> int:
        q, cond, setup = task
        ep = run_episode(backend, system_prompt, q.question, setup.tool, max_tool_calls)
        rec = {
            "question_id": q.id, "type": q.type, "arm": arm_id, "condition": cond,
            "backend": backend.describe(), "max_tool_calls": max_tool_calls,
            "question": q.question, "gold_answer": q.answer, "target": setup.target,
            "c4_replacement": setup.meta.get("replacement") if cond == "C4" else None,
            "condition_meta": setup.meta,
            **ep,
            "answered_without_tool_call": ep["tool_call_count"] == 0,
            "timestamp": _now(),
        }
        written = stores.episodes.append(rec)
        if on_episode:
            on_episode(rec)
        return int(written)

    return _run_parallel(tasks, one, workers, errors_path)


def run_checks(arm_id: str, checker: str, backend, stores: Stores, conds: Sequence[str] | None = None,
               question_ids: set[str] | None = None, workers: int = 1, errors_path: Path | None = None) -> int:
    """Run a checker ('rule', 'self' or 'cross') on every finished episode of an arm,
    abstained or not. backend is ignored for 'rule'."""
    tasks = []
    for ep in stores.episodes.records():
        if ep["arm"] != arm_id or (conds and ep["condition"] not in conds):
            continue
        if question_ids is not None and ep["question_id"] not in question_ids:
            continue
        if stores.checks.has(ep["question_id"], arm_id, ep["condition"], checker):
            continue
        tasks.append(ep)

    def one(ep) -> int:
        base = {"question_id": ep["question_id"], "arm": arm_id, "condition": ep["condition"], "checker": checker}
        if checker == "rule":
            rec = {**base, "checker_model": None, "verdict": checkers.rule_check(ep["final_answer"], ep["tool_outputs"])}
        else:
            res = checkers.llm_check(backend, ep["question"], ep["tool_outputs"], ep["final_answer"])
            rec = {**base, "checker_model": backend.describe(), **res}
        rec["timestamp"] = _now()
        return int(stores.checks.append(rec))

    return _run_parallel(tasks, one, workers, errors_path)
