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

OPENROUTER_BASE = "https://openrouter.ai/api/v1"
RETRY_MAX_ATTEMPTS = 12
RETRY_BASE_S, RETRY_CAP_S = 2.0, 120.0


def _retryable(exc: Exception) -> bool:
    import openai

    if isinstance(exc, (openai.APIConnectionError, openai.APITimeoutError, openai.RateLimitError,
                        openai.InternalServerError, httpx.TransportError)):
        return True
    return isinstance(exc, openai.APIStatusError) and exc.status_code in (408, 409, 429, 500, 502, 503, 504, 520, 522, 524)


def with_backoff(fn, *, attempts: int = RETRY_MAX_ATTEMPTS, sleep=time.sleep, on_retry=None):
    """Call fn(); on transient errors (unstable network, rate limits, 5xx) retry with
    exponential backoff and jitter, up to `attempts` tries."""
    import random

    for i in range(attempts):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if not _retryable(e) or i == attempts - 1:
                raise
            delay = min(RETRY_CAP_S, RETRY_BASE_S * 2 ** i) * (0.5 + random.random() / 2)
            if on_retry:
                on_retry(i + 1, e, delay)
            sleep(delay)


class OpenAICompatBackend:
    """OpenRouter arms. Cost from returned token counts x prices, against a hard cap.

    The API key is passed in by the caller (read from ~/.config/openrouter/key at
    runtime, see asf.secrets) and never stored anywhere but the HTTP client.
    """

    kind = "openai_compat"

    def __init__(self, model: str, cost_tracker, price_in_per_mtok: float, price_out_per_mtok: float,
                 extra_body: dict | None = None, api_key: str | None = None, base_url: str = OPENROUTER_BASE,
                 client=None, timeout: float = 180.0, temperature: float | None = 0):
        self.model = model
        self.extra_body = extra_body or {}
        self.tracker = cost_tracker
        self.price_in = price_in_per_mtok
        self.price_out = price_out_per_mtok
        self.temperature = temperature
        if client is None:
            from openai import OpenAI

            if not api_key:
                raise BackendError("no OpenRouter API key supplied")
            # retries are handled by with_backoff (longer horizon for unstable Wi-Fi)
            client = OpenAI(base_url=base_url, api_key=api_key, max_retries=0, timeout=timeout)
        self._client = client

    def describe(self) -> dict:
        return {"kind": self.kind, "model": self.model, "extra_body": self.extra_body,
                "temperature": self.temperature,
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
                if m.get("reasoning_details"):  # pass reasoning blocks back unchanged (needed with tools)
                    om["reasoning_details"] = m["reasoning_details"]
                out.append(om)
            elif m["role"] == "tool":
                out.append({"role": "tool", "tool_call_id": m["tool_call_id"], "content": m["content"]})
            else:
                out.append({"role": m["role"], "content": m["content"]})
        return out

    def chat(self, messages: list[dict], tools: list[dict] | None = None) -> ModelTurn:
        kwargs: dict[str, Any] = {"model": self.model, "messages": self._to_openai(messages)}
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        if tools:
            kwargs["tools"] = tools
        if self.extra_body:
            kwargs["extra_body"] = self.extra_body
        retries: list[str] = []

        def call():
            self.tracker.check()  # raises BudgetExceeded before any call once the cap is hit
            return self._client.chat.completions.create(**kwargs)

        t0 = time.perf_counter()
        resp = with_backoff(call, on_retry=lambda n, e, d: retries.append(f"{type(e).__name__} (retry {n}, {d:.0f}s)"))
        latency = time.perf_counter() - t0
        usage = resp.usage
        p_tok = getattr(usage, "prompt_tokens", None) or 0
        c_tok = getattr(usage, "completion_tokens", None) or 0
        details = getattr(usage, "completion_tokens_details", None)
        r_tok = getattr(details, "reasoning_tokens", None) if details is not None else None
        if r_tok is None:
            r_tok = getattr(usage, "reasoning_tokens", None)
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
        reasoning_details = getattr(msg, "reasoning_details", None)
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
                  "finish_reason": resp.choices[0].finish_reason,
                  "openrouter_cost": getattr(usage, "cost", None),
                  "reasoning_details": reasoning_details, "retries": retries},
        )
