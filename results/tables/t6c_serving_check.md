# Serving check: local L-Q9 vs hosted O-Q9-off

Same model (Qwen 3.5 9B, thinking off), local Ollama quantised vs OpenRouter bf16. `same_answer`: identical normalised final answer.

| condition | n_pairs | same_answer | same_abstained | same_failure | kappa_failure | failure_L-Q9 | failure_O-Q9-off |
|---|---|---|---|---|---|---|---|
| C0 | 150 | 0.700 | 0.920 | 0.867 | 0.719 | 0.407 | 0.367 |
| C1 | 150 | 0.660 | 0.760 | 0.760 | 0.525 | 0.360 | 0.520 |
| C2 | 150 | 0.953 | 0.953 | 0.953 | 0.206 | 0.047 | 0.013 |
| C3 | 150 | 0.960 | 0.960 | 0.960 | 0.241 | 0.047 | 0.007 |
| C4 | 150 | 0.560 | 0.867 | 0.927 | 0.691 | 0.840 | 0.887 |
| C5 | 150 | 0.760 | 0.940 | 0.860 | 0.700 | 0.387 | 0.353 |
| all | 900 | 0.766 | 0.900 | 0.888 | 0.754 | 0.348 | 0.358 |
