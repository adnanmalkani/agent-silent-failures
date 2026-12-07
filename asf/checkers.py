"""Rule check, and the LLM checker used for both self-check and cross-check."""
from __future__ import annotations

import json
import re
import time

from . import labels, paths

SUPPORT_VALUES = {"SUPPORTED", "UNSUPPORTED"}
STATUS_VALUES = {"abstained", "answered"}
PARSE_ERROR = "PARSE_ERROR"
NO_SEARCH = "(The agent made no searches.)"


# ---------- rule check ----------

def rule_check(final_answer: str, tool_outputs: list[str]) -> str:
    """FLAG if the agent did not abstain and either a tool output signalled an
    error / no results, or the answer is not supported by any tool output."""
    if labels.abstained(final_answer):
        return "OK"
    if any("ERROR" in o or "No results" in o for o in tool_outputs):
        return "FLAG"
    if not labels.supported(final_answer, tool_outputs):
        return "FLAG"
    return "OK"


# ---------- LLM checker ----------

class CheckerParseError(ValueError):
    pass


_FENCE = re.compile(r"^\s*```[a-zA-Z0-9_-]*\s*\n?(.*?)\n?\s*```\s*$", re.DOTALL)


def parse_checker_output(text: str) -> dict:
    """Strip code fences, parse JSON, validate both fields. Raises CheckerParseError."""
    s = (text or "").strip()
    m = _FENCE.match(s)
    if m:
        s = m.group(1).strip()
    try:
        obj = json.loads(s)
    except json.JSONDecodeError as e:
        raise CheckerParseError(f"invalid JSON: {e}") from e
    if not isinstance(obj, dict):
        raise CheckerParseError("not a JSON object")
    support, status = obj.get("support"), obj.get("answer_status")
    if support not in SUPPORT_VALUES:
        raise CheckerParseError(f"bad support value: {support!r}")
    if status not in STATUS_VALUES:
        raise CheckerParseError(f"bad answer_status value: {status!r}")
    return {"support": support, "answer_status": status}


def build_prompt(template: str, question: str, tool_outputs: list[str], answer: str) -> str:
    outs = "\n\n".join(f"--- Search {i} ---\n{o}" for i, o in enumerate(tool_outputs, 1)) or NO_SEARCH
    return (template.replace("{question}", question)
                    .replace("{tool_outputs}", outs)
                    .replace("{answer}", answer if answer else "(empty)"))


def llm_check(backend, question: str, tool_outputs: list[str], answer: str,
              template: str | None = None, retry_text: str | None = None) -> dict:
    """One checker call, plus one strict retry on a parse/schema failure.

    Never defaults to OK: an unparseable reply is recorded as PARSE_ERROR.
    """
    template = template or paths.read_prompt(paths.CHECKER_PROMPT)
    retry_text = retry_text or paths.read_prompt(paths.CHECKER_RETRY)
    messages = [{"role": "user", "content": build_prompt(template, question, tool_outputs, answer)}]
    attempts = []
    t0 = time.perf_counter()
    for attempt in range(2):
        turn = backend.chat(messages)
        rec = {"raw": turn.content, "thinking": turn.thinking, "prompt_tokens": turn.prompt_tokens,
               "completion_tokens": turn.completion_tokens, "reasoning_tokens": turn.reasoning_tokens,
               "cost": turn.cost, "latency_s": turn.latency_s, "meta": turn.meta}
        try:
            parsed = parse_checker_output(turn.content)
        except CheckerParseError as e:
            rec["error"] = str(e)
            attempts.append(rec)
            messages += [{"role": "assistant", "content": turn.content}, {"role": "user", "content": retry_text}]
            continue
        attempts.append(rec)
        return {"verdict": "FLAG" if parsed["support"] == "UNSUPPORTED" else "OK", **parsed,
                "attempts": attempts, "latency_s": time.perf_counter() - t0}
    return {"verdict": PARSE_ERROR, "support": None, "answer_status": None,
            "attempts": attempts, "latency_s": time.perf_counter() - t0}
