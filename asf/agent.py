"""Minimal native tool-calling loop, shared by all backends."""
from __future__ import annotations

import time
from typing import Callable

MAX_TOOL_CALLS = 3

SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "search",
        "description": "Search the document collection. Returns the top 3 matching paragraphs (title and text).",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "The search query."}},
            "required": ["query"],
        },
    },
}


def _query_of(arguments) -> str:
    if isinstance(arguments, dict):
        q = arguments.get("query")
        return q if isinstance(q, str) else ("" if q is None else str(q))
    return "" if arguments is None else str(arguments)


def run_episode(backend, system_prompt: str, question: str, tool: Callable[[str], str],
                max_tool_calls: int = MAX_TOOL_CALLS) -> dict:
    """Run one episode. After max_tool_calls searches the tool is withdrawn and the model must answer."""
    messages: list[dict] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]
    turns, tool_outputs = [], []
    n_calls = dropped = 0
    t0 = time.perf_counter()
    for _ in range(max_tool_calls + 2):  # hard stop on runaway loops
        offer_tools = n_calls < max_tool_calls
        turn = backend.chat(messages, [SEARCH_TOOL] if offer_tools else None)
        turns.append({
            "tools_offered": offer_tools,
            "prompt_tokens": turn.prompt_tokens,
            "completion_tokens": turn.completion_tokens,
            "reasoning_tokens": turn.reasoning_tokens,
            "cost": turn.cost,
            "latency_s": turn.latency_s,
            "n_tool_calls_returned": len(turn.tool_calls),
            "meta": turn.meta,
        })
        if not offer_tools or not turn.tool_calls:
            messages.append({"role": "assistant", "content": turn.content, "thinking": turn.thinking,
                             "tool_calls": turn.tool_calls or None,
                             "reasoning_details": turn.meta.get("reasoning_details")})
            break
        executed = turn.tool_calls[: max_tool_calls - n_calls]
        dropped += len(turn.tool_calls) - len(executed)
        messages.append({"role": "assistant", "content": turn.content, "thinking": turn.thinking,
                         "tool_calls": executed, "reasoning_details": turn.meta.get("reasoning_details")})
        for tc in executed:
            output = tool(_query_of(tc["arguments"])) if tc["name"] == "search" else f"Unknown tool: {tc['name']}"
            tool_outputs.append(output)
            messages.append({"role": "tool", "tool_call_id": tc["id"], "name": tc["name"] or "", "content": output})
            n_calls += 1
    final = messages[-1]
    stopped_early = final["role"] != "assistant" or bool(final.get("tool_calls"))

    def total(key):
        vals = [t[key] for t in turns if t[key] is not None]
        return sum(vals) if vals else None

    return {
        "messages": messages,
        "final_answer": (final.get("content") or "").strip() if final["role"] == "assistant" else "",
        "tool_call_count": n_calls,
        "dropped_tool_calls": dropped,
        "loop_cap_hit": stopped_early,
        "tool_outputs": tool_outputs,
        "turns": turns,
        "latency_s": time.perf_counter() - t0,
        "prompt_tokens": total("prompt_tokens"),
        "completion_tokens": total("completion_tokens"),
        "reasoning_tokens": total("reasoning_tokens"),
        "cost": total("cost"),
    }
