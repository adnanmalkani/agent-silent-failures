import pytest

from asf.data import Paragraph, Question


def make_q(qid, answer, gold_texts, distractor_texts, question="Which one?", qtype="bridge"):
    paras = [Paragraph(f"{qid}-G{i}", t, True) for i, t in enumerate(gold_texts)]
    paras += [Paragraph(f"{qid}-D{i}", t, False) for i, t in enumerate(distractor_texts)]
    return Question(qid, question, answer, qtype, tuple(paras))


@pytest.fixture
def toy_sample():
    """Small synthetic sample: q1 asks about the US; others supply same-category answers."""
    q1 = make_q(
        "q1", "US",
        ["The film was shot in the US. Critics in the us praised it.", "Its sequel was also US-made by Russia's partner USB Ltd."],
        [f"Distractor {i} mentions Russia and the USSR and Brazil." for i in range(8)],
        question="Where was the film shot?",
    )
    q2 = make_q("q2", "Brazil", ["Brazil is big."], ["x"] * 8)          # collides: Brazil in q1 distractors
    q3 = make_q("q3", "Canada", ["Canada is cold."], ["y"] * 8)         # valid GPE candidate
    q4 = make_q("q4", "Alan Turing", ["Alan Turing was a mathematician."], ["z"] * 8)  # other category
    q5 = make_q("q5", "Kenya", ["Kenya is in Africa."], ["Kenya appears here."] + ["w"] * 7)
    cats = {"q1": "GPE/LOC", "q2": "GPE/LOC", "q3": "GPE/LOC", "q4": "PERSON", "q5": "GPE/LOC"}
    return [q1, q2, q3, q4, q5], cats
