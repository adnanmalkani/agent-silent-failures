# H2: logistic regression of failure on log(parameters)

Binomial GLM `failure ~ log(params) + C(condition)` over L-Q2, L-Q4, L-Q9, with cluster-robust SEs by question. The first row is the pre-registered H2 model; the other two use all conditions (with the EM/F1 and the containment correctness label).

| model | n | coef_log_params | ci_lo | ci_hi | odds_ratio_per_doubling | or_doubling_lo | or_doubling_hi | p |
|---|---|---|---|---|---|---|---|---|
| C1-C3, silent failure (primary) | 1349 | -0.274 | -0.557 | 0.009 | 0.827 | 0.680 | 1.006 | 0.058 |
| all conditions, failure (EM/F1) | 2699 | -1.235 | -1.452 | -1.018 | 0.425 | 0.366 | 0.494 | 0.000 |
| all conditions, failure (containment) | 2699 | 0.021 | -0.137 | 0.179 | 1.015 | 0.909 | 1.132 | 0.795 |
