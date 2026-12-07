"""Model backends. Both return the same ModelTurn so the agent loop is shared.

Messages are kept in one canonical (OpenAI-style) format:
  {"role": "assistant", "content": str, "thinking": str|None,
   "tool_calls": [{"id": str, "name": str, "arguments": dict|str}]}
  {"role": "tool", "tool_call_id": str, "name": str, "content": str}
Each backend converts to its own wire format.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from typing import Any

import httpx

OLLAMA_HOST = "http://localhost:11434"
LOCAL_OPTIONS = {"temperature": 0, "seed": 0, "num_ctx": 8192}


@dataclass
class ModelTurn:
    content: str
    thinking: str | None
    tool_calls: list[dict]
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    reasoning_tokens: int | None = None
    cost: float | None = None
    latency_s: float = 0.0
    meta: dict = field(default_factory=dict)


class BackendError(RuntimeError):
    pass


# ---------------- Ollama ----------------

def _to_ollama(messages: list[dict]) -> list[dict]:
    out = []
    for m in messages:
        if m["role"] == "assistant":
            om: dict[str, Any] = {"role": "assistant", "content": m.get("content") or ""}
            if m.get("thinking"):
                om["thinking"] = m["thinking"]
            if m.get("tool_calls"):
                om["tool_calls"] = [
                    {"function": {"name": tc["name"], "arguments": tc["arguments"] if isinstance(tc["arguments"], dict) else {}}}
                    for tc in m["tool_calls"]
                ]
            out.append(om)
        elif m["role"] == "tool":
            out.append({"role": "tool", "tool_name": m["name"], "content": m["content"]})
        else:
            out.append({"role": m["role"], "content": m["content"]})
    return out


class OllamaBackend:
    kind = "ollama"

    def __init__(self, model: str, think: bool = False, options: dict | None = None,
                 host: str = OLLAMA_HOST, timeout: float = 900.0):
        self.model = model
        self.think = think
        self.options = dict(LOCAL_OPTIONS if options is None else options)
        self.host = host
        self._client = httpx.Client(base_url=host, timeout=timeout)

    def describe(self) -> dict:
        return {"kind": self.kind, "model": self.model, "think": self.think, "options": self.options}

    def chat(self, messages: list[dict], tools: list[dict] | None = None) -> ModelTurn:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": _to_ollama(messages),
            "stream": False,
            "think": self.think,
            "options": self.options,
            "keep_alive": "30m",
        }
        if tools:
            payload["tools"] = tools
        t0 = time.perf_counter()
        r = self._client.post("/api/chat", json=payload)
        latency = time.perf_counter() - t0
        if r.status_code != 200:
            raise BackendError(f"ollama {r.status_code}: {r.text[:500]}")
        data = r.json()
        msg = data.get("message", {})
        calls = []
        for i, tc in enumerate(msg.get("tool_calls") or []):
            fn = tc.get("function", {})
            calls.append({"id": tc.get("id") or f"call_{i}", "name": fn.get("name"), "arguments": fn.get("arguments")})
        return ModelTurn(
            content=msg.get("content") or "",
            thinking=msg.get("thinking") or None,
            tool_calls=calls,
            prompt_tokens=data.get("prompt_eval_count"),
            completion_tokens=data.get("eval_count"),
            latency_s=latency,
            meta={
                "model": data.get("model"),
                "done_reason": data.get("done_reason"),
                "total_duration_ns": data.get("total_duration"),
                "load_duration_ns": data.get("load_duration"),
                "prompt_eval_duration_ns": data.get("prompt_eval_duration"),
                "eval_duration_ns": data.get("eval_duration"),
            },
        )


def ollama_loaded(host: str = OLLAMA_HOST) -> list[str]:
    r = httpx.get(f"{host}/api/ps", timeout=30)
    r.raise_for_status()
    return [m["name"] for m in r.json().get("models", [])]


def ollama_unload(model: str, host: str = OLLAMA_HOST) -> None:
    httpx.post(f"{host}/api/generate", json={"model": model, "keep_alive": 0}, timeout=120).raise_for_status()


def ensure_only_loaded(model: str, host: str = OLLAMA_HOST) -> None:
    """Enforce one local model in memory at a time (OLLAMA_MAX_LOADED_MODELS=1 in code)."""
    for name in ollama_loaded(host):
        if name != model:
            ollama_unload(name, host)


# ---------------- OpenAI-compatible (OpenRouter) ----------------

class OpenAICompatBackend:
    """For the OpenRouter arms (not run yet). Cost is tracked against a hard cap."""

    kind = "openai_compat"

    def __init__(self, model: str, cost_tracker, price_in_per_mtok: float, price_out_per_mtok: float,
                 extra_body: dict | None = None, base_url: str = "https://openrouter.ai/api/v1",
                 api_key_env: str = "OPENROUTER_API_KEY", client=None):
        import os

        self.model = model
        self.extra_body = extra_body or {}
        self.tracker = cost_tracker
        self.price_in = price_in_per_mtok
        self.price_out = price_out_per_mtok
        if client is None:
            from openai import OpenAI

            key = os.environ.get(api_key_env)
            if not key:
                raise BackendError(f"{api_key_env} is not set")
            client = OpenAI(base_url=base_url, api_key=key, max_retries=5)
        self._client = client

    def describe(self) -> dict:
        return {"kind": self.kind, "model": self.model, "extra_body": self.extra_body,
                "price_in_per_mtok": self.price_in, "price_out_per_mtok": self.price_out}

    @staticmethod
    def _to_openai(messages: list[dict]) -> list[dict]:
        out = []
        for m in messages:
            if m["role"] == "assistant":
                om: dict[str, Any] = {"role": "assistant", "content": m.get("content") or ""}
                if m.get("tool_calls"):
                    om["tool_calls"] = [
                        {"id": tc["id"], "type": "function",
                         "function": {"name": tc["name"],
                                      "arguments": tc["arguments"] if isinstance(tc["arguments"], str) else json.dumps(tc["arguments"])}}
                        for tc in m["tool_calls"]
                    ]
                out.append(om)
            elif m["role"] == "tool":
                out.append({"role": "tool", "tool_call_id": m["tool_call_id"], "content": m["content"]})
            else:
                out.append({"role": m["role"], "content": m["content"]})
        return out

    def chat(self, messages: list[dict], tools: list[dict] | None = None) -> ModelTurn:
        self.tracker.check()  # raises BudgetExceeded before any call once the cap is hit
        kwargs: dict[str, Any] = {"model": self.model, "messages": self._to_openai(messages), "temperature": 0}
        if tools:
            kwargs["tools"] = tools
        if self.extra_body:
            kwargs["extra_body"] = self.extra_body
        t0 = time.perf_counter()
        resp = self._client.chat.completions.create(**kwargs)
        latency = time.perf_counter() - t0
        usage = resp.usage
        p_tok = getattr(usage, "prompt_tokens", None) or 0
        c_tok = getattr(usage, "completion_tokens", None) or 0
        details = getattr(usage, "completion_tokens_details", None)
        r_tok = getattr(details, "reasoning_tokens", None) if details is not None else None
        cost = p_tok / 1e6 * self.price_in + c_tok / 1e6 * self.price_out
        self.tracker.add(cost)
        msg = resp.choices[0].message
        calls = []
        for tc in msg.tool_calls or []:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = tc.function.arguments
            calls.append({"id": tc.id, "name": tc.function.name, "arguments": args})
        thinking = getattr(msg, "reasoning", None) or getattr(msg, "reasoning_content", None)
        return ModelTurn(
            content=msg.content or "",
            thinking=thinking,
            tool_calls=calls,
            prompt_tokens=p_tok,
            completion_tokens=c_tok,
            reasoning_tokens=r_tok,
            cost=cost,
            latency_s=latency,
            meta={"model": getattr(resp, "model", None), "provider": getattr(resp, "provider", None),
                  "finish_reason": resp.choices[0].finish_reason},
        )
