import json
from types import SimpleNamespace

import pytest

from asf import runner
from asf.agent import run_episode
from asf.backends import ModelTurn, OpenAICompatBackend
from asf.cost import BudgetExceeded, CostTracker
from tests.conftest import make_q


class FakeAgentBackend:
    """Always asks to search (up to `searches` times), then answers."""

    def __init__(self, searches=10, answer="Paris", calls_per_turn=1):
        self.searches, self.answer, self.per_turn = searches, answer, calls_per_turn
        self.n_chat = 0
        self.tools_seen = []

    def chat(self, messages, tools=None):
        self.n_chat += 1
        self.tools_seen.append(bool(tools))
        if tools and self.searches > 0:
            self.searches -= 1
            calls = [{"id": f"c{self.n_chat}_{i}", "name": "search", "arguments": {"query": "q"}} for i in range(self.per_turn)]
            return ModelTurn(content="", thinking=None, tool_calls=calls, prompt_tokens=10, completion_tokens=2)
        return ModelTurn(content=self.answer, thinking=None, tool_calls=[], prompt_tokens=10, completion_tokens=2)

    def describe(self):
        return {"kind": "fake"}


# ---------- agent loop ----------

def test_agent_caps_tool_calls_at_three():
    be = FakeAgentBackend(searches=10)
    ep = run_episode(be, "sys", "Q?", lambda q: "out")
    assert ep["tool_call_count"] == 3
    assert be.tools_seen == [True, True, True, False]  # 4th call without tools: must answer
    assert ep["final_answer"] == "Paris"
    assert ep["prompt_tokens"] == 40


def test_agent_parallel_calls_truncated_to_budget():
    be = FakeAgentBackend(searches=10, calls_per_turn=2)
    ep = run_episode(be, "sys", "Q?", lambda q: "out")
    assert ep["tool_call_count"] == 3 and ep["dropped_tool_calls"] == 1


def test_agent_direct_answer():
    ep = run_episode(FakeAgentBackend(searches=0, answer=" Lyon "), "sys", "Q?", lambda q: "out")
    assert ep["tool_call_count"] == 0 and ep["final_answer"] == "Lyon"


# ---------- runner resumability ----------

def test_runner_skips_finished_keys(tmp_path):
    q = make_q("q1", "Paris", ["Paris is the capital."], [f"d{i}" for i in range(9)])
    sample, cats = [q], {"q1": "GPE/LOC"}
    stores = runner.Stores(tmp_path)
    be = FakeAgentBackend(searches=0)
    n1 = runner.run_episodes("ARM", be, sample, ["C0", "C2"], sample, cats, stores, system_prompt="s")
    assert n1 == 2 and be.n_chat == 2
    # new process: reopen stores from disk, nothing reruns
    stores2 = runner.Stores(tmp_path)
    be2 = FakeAgentBackend(searches=0)
    n2 = runner.run_episodes("ARM", be2, sample, ["C0", "C2", "C3"], sample, cats, stores2, system_prompt="s")
    assert n2 == 1 and be2.n_chat == 1
    lines = (tmp_path / "episodes.jsonl").read_text().splitlines()
    assert len(lines) == 3
    assert [json.loads(l)["condition"] for l in lines] == ["C0", "C2", "C3"]
    # skipped C4 is logged, not run (no same-category candidate)
    runner.run_episodes("ARM", be2, sample, ["C4"], sample, cats, stores2, system_prompt="s")
    assert json.loads((tmp_path / "skips.jsonl").read_text())["reason"] == "no_candidate"


def test_runner_checks_skip_finished(tmp_path):
    q = make_q("q1", "Paris", ["Paris is the capital."], [f"d{i}" for i in range(9)])
    stores = runner.Stores(tmp_path)
    runner.run_episodes("ARM", FakeAgentBackend(searches=0), [q], ["C0", "C2"], [q], {"q1": "X"}, stores, system_prompt="s")
    assert runner.run_checks("ARM", "rule", None, stores) == 2
    assert runner.run_checks("ARM", "rule", None, runner.Stores(tmp_path)) == 0


# ---------- cost cap ----------

def test_cost_cap_stops_api_calls(tmp_path):
    tracker = CostTracker(tmp_path / "ledger.json", cap=0.01)
    n_created = {"n": 0}

    def create(**kwargs):
        n_created["n"] += 1
        msg = SimpleNamespace(content="ok", tool_calls=None)
        return SimpleNamespace(
            model="m", provider="p",
            choices=[SimpleNamespace(message=msg, finish_reason="stop")],
            usage=SimpleNamespace(prompt_tokens=1000, completion_tokens=1000, completion_tokens_details=None),
        )

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    be = OpenAICompatBackend("m", tracker, price_in_per_mtok=2.0, price_out_per_mtok=4.0, client=client)
    be.chat([{"role": "user", "content": "hi"}])  # costs $0.006
    be.chat([{"role": "user", "content": "hi"}])  # total $0.012 >= cap
    with pytest.raises(BudgetExceeded):
        be.chat([{"role": "user", "content": "hi"}])
    assert n_created["n"] == 2
    # cap persists across restarts
    with pytest.raises(BudgetExceeded):
        CostTracker(tmp_path / "ledger.json", cap=0.01).check()


# ---------- retry with backoff (unstable network) ----------

def test_backoff_retries_transient_errors_then_succeeds():
    import httpx
    from asf.backends import with_backoff

    calls, sleeps = {"n": 0}, []

    def flaky():
        calls["n"] += 1
        if calls["n"] < 4:
            raise httpx.ConnectError("wifi down")
        return "ok"

    assert with_backoff(flaky, sleep=sleeps.append) == "ok"
    assert calls["n"] == 4 and len(sleeps) == 3 and sleeps[0] < sleeps[2]


def test_backoff_does_not_retry_budget_or_bad_request():
    from asf.backends import with_backoff

    n = {"n": 0}

    def over():
        n["n"] += 1
        raise BudgetExceeded("cap")

    with pytest.raises(BudgetExceeded):
        with_backoff(over, sleep=lambda s: None)
    assert n["n"] == 1


def test_parallel_runner_logs_failures_and_resumes(tmp_path):
    q = make_q("q1", "Paris", ["Paris is the capital."], [f"d{i}" for i in range(9)])

    class Boom(FakeAgentBackend):
        def chat(self, messages, tools=None):
            raise RuntimeError("network gone")

    stores = runner.Stores(tmp_path)
    n = runner.run_episodes("ARM", Boom(), [q], ["C0", "C2", "C3"], [q], {"q1": "X"}, stores,
                            system_prompt="s", workers=4, errors_path=tmp_path / "errors.jsonl")
    assert n == 0 and len((tmp_path / "errors.jsonl").read_text().splitlines()) == 3
    n = runner.run_episodes("ARM", FakeAgentBackend(searches=0), [q], ["C0", "C2", "C3"], [q], {"q1": "X"},
                            runner.Stores(tmp_path), system_prompt="s", workers=4, errors_path=tmp_path / "errors.jsonl")
    assert n == 3
