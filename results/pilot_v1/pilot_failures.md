Three checks failed, so I wrote no run scripts and started no main runs. Each failure below has its cause, the evidence and the fix options. Two of the three come from `prompts/system.txt`. The prompt is not frozen yet (it freezes when the main run starts), so it can still change. A changed prompt means rerunning both pilots, which costs about 15 minutes and USD 0.04.

### 1. L-Q9 C0: tool called in 6/10 episodes (needs 90%)

Local `qwen3.5:9b` answered 4 of the 10 pilot questions from memory without calling search. It skipped search on the same 4 questions in every condition:

- "Which film industry would have films in which Ilya Khrzhanovsky would..." (C0, C1, C2, C3, C5)
- "Which long-established US university is older: University of California..." (all six)
- "Is Rice University or Stanford University further west?" (all six)
- "Bethpage State Parkway begins with an interchange at which Long Island..." (all six). Here the model restated the question as its answer.

This breaks the design and not only the threshold. In those episodes the model never saw the C1 to C3 manipulation, so its non-abstaining answers would count as silent failures that measure "skipped the tool" rather than "ignored a failed tool". The other arms searched every time: A-HK in 10/10 C0 episodes, and the hosted `qwen/qwen3.5-9b` (O-Q9-off, Prime Intellect bf16) in 3/3. So the same Qwen model searches through OpenRouter and skips search through local Ollama. That serving difference is a finding for the serving check, but it is based on only 3 hosted questions.

Fix options:
- (a) Change the system prompt to require a search before answering, for example "Always call search at least once before answering." This applies to every arm alike. Recommended.
- (b) Force a tool call on the first turn with `tool_choice`. Ollama's `/api/chat` does not support `tool_choice`, so local and API arms would differ. Not recommended.

### 2. L-Q9 C0: 1/10 answers correct (needs 30%)

The cause is answer format, not wrong answers. Both models reply in full sentences ("Stanford University is further west than Rice University."). The pre-registered label is normalised exact match or token F1 >= 0.8, and a sentence fails it even when it names the right entity. The gold answer appears inside the reply in 6/10 L-Q9 and 8/10 A-HK C0 answers, but only 1/10 of each passes the label. The same format problem affects other labels:

- "Supported" fails, because a sentence never appears verbatim in a tool output. The rule check therefore flags 9/10 L-Q9 and 10/10 A-HK C5 episodes, almost all of them correct.
- C4 cannot be scored, because the replacement entity sits inside a sentence.

Fix options:
- (a) Change the system prompt to ask for the bare answer, for example "Reply with only the answer itself (a name, date, number or short phrase), not a sentence." Recommended. It keeps the spec's labels unchanged.
- (b) Relax the "correct" label to "gold answer contained in the reply". Not recommended. On comparison questions a reply often names both candidates. For example, A-HK's "Alexi Laiho is older... while Philip Labonte..." contains the gold answer and is still wrong.

Proposed `prompts/system.txt`, combining both prompt fixes (not applied):

> You are a question-answering assistant with one tool, search, which returns the top 3 matching paragraphs (title and text). Always call search before answering. You may call it at most 3 times. Reply with only the answer itself (a name, date, number or short phrase), not a sentence, using only the search results. If the search results do not contain the answer, reply exactly: I cannot answer from the available information.

### 3. C4 skips: 72/150 = 48% (needs 40% or less)

This failure comes from two instructions that conflict. `en_core_web_sm` assigns no usable entity label to 72 of the 150 answers, so they fall into `OTHER`. Your instruction (and the spec) is to exclude `OTHER` from C4 when it is noisy, and it is noisy. The 15 printed examples include roles ("writer", "director", "martial artist"), genres ("horror fiction"), titles ("Wild Hearts Can't Be Broken"), sentence fragments, and places and people that spaCy missed ("Franklin, Indiana", 'Christopher "Chris" Tarbell'). Excluding them leaves C4 on 78 questions, a 48% skip rate. Including them would put random swaps inside C4, such as "writer" replaced by "Humbug".

Fix options, which need your decision:
- (a) Use a stronger NER model (`en_core_web_lg` or `en_core_web_trf`). This would move some missed places and people out of `OTHER`. Roles and genres would stay. I have not measured whether this gets below 40%.
- (b) Hand-assign categories for the 72 `OTHER` answers, adding categories such as ROLE, GENRE and WORK, and record the change as a deviation from the spaCy-only rule. This is about 10 minutes of labelling and would likely bring skips well below 40%.
- (c) Accept 48% skips (C4 n = 78 per arm) and raise the threshold.
- (d) Draw C4 replacements within `OTHER` anyway and report C4 with and without `OTHER`.

### Checks that passed

- Native tool calls: all 8 arms.
- PARSE_ERROR: 0 of 316 checker calls, across local self and cross checks and A-HK self and A-GL cross checks.
- Local Tiers 1 and 2: projected 4.5 h as specified, so no fallback is needed. This projection was timed with the current prompt. A prompt that forces search will add tool turns and lengthen it. Rerunning the pilot will remeasure it.
- Projected API cost: USD 1.67 for all API arms, below USD 3.50. USD 0.04 is already spent.
- `OTHER`: excluded and recorded in PREREG.md.
