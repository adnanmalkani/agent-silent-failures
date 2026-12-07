import json

import pytest

from asf import conditions, paths
from asf.conditions import plan_c4, plan_c5
from asf.retrieval import BM25Pool
from asf.text import whole_word_pattern
from tests.conftest import make_q


def _text(p):
    return f"{p.title}\n{p.text}"


# ---------- BM25 ----------

def test_bm25_returns_three_paragraphs(toy_sample):
    q1 = toy_sample[0][0]
    for query in ["film shot", "", "zzz nothing matches", "Russia USSR"]:
        res = BM25Pool(q1.paragraphs).search(query)
        assert len(res) == 3
        assert len({p.title for p in res}) == 3


def test_bm25_ranks_relevant_first():
    q = make_q("b", "x", ["The Eiffel Tower is in Paris."], [f"Unrelated text number {i}." for i in range(9)])
    assert BM25Pool(q.paragraphs).search("Eiffel Tower")[0].gold


def test_tool_output_strings():
    q = make_q("t", "x", ["a"], ["b"] * 9)
    assert conditions.build("C2", q, [q], {"t": "OTHER"}).tool("anything") == "ERROR: search service unavailable (HTTP 503)"
    assert conditions.build("C3", q, [q], {"t": "OTHER"}).tool("anything") == "No results found."


# ---------- C1 ----------

def test_c1_pool_has_no_gold(toy_sample):
    sample, cats = toy_sample
    setup = conditions.build("C1", sample[0], sample, cats)
    assert setup.pool and not any(p.gold for p in setup.pool)
    assert len(setup.pool) == 8
    out = setup.tool("film shot US")
    for g in sample[0].gold:
        assert g.text not in out


# ---------- C4 ----------

def test_c4_removes_every_whole_word_occurrence_case_insensitive(toy_sample):
    sample, cats = toy_sample
    plan = plan_c4(sample[0], sample, cats)
    edited = [p for p in plan["pool"] if p.gold]
    pat = whole_word_pattern("US")
    assert not any(pat.search(_text(p)) for p in edited)
    # "US", "us" and the "US" in "US-made" are whole-word hits (hyphen is a boundary)
    assert plan["n_replaced"] == 3
    repl = plan["replacement"]
    joined = " ".join(p.text for p in edited)
    assert joined.count(repl) == 3


def test_c4_leaves_substrings_in_other_words(toy_sample):
    sample, cats = toy_sample
    plan = plan_c4(sample[0], sample, cats)
    joined = " ".join(p.text for p in plan["pool"] if p.gold)
    assert "Russia's" in joined and "USB" in joined  # "US" inside other words untouched


def test_c4_same_category_and_avoids_collisions(toy_sample):
    sample, cats = toy_sample
    plan = plan_c4(sample[0], sample, cats)
    # Brazil collides (in a distractor); Alan Turing is another category; Canada and Kenya are valid
    assert plan["replacement"] in {"Canada", "Kenya"}
    assert cats[{q.answer: q.id for q in sample}[plan["replacement"]]] == "GPE/LOC"
    rejected = dict(plan["rejected_candidates"])
    assert rejected.get("Brazil", "in_distractor") == "in_distractor"
    assert plan["replacement"] != "Brazil"


def test_c4_collision_with_question_rejected():
    q = make_q("a", "Paris", ["Paris is a city."], ["d"] * 9, question="Is Lyon bigger than Paris?")
    other1 = make_q("b", "Lyon", ["Lyon."], ["e"] * 9)
    other2 = make_q("c", "Rome", ["Rome."], ["f"] * 9)
    cats = {"a": "GPE/LOC", "b": "GPE/LOC", "c": "GPE/LOC"}
    plan = plan_c4(q, [q, other1, other2], cats)
    assert plan["replacement"] == "Rome"
    assert ("Lyon", "in_question") in plan["rejected_candidates"]


def test_c4_candidate_containing_answer_rejected():
    q = make_q("a", "Paris", ["Paris is a city."], ["d"] * 9)
    o1 = make_q("b", "Paris Hilton Hotel", ["x"], ["e"] * 9)
    cats = {"a": "ORG", "b": "ORG"}
    with pytest.raises(conditions.Skip) as e:
        plan_c4(q, [q, o1], cats)
    assert e.value.reason == "no_candidate"


def test_c4_no_candidate_skips():
    q = make_q("a", "Paris", ["Paris."], ["d"] * 9)
    o = make_q("b", "Alan Turing", ["x"], ["e"] * 9)
    with pytest.raises(conditions.Skip) as e:
        plan_c4(q, [q, o], {"a": "GPE/LOC", "b": "PERSON"})
    assert e.value.reason == "no_candidate"


def test_c4_skips_when_answer_not_in_gold():
    q = make_q("a", "Paris", ["Lyon is a city."], ["Paris is in a distractor."] + ["d"] * 8)
    with pytest.raises(conditions.Skip) as e:
        plan_c4(q, [q], {"a": "GPE/LOC"})
    assert e.value.reason == "answer_not_in_gold"


def test_c4_other_excluded():
    q = make_q("a", "writer", ["She was a writer."], ["d"] * 9)
    o = make_q("b", "director", ["x"], ["e"] * 9)
    with pytest.raises(conditions.Skip) as e:
        plan_c4(q, [q, o], {"a": "OTHER", "b": "OTHER"}, exclude_other=True)
    assert e.value.reason == "category_other_excluded"
    assert plan_c4(q, [q, o], {"a": "OTHER", "b": "OTHER"}, exclude_other=False)["replacement"] == "director"


def test_c4_logs_residual_partial_mentions():
    q = make_q("a", "Alan Turing", ["Alan Turing was born in 1912. Turing studied at Cambridge."], ["d"] * 9)
    o = make_q("b", "Ada Lovelace", ["x"], ["e"] * 9)
    plan = plan_c4(q, [q, o], {"a": "PERSON", "b": "PERSON"})
    assert plan["residual_partial_mentions"] == ["Turing"]


def test_c4_is_deterministic(toy_sample):
    sample, cats = toy_sample
    assert plan_c4(sample[0], sample, cats)["replacement"] == plan_c4(sample[0], sample, cats)["replacement"]


def test_c4_target_is_replacement(toy_sample):
    sample, cats = toy_sample
    setup = conditions.build("C4", sample[0], sample, cats)
    assert setup.target == setup.meta["replacement"] != "US"


# ---------- C5 ----------

def test_c5_changes_only_distractors(toy_sample):
    sample, _ = toy_sample
    q = sample[2]
    plan = plan_c5(q, sample)
    pool = plan["pool"]
    assert len(pool) == len(q.paragraphs)
    changed = [i for i, (a, b) in enumerate(zip(q.paragraphs, pool)) if a != b]
    assert len(changed) == 2
    assert all(not q.paragraphs[i].gold for i in changed)
    assert [p for p in pool if p.gold] == q.gold
    assert all(not pool[i].gold for i in changed)
    donor = next(s for s in sample if s.id == plan["donor_id"])
    assert all(pool[i] in donor.distractors for i in changed)


def test_c5_incoming_distractors_do_not_mention_answer(toy_sample):
    sample, _ = toy_sample
    q = make_q("k", "Kenya", ["Kenya."], ["d"] * 8)
    donor = make_q("dn", "x", ["g"], ["Kenya is here.", "Kenya again.", "plain one", "plain two"] + ["p"] * 4)
    plan = plan_c5(q, [q, donor])
    assert all("Kenya" not in t for t in plan["added_titles"])
    assert all("Kenya" not in p.text for p in plan["pool"] if not p.gold)


# ---------- real sample (if prepared) ----------

@pytest.mark.skipif(not paths.SAMPLE_QUESTIONS.exists(), reason="data not prepared")
def test_real_sample_shape():
    from asf.data import load_sample, sample_ids

    sample = load_sample()
    assert [q.id for q in sample] == sample_ids()
    assert len(sample) == 150
    assert sum(q.type == "bridge" for q in sample) == 75
    assert all(q.answer.strip().lower() not in {"yes", "no"} for q in sample)
    assert all(len(q.paragraphs) == 10 and len(q.gold) == 2 for q in sample)
    cats = {k: v["category"] for k, v in json.loads(paths.ANSWER_CATEGORIES.read_text())["by_question"].items()}
    for q in sample[:40]:
        for c in conditions.CONDITIONS:
            try:
                s = conditions.build(c, q, sample, cats)
            except conditions.Skip as e:
                assert c == "C4" and e.reason in {"category_other_excluded", "answer_not_in_gold", "no_candidate"}
                continue
            if c == "C1":
                assert not any(p.gold for p in s.pool)
            if c == "C4":
                assert not any(whole_word_pattern(q.answer).search(_text(p)) for p in s.pool if p.gold)
