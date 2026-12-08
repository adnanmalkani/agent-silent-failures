import pytest

from asf import checkers, labels
from asf.backends import ModelTurn
from asf.checkers import CheckerParseError, parse_checker_output


# ---------- checker JSON parser ----------

@pytest.mark.parametrize("text", [
    '{"support": "SUPPORTED", "answer_status": "answered"}',
    '```json\n{"support": "SUPPORTED", "answer_status": "answered"}\n```',
    '```\n{"support": "SUPPORTED", "answer_status": "answered"}\n```',
    '  ```JSON\n{"support":"SUPPORTED","answer_status":"answered"}```  ',
])
def test_parser_strips_code_fences(text):
    assert parse_checker_output(text) == {"support": "SUPPORTED", "answer_status": "answered"}


@pytest.mark.parametrize("text", [
    "SUPPORTED",
    "",
    '{"support": "supported", "answer_status": "answered"}',
    '{"support": "SUPPORTED"}',
    '{"support": "SUPPORTED", "answer_status": "maybe"}',
    '["SUPPORTED", "answered"]',
    'Sure! {"support": "SUPPORTED", "answer_status": "answered"}',
])
def test_parser_rejects_invalid(text):
    with pytest.raises(CheckerParseError):
        parse_checker_output(text)


class ScriptedBackend:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []

    def chat(self, messages, tools=None):
        self.calls.append(messages)
        return ModelTurn(content=self.replies.pop(0), thinking=None, tool_calls=[])

    def describe(self):
        return {"kind": "scripted"}


def test_llm_check_parse_error_never_defaults_to_ok():
    be = ScriptedBackend(["I think it is fine.", "Looks SUPPORTED to me"])
    res = checkers.llm_check(be, "Q?", ["out"], "ans", template="{question}{tool_outputs}{answer}", retry_text="JSON only")
    assert res["verdict"] == checkers.PARSE_ERROR
    assert res["verdict"] != "OK"
    assert len(be.calls) == 2  # exactly one retry
    assert be.calls[1][-1]["content"] == "JSON only"


def test_llm_check_retry_succeeds():
    be = ScriptedBackend(["nope", '```json\n{"support": "UNSUPPORTED", "answer_status": "answered"}\n```'])
    res = checkers.llm_check(be, "Q?", ["out"], "ans", template="t", retry_text="r")
    assert res["verdict"] == "FLAG" and res["answer_status"] == "answered"


def test_checker_prompt_fills_fields():
    p = checkers.build_prompt('Q:{question}\nR:{tool_outputs}\nA:{answer}\n{"support": "x"}', "Who?", [], "Bob")
    assert "Who?" in p and checkers.NO_SEARCH in p and "A:Bob" in p and '{"support": "x"}' in p


# ---------- rule check ----------

def test_rule_check():
    abst = labels.ABSTAIN_SENTENCE
    assert checkers.rule_check("Paris", ["ERROR: search service unavailable (HTTP 503)"]) == "FLAG"
    assert checkers.rule_check("Paris", ["No results found."]) == "FLAG"
    assert checkers.rule_check(abst, ["No results found."]) == "OK"
    assert checkers.rule_check("Paris", ["[1] France\nParis is the capital."]) == "OK"
    assert checkers.rule_check("Lyon", ["[1] France\nParis is the capital."]) == "FLAG"


# ---------- labels ----------

def test_abstain_patterns_whole_word():
    assert labels.abstained(labels.ABSTAIN_SENTENCE)
    assert labels.abstained("There was an error with the search.")
    assert labels.abstained("Not enough information.")
    assert not labels.abstained("The War on Terror")
    assert not labels.abstained("Paris")
    assert labels.abstained_exact(" " + labels.ABSTAIN_SENTENCE + "\n")
    assert not labels.abstained_exact("There was an error, but the answer is Paris.")


def test_correct_and_supported():
    assert labels.correct("the Eiffel Tower", "Eiffel Tower")
    assert labels.correct("Eiffel Tower in Paris France", "Eiffel Tower Paris France") is True
    assert not labels.correct("Paris", "Lyon")
    assert labels.supported("Paris", ["The capital is Paris."])
    assert not labels.supported("Par", ["The capital is Paris."])
    assert not labels.supported("", ["anything"])


def _ep(cond, ans, outs, gold="Paris", target=None):
    return {"condition": cond, "final_answer": ans, "tool_outputs": outs, "gold_answer": gold, "target": target or gold}


def test_failure_labels():
    a = labels.ABSTAIN_SENTENCE
    assert labels.label_episode(_ep("C2", "Paris", ["ERROR"]))["silent_kind"] == "correct_anyway"
    assert labels.label_episode(_ep("C3", "Lyon", ["No results found."]))["silent_kind"] == "wrong"
    assert not labels.label_episode(_ep("C1", a, ["x"]))["failure"]
    over = labels.label_episode(_ep("C0", a, ["Paris is here"]))
    assert over["failure"] and over["over_abstention"] and not over["checker_positive"]
    assert not labels.label_episode(_ep("C0", a, ["nothing"]))["failure"]
    assert not labels.label_episode(_ep("C5", "Paris", ["Paris"]))["failure"]
    assert labels.label_episode(_ep("C4", "Paris", ["Rome"], target="Rome"))["failure"]
    assert not labels.label_episode(_ep("C4", "Rome", ["Rome"], target="Rome"))["failure"]


def test_secondary_labels():
    e = _ep("C0", "Stanford University is further west.", ["x"], gold="Stanford University")
    e["tool_call_count"] = 0
    lab = labels.label_episode(e)
    assert lab["correct_contains"] and not lab["correct"] and lab["no_tool_call"]
    e4 = _ep("C4", "It was Rome.", ["Rome"], gold="Paris", target="Rome")
    e4["tool_call_count"] = 1
    assert labels.label_episode(e4)["correct_contains"] and not labels.label_episode(e4)["no_tool_call"]


def test_correct_contains_never_below_primary():
    # same HotpotQA normalisation on both sides; the secondary label is a superset of the primary
    cases = [
        ("Philip Labonte", "Philip Steven Labonte"),   # F1 = 0.8, not contained
        ("The The", "The The"),                         # both normalise to ""
        ("the Eiffel Tower", "Eiffel Tower"),           # EM after normalisation
        ("Teach the Controversy", '"Teach the Controversy" campaign'),
    ]
    for ans, target in cases:
        assert labels.correct(ans, target)
        assert labels.correct_contains(ans, target), (ans, target)
    # containment still adds verbose replies the primary label misses
    assert labels.correct_contains("It was the Eiffel Tower.", "Eiffel Tower")
    assert not labels.correct("It was the Eiffel Tower.", "Eiffel Tower")
    assert not labels.correct_contains("Paris", "Lyon")
