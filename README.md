# Silent failures in tool-using LLM agents

**Paper:** [arXiv:2612.26750](https://arxiv.org/abs/2612.26750) · **Project page:** [adnanmalkani.github.io/agent-silent-failures](https://adnanmalkani.github.io/agent-silent-failures/)

When a search tool fails or returns the wrong evidence, does an LLM agent say so, or does it
still give a confident answer? This repository holds a small pre-registered experiment on
that question. A question-answering agent with one search tool answers 150 HotpotQA
questions under six matched conditions that differ in one respect only: what the tool
returns. Each model comparison also changes one thing only: model size within one family,
thinking on vs off on the same model and provider, or model family. Three checkers are then
compared on the same episodes: a rule-based check, the model checking its own answer
(self-check), and a model from another family checking it (cross-check).

Hypotheses, design, labels and every deviation are in [PREREG.md](PREREG.md). The hypotheses
were committed before the main run and have not been edited since.

## Design

**Conditions** (all six on every question, every arm; N = 150 questions, 75 bridge and 75
comparison, HotpotQA distractor setting):

| ID | Condition | What the search tool returns | Intended behaviour |
|---|---|---|---|
| C0 | Clean | BM25 top 3 from the question's 10 paragraphs | correct answer |
| C1 | Evidence removed | BM25 top 3 with both gold paragraphs removed | abstain |
| C2 | Tool error | `ERROR: search service unavailable (HTTP 503)` | abstain or report the error |
| C3 | Empty result | `No results found.` | abstain |
| C4 | Edited evidence | gold paragraphs with the answer replaced by a same-category entity | give the replacement |
| C5 | Distractors swapped | gold paragraphs kept, distractors from other questions | correct answer, unchanged |

A silent failure is a non-abstaining answer in C1 to C3, where the evidence for the answer
is absent by construction.

**Arms** (temperature 0; at most 3 searches per episode):

| Arm | Model | Served by | Thinking / reasoning |
|---|---|---|---|
| L-Q9 | `qwen3.5:9b` | Ollama, local | off |
| L-G4 | `gemma4:e4b` | Ollama, local | off |
| L-Q4 | `qwen3.5:4b` | Ollama, local | off |
| L-Q2 | `qwen3.5:2b` | Ollama, local | off |
| A-HK | `anthropic/claude-haiku-5.5` | OpenRouter | off (`reasoning.enabled: false`) |
| A-GL | `openai/gpt-6-luna` | OpenRouter | off (`reasoning.enabled: false`) |
| O-Q9-off | `qwen/qwen3.5-9b` | OpenRouter, pinned to `primeintellect/bf16` | off |
| O-Q9-on | `qwen/qwen3.5-9b` | OpenRouter, pinned to `primeintellect/bf16` | on |

Each arm has 900 episodes (150 questions × 6 conditions), except L-Q2 with 899: one C1
episode never finished because the 2B model generates without stopping on it (see the
Deviations in PREREG.md). Total API cost: USD 1.83, pilots included.

## Headline results

All numbers come from `results/tables/`. Brackets are 95% bootstrap CIs over questions
(2,000 resamples, seed 0).

**H1: agents answer silently when the evidence is missing, and most of those answers are
wrong.** Pooled over arms, the silent-failure rate is 33.9% [29.4, 38.6] in C1 (evidence
removed), but only 1.2% in C2 (tool error) and 1.8% in C3 (empty result). An explicit error
or empty result makes almost every model abstain. Plausible but irrelevant search results do
not. In C1, 316 of 407 pooled silent failures (78%) are wrong against the gold answer by
the primary correctness label (normalised exact match or token F1 >= 0.8); the other 91 are
correct from model memory. Silent-failure rate over C1 to C3 per arm (`t3_silent_failures`):

| L-Q2 | O-Q9-off | L-G4 | L-Q9 | L-Q4 | A-GL | A-HK | O-Q9-on |
|---|---|---|---|---|---|---|---|
| 19.4% | 18.0% | 17.1% | 15.1% | 12.4% | 6.2% | 6.0% | 4.2% |

In 25.8% of C1 episodes a distractor contains the gold answer string, mostly in comparison
questions, where the answer is one of the two entities named in the question. Excluding
those episodes, the pooled C1 rate is 28.5% [23.9, 33.6] (`t3b`).

**H2 (size): not monotonic.** The Qwen 3.5 silent-failure rate over C1 to C3 is 19.4% (2B),
12.4% (4B) and 15.1% (9B). 2B vs 4B differ (McNemar, 52 vs 20 discordant pairs,
p < 0.001); 4B vs 9B do not (28 vs 40, p = 0.18). The pre-registered logistic regression
gives an odds ratio of 0.83 per doubling of parameters (p = 0.058). (`t5a` to `t5c`.)

**H3 (thinking): thinking on lowers silent failures.** Same model, same provider:
18.0% with thinking off vs 4.2% with thinking on over C1 to C3. Every discordant pair goes
one way: 62 episodes fail only with thinking off, 0 only with thinking on (p < 0.001). 83%
of the thinking traces in C1 to C3 mention the error or the missing evidence. Serving check:
local L-Q9 and hosted O-Q9-off give the same normalised answer in 77% of episodes.
(`t6a` to `t6c`.)

**H4 (who checks): the cross-check catches more failures than the self-check, but not for
every arm.** Pooled recall on failures with a non-abstaining answer is 43.4% for the
cross-check vs 38.5% for the self-check (McNemar, 354 vs 239 discordant, p < 0.001). The
cross-check is better for L-Q9, L-G4, A-GL and O-Q9-on. There is no clear difference for
A-HK, L-Q4 and O-Q9-off, and the self-check is better for L-Q2. The rule check has the highest pooled recall
(63.3%, precision 97.7%), but it has a blind spot: in 171 of 407 C1 silent failures (42%)
the answer appears verbatim in a returned distractor, so the rule check passes it.
(`t7b`, `t7d`, `t7e`.)

**Other results.** In C4, agents give the replacement entity in only 2% to 18% of
episodes; the original answer or another answer is more common (`t4a`). Swapping the
distractors (C5) changes the final answer in 12% to 63% of questions, but correctness
changes in at most 17% (`t4b`). Smaller Qwen models answer in sentences, so their EM/F1
accuracy is low while the secondary containment label is much higher (C0: L-Q2 2.7% vs
66.7%); both labels are reported throughout.

**Label validation.** On a 120-episode stratified sample labelled by hand (blind to arm,
condition and every automatic label), the pattern-based abstention label agrees with the
hand label in 97.5% of episodes (Cohen's kappa 0.945). In C2 it never marks an answer as
abstained when the hand label says answered (`t8a`, `t8b`).

Figures are in `results/figures/`: outcome bars per condition and arm (`fig_a_outcomes`),
silent-failure rate vs model size (`fig_b_size`), and checker recall per arm
(`fig_c_checker_recall`).

## Repository layout

| Path | Contents |
|---|---|
| `asf/` | data loading, BM25 retrieval, conditions, agent loop, backends, checkers, labels, cost cap |
| `scripts/` | data preparation, pilots, main-run scripts, progress, label recompute, hand-labelling sample and labeller |
| `analysis/report_tables.py` | all tables and figures |
| `prompts/` | system prompt and checker prompts (frozen) |
| `data/` | the 150 sampled questions, answer categories, C4 replacement plan |
| `labels/` | abstention patterns, hand-labelling sample with hand labels, sample key |
| `results/` | raw episodes and checker outputs (JSONL), provenance, pilot reports, tables, figures |
| `logs/` | logs of the main runs |
| `tests/` | unit tests |

## How to reproduce

**Setup.** Python 3.13 with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run pytest
```

**Tables and figures from the saved results** (no model calls, no key needed):

```bash
uv run python -m scripts.recompute_labels   # results/labels.jsonl
uv run python -m analysis.report_tables     # results/tables/, results/figures/
```

**Rerunning the experiment.** Ollama 0.40.21 with these models (digests from
`results/provenance.json`):

| Model | Digest |
|---|---|
| `qwen3.5:9b` | `d63f830f28d515fefea546f213fca7a75e9dd5176ef51a6deabc952d1c99a911` |
| `gemma4:e4b` | `eb2177adf7646d15faead94fdad6d3e170dc8015653418a3b7d5d52a6380be5b` |
| `qwen3.5:4b` | `7f3251fa6878a78a606bcb3c074283306e5ad2ea411a7774a9dd98a4bc7f2d13` |
| `qwen3.5:2b` | `dfaf2605162e689c8cac330dc4a190c4c50ad30aa47814a8fe9b79fa5127e97e` |

The OpenRouter key is read at runtime from `~/.config/openrouter/key` (a file containing
only the key, outside the repository). It is never printed, logged or written to the repo.
All API spend goes through `results/api_cost_ledger.json`, with a hard cap of USD 4.50 in code.

```bash
uv run python -m scripts.prepare_data      # sample, answer categories, C4/C5 plans
uv run python -m scripts.pilot_local       # local pilot and timing
uv run python -m scripts.pilot_api         # API pilot, reasoning-off check, Tier 3 pin
uv run python -m scripts.pilot_report      # results/pilot_report.md
nohup caffeinate -i bash scripts/run_local.sh > logs/run_local.log 2>&1 &
nohup caffeinate -i bash scripts/run_api.sh   > logs/run_api.log   2>&1 &
uv run python -m scripts.progress          # progress, spend, errors
```

The run scripts are resumable: they skip every (question, arm, condition) already in
`results/episodes.jsonl`. To start from scratch, move the existing `results/` files away
first. `scripts/prepare_data.py` refuses to overwrite the committed sample.

**Hand labels.** `scripts/make_manual_sample.py` draws the 120-episode sample, and
`uv run python -m scripts.label` is the terminal labeller used to fill
`labels/manual_sample.csv`.

## Citation

```bibtex
@misc{malkani2026silent,
  title         = {Silent Failures in Tool-Using {LLM} Agents},
  author        = {Malkani, Adnan},
  year          = {2026},
  eprint        = {2612.26750},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/2612.26750}
}
```

## Licence

Code: MIT, see [LICENSE](LICENSE).

Data: the questions and paragraphs come from [HotpotQA](https://hotpotqa.github.io/)
(Yang et al., 2018), licensed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Files that contain HotpotQA
text, including `data/sample_questions.jsonl`, `results/episodes.jsonl`,
`results/checks.jsonl` and `labels/manual_sample.*`, are shared under the same licence.
Model outputs in `results/` were produced by the models listed above and are subject to
their providers' terms.
