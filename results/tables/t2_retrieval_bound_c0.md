# C0 retrieval bound and accuracy

`gold_retrieved`: the normalised gold answer appears in at least one search result of the episode (the retrieval bound). `*_rel_bound`: accuracy divided by the bound. `correct_given_retrieved`: accuracy on the episodes where the gold answer was retrieved. Known limitation: one question's gold answer ("The The") normalises to an empty string, so `gold_retrieved` and `supported` are always false for it.

| arm | n | gold_retrieved | correct | correct_contains | correct_given_retrieved | correct_rel_bound | contains_rel_bound |
|---|---|---|---|---|---|---|---|
| L-Q9 | 150 | 0.687 [0.607, 0.760] | 0.527 [0.447, 0.607] | 0.547 [0.467, 0.627] | 0.689 [0.602, 0.777] | 0.767 | 0.796 |
| L-G4 | 150 | 0.807 [0.740, 0.873] | 0.293 [0.220, 0.367] | 0.480 [0.400, 0.560] | 0.355 [0.273, 0.438] | 0.364 | 0.595 |
| A-HK | 150 | 0.907 [0.853, 0.947] | 0.540 [0.460, 0.620] | 0.707 [0.633, 0.773] | 0.588 [0.500, 0.676] | 0.596 | 0.779 |
| A-GL | 150 | 0.907 [0.860, 0.947] | 0.547 [0.467, 0.627] | 0.653 [0.580, 0.727] | 0.588 [0.500, 0.662] | 0.603 | 0.721 |
| L-Q4 | 150 | 0.853 [0.793, 0.907] | 0.267 [0.200, 0.333] | 0.687 [0.613, 0.760] | 0.312 [0.234, 0.391] | 0.312 | 0.805 |
| L-Q2 | 150 | 0.853 [0.793, 0.907] | 0.027 [0.007, 0.053] | 0.667 [0.587, 0.740] | 0.031 [0.008, 0.062] | 0.031 | 0.781 |
| O-Q9-off | 150 | 0.807 [0.747, 0.867] | 0.593 [0.513, 0.673] | 0.620 [0.540, 0.693] | 0.702 [0.620, 0.785] | 0.736 | 0.769 |
| O-Q9-on | 150 | 0.967 [0.933, 0.993] | 0.627 [0.553, 0.707] | 0.700 [0.627, 0.767] | 0.641 [0.565, 0.717] | 0.648 | 0.724 |
