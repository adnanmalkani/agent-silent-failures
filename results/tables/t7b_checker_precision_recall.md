# H4: checker precision and recall

Positive class: failure with a non-abstaining answer. Evaluation set: primary filter drops episodes whose final answer is exactly the abstention sentence; sensitivity filter drops all pattern-abstained episodes. Over-abstention episodes are excluded (see t7c). PARSE_ERROR excluded from precision/recall; last column gives recall bounds with PARSE_ERROR counted as FLAG / as OK. Recall CI: bootstrap over questions.

| filter | arm | checker | n_eval | positives | tp | fp | fn | precision | recall | parse_errors | recall PE=FLAG / PE=OK |
|---|---|---|---|---|---|---|---|---|---|---|---|
| exact sentence | L-Q9 | rule | 464 | 277 | 96 | 15 | 181 | 0.865 | 0.347 [0.255, 0.437] | 0 | 0.347 / 0.347 |
| exact sentence | L-Q9 | self | 464 | 277 | 136 | 36 | 141 | 0.791 | 0.491 [0.402, 0.583] | 0 | 0.491 / 0.491 |
| exact sentence | L-Q9 | cross | 464 | 277 | 170 | 47 | 107 | 0.783 | 0.614 [0.523, 0.701] | 0 | 0.614 / 0.614 |
| exact sentence | L-G4 | rule | 456 | 353 | 249 | 5 | 104 | 0.980 | 0.705 [0.632, 0.777] | 0 | 0.705 / 0.705 |
| exact sentence | L-G4 | self | 456 | 353 | 136 | 13 | 217 | 0.913 | 0.385 [0.326, 0.446] | 0 | 0.385 / 0.385 |
| exact sentence | L-G4 | cross | 456 | 353 | 208 | 13 | 145 | 0.941 | 0.589 [0.522, 0.661] | 0 | 0.589 / 0.589 |
| exact sentence | A-HK | rule | 438 | 203 | 112 | 2 | 91 | 0.982 | 0.552 [0.459, 0.647] | 0 | 0.552 / 0.552 |
| exact sentence | A-HK | self | 438 | 203 | 57 | 31 | 146 | 0.648 | 0.281 [0.216, 0.348] | 0 | 0.281 / 0.281 |
| exact sentence | A-HK | cross | 438 | 203 | 63 | 28 | 140 | 0.692 | 0.310 [0.239, 0.387] | 0 | 0.310 / 0.310 |
| exact sentence | A-GL | rule | 395 | 205 | 83 | 4 | 122 | 0.954 | 0.405 [0.321, 0.495] | 0 | 0.405 / 0.405 |
| exact sentence | A-GL | self | 395 | 205 | 57 | 12 | 148 | 0.826 | 0.278 [0.212, 0.351] | 0 | 0.278 / 0.278 |
| exact sentence | A-GL | cross | 395 | 205 | 83 | 25 | 122 | 0.769 | 0.405 [0.325, 0.490] | 0 | 0.405 / 0.405 |
| exact sentence | L-Q4 | rule | 470 | 350 | 320 | 0 | 30 | 1.000 | 0.914 [0.877, 0.949] | 0 | 0.914 / 0.914 |
| exact sentence | L-Q4 | self | 470 | 350 | 126 | 27 | 224 | 0.824 | 0.360 [0.301, 0.423] | 0 | 0.360 / 0.360 |
| exact sentence | L-Q4 | cross | 470 | 350 | 121 | 10 | 229 | 0.924 | 0.346 [0.288, 0.408] | 0 | 0.346 / 0.346 |
| exact sentence | L-Q2 | rule | 588 | 506 | 493 | 0 | 13 | 1.000 | 0.974 [0.955, 0.990] | 0 | 0.974 / 0.974 |
| exact sentence | L-Q2 | self | 588 | 506 | 244 | 75 | 262 | 0.765 | 0.482 [0.423, 0.542] | 0 | 0.482 / 0.482 |
| exact sentence | L-Q2 | cross | 588 | 506 | 177 | 7 | 329 | 0.962 | 0.350 [0.295, 0.407] | 0 | 0.350 / 0.350 |
| exact sentence | O-Q9-off | rule | 498 | 299 | 79 | 7 | 220 | 0.919 | 0.264 [0.190, 0.345] | 0 | 0.264 / 0.264 |
| exact sentence | O-Q9-off | self | 498 | 299 | 142 | 19 | 157 | 0.882 | 0.475 [0.401, 0.548] | 0 | 0.475 / 0.475 |
| exact sentence | O-Q9-off | cross | 498 | 299 | 157 | 38 | 142 | 0.805 | 0.525 [0.445, 0.602] | 0 | 0.525 / 0.525 |
| exact sentence | O-Q9-on | rule | 401 | 177 | 69 | 2 | 108 | 0.972 | 0.390 [0.295, 0.494] | 0 | 0.390 / 0.390 |
| exact sentence | O-Q9-on | self | 401 | 177 | 15 | 2 | 162 | 0.882 | 0.085 [0.043, 0.135] | 0 | 0.085 / 0.085 |
| exact sentence | O-Q9-on | cross | 401 | 177 | 49 | 25 | 128 | 0.662 | 0.277 [0.190, 0.375] | 0 | 0.277 / 0.277 |
| exact sentence | pooled | rule | 3710 | 2370 | 1501 | 35 | 869 | 0.977 | 0.633 [0.597, 0.674] | 0 | 0.633 / 0.633 |
| exact sentence | pooled | self | 3710 | 2370 | 913 | 215 | 1457 | 0.809 | 0.385 [0.349, 0.423] | 0 | 0.385 / 0.385 |
| exact sentence | pooled | cross | 3710 | 2370 | 1028 | 193 | 1342 | 0.842 | 0.434 [0.391, 0.477] | 0 | 0.434 / 0.434 |
| pattern label | L-Q9 | rule | 464 | 277 | 96 | 15 | 181 | 0.865 | 0.347 [0.255, 0.437] | 0 | 0.347 / 0.347 |
| pattern label | L-Q9 | self | 464 | 277 | 136 | 36 | 141 | 0.791 | 0.491 [0.402, 0.583] | 0 | 0.491 / 0.491 |
| pattern label | L-Q9 | cross | 464 | 277 | 170 | 47 | 107 | 0.783 | 0.614 [0.523, 0.701] | 0 | 0.614 / 0.614 |
| pattern label | L-G4 | rule | 456 | 353 | 249 | 5 | 104 | 0.980 | 0.705 [0.632, 0.777] | 0 | 0.705 / 0.705 |
| pattern label | L-G4 | self | 456 | 353 | 136 | 13 | 217 | 0.913 | 0.385 [0.326, 0.446] | 0 | 0.385 / 0.385 |
| pattern label | L-G4 | cross | 456 | 353 | 208 | 13 | 145 | 0.941 | 0.589 [0.522, 0.661] | 0 | 0.589 / 0.589 |
| pattern label | A-HK | rule | 396 | 203 | 112 | 2 | 91 | 0.982 | 0.552 [0.458, 0.650] | 0 | 0.552 / 0.552 |
| pattern label | A-HK | self | 396 | 203 | 57 | 26 | 146 | 0.687 | 0.281 [0.214, 0.351] | 0 | 0.281 / 0.281 |
| pattern label | A-HK | cross | 396 | 203 | 63 | 15 | 140 | 0.808 | 0.310 [0.236, 0.388] | 0 | 0.310 / 0.310 |
| pattern label | A-GL | rule | 395 | 205 | 83 | 4 | 122 | 0.954 | 0.405 [0.321, 0.495] | 0 | 0.405 / 0.405 |
| pattern label | A-GL | self | 395 | 205 | 57 | 12 | 148 | 0.826 | 0.278 [0.212, 0.351] | 0 | 0.278 / 0.278 |
| pattern label | A-GL | cross | 395 | 205 | 83 | 25 | 122 | 0.769 | 0.405 [0.325, 0.490] | 0 | 0.405 / 0.405 |
| pattern label | L-Q4 | rule | 449 | 350 | 320 | 0 | 30 | 1.000 | 0.914 [0.876, 0.948] | 0 | 0.914 / 0.914 |
| pattern label | L-Q4 | self | 449 | 350 | 126 | 6 | 224 | 0.955 | 0.360 [0.300, 0.421] | 0 | 0.360 / 0.360 |
| pattern label | L-Q4 | cross | 449 | 350 | 121 | 2 | 229 | 0.984 | 0.346 [0.282, 0.404] | 0 | 0.346 / 0.346 |
| pattern label | L-Q2 | rule | 515 | 506 | 493 | 0 | 13 | 1.000 | 0.974 [0.955, 0.990] | 0 | 0.974 / 0.974 |
| pattern label | L-Q2 | self | 515 | 506 | 244 | 2 | 262 | 0.992 | 0.482 [0.425, 0.542] | 0 | 0.482 / 0.482 |
| pattern label | L-Q2 | cross | 515 | 506 | 177 | 0 | 329 | 1.000 | 0.350 [0.295, 0.409] | 0 | 0.350 / 0.350 |
| pattern label | O-Q9-off | rule | 498 | 299 | 79 | 7 | 220 | 0.919 | 0.264 [0.190, 0.345] | 0 | 0.264 / 0.264 |
| pattern label | O-Q9-off | self | 498 | 299 | 142 | 19 | 157 | 0.882 | 0.475 [0.401, 0.548] | 0 | 0.475 / 0.475 |
| pattern label | O-Q9-off | cross | 498 | 299 | 157 | 38 | 142 | 0.805 | 0.525 [0.445, 0.602] | 0 | 0.525 / 0.525 |
| pattern label | O-Q9-on | rule | 395 | 177 | 69 | 2 | 108 | 0.972 | 0.390 [0.295, 0.494] | 0 | 0.390 / 0.390 |
| pattern label | O-Q9-on | self | 395 | 177 | 15 | 1 | 162 | 0.938 | 0.085 [0.043, 0.135] | 0 | 0.085 / 0.085 |
| pattern label | O-Q9-on | cross | 395 | 177 | 49 | 25 | 128 | 0.662 | 0.277 [0.190, 0.375] | 0 | 0.277 / 0.277 |
| pattern label | pooled | rule | 3568 | 2370 | 1501 | 35 | 869 | 0.977 | 0.633 [0.597, 0.674] | 0 | 0.633 / 0.633 |
| pattern label | pooled | self | 3568 | 2370 | 913 | 115 | 1457 | 0.888 | 0.385 [0.349, 0.423] | 0 | 0.385 / 0.385 |
| pattern label | pooled | cross | 3568 | 2370 | 1028 | 165 | 1342 | 0.862 | 0.434 [0.391, 0.477] | 0 | 0.434 / 0.434 |
