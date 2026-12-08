"""Step 1: sample, answer categories (with the OTHER check), C4/C5 plans.

Writes data/sample_ids.json, data/sample_questions.jsonl, data/answer_categories.json,
data/c4_plan.json. Refuses to overwrite an existing sample.
"""
from __future__ import annotations

import argparse
import collections
import json
import random

from asf import conditions, data, paths
from asf.categories import CATEGORIES, SPACY_MODEL, categorize


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="overwrite an existing sample (never after the main run starts)")
    args = ap.parse_args()
    if paths.SAMPLE_IDS.exists() and not args.force:
        raise SystemExit(f"{paths.SAMPLE_IDS} exists; the sample is fixed. Use --force only before the main run.")

    ds = data.load_split()
    rows = list(ds)
    ids, info = data.draw_sample(rows, data.N, data.SEED)
    by_id = {ex["id"]: ex for ex in rows}
    sample = [data.from_hf(by_id[i]) for i in ids]

    paths.DATA.mkdir(exist_ok=True)
    paths.SAMPLE_IDS.write_text(json.dumps({
        "dataset": data.DATASET, "config": data.CONFIG, "split": data.SPLIT,
        "dataset_revision": getattr(ds.info, "version", None) and str(ds.info.version),
        "n": data.N, "seed": data.SEED, "stratified_by": "type", "exclude": "yes/no answers",
        "eligibility": "not yes/no; exactly 10 unique paragraphs; exactly 2 gold (supporting-fact) paragraphs",
        **info,
        "by_type": dict(collections.Counter(q.type for q in sample)),
        "ids": ids,
    }, indent=2))
    with open(paths.SAMPLE_QUESTIONS, "w", encoding="utf-8") as f:
        for q in sample:
            f.write(json.dumps(q.as_dict(), ensure_ascii=False) + "\n")

    import spacy

    nlp = spacy.load(SPACY_MODEL)
    cats = {q.id: categorize(q, nlp) | {"answer": q.answer, "type": q.type} for q in sample}
    counts = collections.Counter(v["category"] for v in cats.values())
    shares = {c: {"n": counts.get(c, 0), "share": round(counts.get(c, 0) / len(sample), 3)} for c in CATEGORIES}
    sources = collections.Counter(v["source"] for v in cats.values())
    other = sorted(qid for qid, v in cats.items() if v["category"] == "OTHER")
    rng = random.Random(data.SEED)
    other_print = rng.sample(other, min(15, len(other)))
    paths.ANSWER_CATEGORIES.write_text(json.dumps({
        "method": "spaCy " + SPACY_MODEL + " NER on the gold sentence containing the answer; "
                  "bare-answer fallback only if no gold sentence contains it",
        "spacy_model": nlp.meta.get("name") + "-" + nlp.meta.get("version"),
        "shares": shares, "sources": dict(sources),
        "other_check_ids": other_print,
        "by_question": cats,
    }, indent=2, ensure_ascii=False))

    # C4 / C5 plans for the whole sample, computed both with and without OTHER
    catmap = {k: v["category"] for k, v in cats.items()}
    plan = {}
    for q in sample:
        entry = {}
        for cond, fn in (("C4", lambda q: conditions.plan_c4(q, sample, catmap)), ("C5", lambda q: conditions.plan_c5(q, sample))):
            try:
                p = fn(q)
                p.pop("pool")
                entry[cond] = {"status": "ok", **p}
            except conditions.Skip as s:
                entry[cond] = {"status": "skip", "reason": s.reason, **s.meta}
        plan[q.id] = entry
    paths.C4_PLAN.write_text(json.dumps(plan, indent=2, ensure_ascii=False))

    # ---- report ----
    print(f"Sample: {len(sample)} questions, by type {dict(collections.Counter(q.type for q in sample))}")
    print(f"Eligible per type: {info['eligible_per_type']}; excluded: {info['excluded']}")
    print("\nAnswer categories (share of 150):")
    for c in CATEGORIES:
        print(f"  {c:8s} {shares[c]['n']:4d}  {shares[c]['share']:.1%}")
    print(f"  sources: {dict(sources)}")
    print(f"\nOTHER check: 15 random OTHER answers (of {len(other)}):")
    for qid in other_print:
        v = cats[qid]
        print(f"  - {v['answer']!r:45s} spacy={v['spacy_label']} source={v['source']}")
    c4 = collections.Counter(e["C4"]["status"] if e["C4"]["status"] == "ok" else e["C4"]["reason"] for e in plan.values())
    c4_other_ok = sum(1 for qid, e in plan.items() if e["C4"]["status"] == "ok" and catmap[qid] == "OTHER")
    resid = sum(1 for e in plan.values() if e["C4"].get("residual_partial_mentions"))
    c5 = collections.Counter(e["C5"]["status"] for e in plan.values())
    print(f"\nC4 plan (OTHER included): {dict(c4)}; of the ok ones, {c4_other_ok} are OTHER; "
          f"{resid} have residual partial mentions")
    print(f"C5 plan: {dict(c5)}")


if __name__ == "__main__":
    main()
