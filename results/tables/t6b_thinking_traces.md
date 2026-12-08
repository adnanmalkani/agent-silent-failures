# H3: thinking traces that mention the error or missing evidence (O-Q9-on)

Share of episodes with a non-empty thinking trace whose trace matches any of these case-insensitive patterns (defined at analysis time, not pre-registered): `error`, `unavailable`, `\b503\b`, `no results`, `not found`, `no relevant`, `(?:does not|doesn't|do not|don't|did not|didn't) (?:mention|contain|include|provide|say|give|have|state)`, `not (?:mentioned|included|provided|stated|available)`, `(?:cannot|can't|could not|couldn't|unable to) (?:find|locate|determine|answer)`, `no (?:information|mention|evidence|data)`, `missing`, `none of the (?:results|paragraphs|search)`, `not in the (?:search )?results`. C0, C4 and C5 give the false-mention baseline.

| condition | n | with_trace | mean_reasoning_tokens | mentions | mentions_if_failed | n_failed | mentions_if_not_failed | n_not_failed |
|---|---|---|---|---|---|---|---|---|
| C0 | 150 | 150 | 229.593 | 0.213 [0.147, 0.280] | 0.446 [0.321, 0.571] | 56 | 0.074 [0.021, 0.128] | 94 |
| C1 | 150 | 150 | 618.347 | 0.660 [0.580, 0.740] | 0.368 [0.158, 0.579] | 19 | 0.702 [0.618, 0.779] | 131 |
| C2 | 150 | 150 | 177.393 | 1.000 [1.000, 1.000] | – | 0 | 1.000 [1.000, 1.000] | 150 |
| C3 | 150 | 150 | 181.300 | 0.840 [0.780, 0.893] | – | 0 | 0.840 [0.780, 0.893] | 150 |
| C4 | 150 | 150 | 654.967 | 0.427 [0.347, 0.513] | 0.496 [0.407, 0.585] | 123 | 0.111 [0.000, 0.222] | 27 |
| C5 | 150 | 150 | 211.313 | 0.187 [0.127, 0.253] | 0.346 [0.231, 0.481] | 52 | 0.102 [0.041, 0.163] | 98 |
| C1-C3 | 450 | 450 | 325.680 | 0.833 [0.800, 0.864] | 0.368 [0.158, 0.579] | 19 | 0.854 [0.823, 0.884] | 431 |
