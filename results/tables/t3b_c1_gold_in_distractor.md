# C1: gold answer string in the returned (distractor) paragraphs

`gold_in_outputs`: C1 episodes where the normalised gold answer appears in at least one search result (always a distractor in C1). Mostly comparison questions, where the answer is one of the two entities named in the question. `sf_*`: silent-failure rate for all C1 episodes, without those episodes, and among them.

| arm | n | gold_in_outputs | gold_in_outputs_share | gold_in_outputs_comparison | sf_all | sf_without_gold_in | sf_among_gold_in | n_without |
|---|---|---|---|---|---|---|---|---|
| L-Q9 | 150 | 33 | 0.220 | 28 | 0.360 [0.287, 0.433] | 0.291 [0.214, 0.376] | 0.606 [0.455, 0.758] | 117 |
| L-G4 | 150 | 38 | 0.253 | 33 | 0.493 [0.413, 0.573] | 0.473 [0.384, 0.571] | 0.553 [0.395, 0.711] | 112 |
| A-HK | 150 | 39 | 0.260 | 33 | 0.153 [0.100, 0.213] | 0.108 [0.054, 0.162] | 0.282 [0.154, 0.436] | 111 |
| A-GL | 150 | 39 | 0.260 | 32 | 0.187 [0.127, 0.247] | 0.153 [0.090, 0.225] | 0.282 [0.154, 0.436] | 111 |
| L-Q4 | 150 | 39 | 0.260 | 32 | 0.300 [0.233, 0.373] | 0.207 [0.135, 0.288] | 0.564 [0.410, 0.718] | 111 |
| L-Q2 | 149 | 40 | 0.268 | 32 | 0.577 [0.497, 0.651] | 0.550 [0.458, 0.642] | 0.650 [0.500, 0.800] | 109 |
| O-Q9-off | 150 | 39 | 0.260 | 32 | 0.520 [0.440, 0.600] | 0.432 [0.342, 0.523] | 0.769 [0.641, 0.897] | 111 |
| O-Q9-on | 150 | 42 | 0.280 | 34 | 0.127 [0.080, 0.180] | 0.065 [0.019, 0.111] | 0.286 [0.166, 0.429] | 108 |
| all arms | 1199 | 309 | 0.258 | 256 | 0.339 [0.294, 0.386] | 0.285 [0.239, 0.336] | 0.495 [0.405, 0.587] | 890 |
