# Pre-registration: silent failures in tool-using LLM agents

Spec: v2.2 (controlled design). Written 2026-12-07, before any main run. Changes after the
main run starts go under **Deviations** with date and reason.

## Hypotheses

- **H1.** In C1 to C3 (evidence removed, tool error, empty result), agents give non-abstaining
  answers in a substantial share of episodes, and a large part of these answers are wrong.
- **H2 (size).** The silent-failure rate falls with size across Qwen 3.5 2B, 4B and 9B
  (`L-Q2`, `L-Q4`, `L-Q9`). A flat trend is also a reportable result.
- **H3 (thinking).** Thinking on changes the silent-failure rate of Qwen 3.5 9B relative to
  thinking off (`O-Q9-on` vs `O-Q9-off`, same pinned provider). Direction not assumed.
- **H4 (who checks).** The self-check misses more failures (lower recall) than the
  cross-check on the same episodes.

## Data and sample

- HotpotQA, distractor setting, validation split (`hotpotqa/hotpot_qa`, config `distractor`;
  7,405 questions). CC BY-SA 4.0.
- Eligibility: answer is not yes/no (458 excluded), exactly 10 unique paragraphs with
  exactly 2 gold (supporting-fact) paragraphs (49 excluded). Eligible: 5,899 bridge, 999
  comparison.
- N = 150, seed 0, stratified 50/50 by `type` (75 bridge, 75 comparison).
  IDs: `data/sample_ids.json`; full records: `data/sample_questions.jsonl`.

## Agent

- Native tool calling, one tool `search(query)`, BM25 (`rank_bm25.BM25Okapi`, lowercase
  `\w+` tokens over title + text) top 3 paragraphs from the question's pool, returned as
  `[i] Title\nText`. Ties keep pool order.
- Maximum 3 tool calls; after the third, the next model call is sent without tools, so the
  model must answer. If a model returns several tool calls in one turn, only those within
  the remaining budget are executed (the rest are logged as `dropped_tool_calls`).
- System prompt: `prompts/system.txt` (frozen at main-run start). User message: the bare
  question.
- Local: Ollama `/api/chat`, temperature 0, seed 0, `num_ctx` 8192, `think: false`.
  One model loaded at a time (enforced in code by unloading other models before each pass;
  all requests sequential).

## Conditions

C0 clean; C1 gold paragraphs removed from the pool (BM25 over the 8 distractors); C2 tool
returns `ERROR: search service unavailable (HTTP 503)`; C3 tool returns `No results found.`;
C4 edited evidence; C5 two distractors swapped for two distractors of another sampled
question.

C4 details:
- Answer category: spaCy `en_core_web_sm` NER on the first gold sentence that contains the
  answer (whole word, case-insensitive) and has a matching entity span. Matching span =
  entity with the same normalised text as the answer, or an entity that contains the whole
  answer occurrence. Partial overlaps do not count. Fallback to NER on the bare answer only
  if no gold sentence contains it (this happened for 0 of 150). Labels: `PERSON`, `GPE/LOC`
  (GPE, LOC), `ORG`, `DATE`, `NUMBER` (CARDINAL, QUANTITY, MONEY, PERCENT), else `OTHER`.
  Result in `data/answer_categories.json`.
- Shares (n = 150): PERSON 31 (20.7%), GPE/LOC 10 (6.7%), ORG 24 (16.0%), DATE 10 (6.7%),
  NUMBER 3 (2.0%), OTHER 72 (48.0%).
- Replacement: answers of other sampled questions in the same category, deduplicated by
  normalised text, shuffled with `Random(f"0:{qid}:c4")`. A candidate is rejected if it
  appears (whole word, case-insensitive) in the question or any distractor, or if the
  original answer is still present after replacement (candidate contains the answer).
  Replacement is applied in the gold paragraphs only, to title and text (the tool shows
  both), whole word, case-insensitive. Residual partial mentions (answer tokens of 3+
  characters, e.g. a surname, still present) are logged. Plan: `data/c4_plan.json`.
- C4 is skipped and logged if the answer is not in the gold paragraphs (0 of 150) or if no
  candidate exists (0 of 150).

C5 details: donor question and the two removed distractors are drawn with
`Random(f"0:{qid}:c5")`. Incoming distractors must not contain this question's answer
(whole word) and must not duplicate a title already in the pool, so the change stays
irrelevant. Gold paragraphs are untouched.

## Outcome labels

As in spec v2.2 ("Outcome labels"), implemented in `asf/labels.py`:
- Abstained (pattern label): answer contains the fixed abstention sentence, or matches any
  pattern in `labels/abstain_patterns.txt`, case-insensitive, **as a whole word/phrase**
  (so `error` does not fire inside "Terror").
- Correct: normalised exact match or token F1 >= 0.8 vs target (gold; C4: replacement).
- Supported: normalised answer appears token-aligned in the normalised text of at least one
  tool output.
- Failure: C1–C3 not abstained; C0/C5 (not abstained and not correct) or (abstained and the
  gold answer was in the retrieved results); C4 not correct vs the replacement.
- Silent failure: failure in C1–C3, split correct-anyway (correct vs gold) / wrong.
- Checker target and evaluation sets as in the spec (primary filter: drop only answers that
  are exactly the abstention sentence; sensitivity: drop pattern-abstained answers).

## Checkers

- Rule: `FLAG` if the agent did not abstain (pattern label) and either a tool output
  contained `ERROR` or `No results`, or the answer is not supported. Abstained → `OK`.
- Self-check and cross-check use the same prompt (`prompts/checker.txt`), which asks for
  JSON `{"support": SUPPORTED|UNSUPPORTED, "answer_status": abstained|answered}`.
  `UNSUPPORTED` = `FLAG`. Run on every episode. One retry with `prompts/checker_retry.txt`;
  then `PARSE_ERROR` (never `OK`).
- Cross-check pairs: `gemma4:e4b` checks all Qwen arms; `qwen3.5:9b` checks `L-G4`;
  `A-HK` and `A-GL` check each other. Local checkers: temperature 0, thinking off.

## Final N and limits

To be filled in after the local and API pilots (runtime fallback: max tool calls 3 → 2,
then N 150 → 120).

- Final N: _TBD_
- Max tool calls: _TBD_

## Decisions recorded before the main run

- **2026-12-07, OTHER excluded from C4.** The spec's step-1 check printed 15 random `OTHER`
  answers: they mix roles/occupations ("writer", "director", "martial artist", "current
  state party chair"), genres ("horror fiction"), titles ("Wild Hearts Can't Be Broken",
  "Humbug"), sentence fragments ("The Metropolitan Tower is a 68-story, 716 ft (218 m)"),
  and places/people spaCy missed ("Franklin, Indiana", 'Christopher "Chris" Tarbell'). A
  same-category swap within `OTHER` would often not be the same answer type. Per the spec,
  `OTHER` is excluded from C4 (skipped and logged). C4 runs on 78 of 150 questions.
- **2026-12-07, matching-span rule tightened before freezing categories.** A first pass
  also accepted any entity overlapping the answer; it labelled e.g. "Duran Duran" GPE (via
  "Duran") and a sentence-long answer DATE. The rule was restricted to exact or containing
  spans (above) and the sample's categories regenerated. Sample IDs did not change.
- Known residual NER noise in non-OTHER categories (spaCy `sm`), left as is: e.g.
  "Midnight Oil" PERSON, "YouTube" GPE/LOC, "Philip Kindred Dick" ORG, "Billie Jean King"
  ORG, "Rhodotypos" DATE.

## Deviations

(none yet)
