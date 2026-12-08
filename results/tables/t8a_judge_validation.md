# Judge validation against hand labels

Agreement (accuracy, Cohen's kappa) of the automatic labels with Adnan's hand labels on the 120-episode sample. Pre-registered rows: pattern rule and cross-check abstained label, C0 and C1-C3.

| subset | label | n | accuracy | kappa | auto_yes_hand_no | auto_no_hand_yes |
|---|---|---|---|---|---|---|
| C0 | abstained: pattern rule | 16 | 0.938 | 0.765 | 0 | 1 |
| C0 | abstained: exact sentence | 16 | 0.812 | 0.000 | 0 | 3 |
| C0 | abstained: cross-check label | 16 | 0.938 | 0.765 | 0 | 1 |
| C0 | correct: EM/F1 | 16 | 0.688 | 0.412 | 0 | 5 |
| C0 | correct: containment | 16 | 0.812 | 0.538 | 1 | 2 |
| C0 | supported: string match | 16 | 0.688 | 0.333 | 1 | 4 |
| C1-C3 | abstained: pattern rule | 72 | 0.986 | 0.882 | 0 | 1 |
| C1-C3 | abstained: exact sentence | 72 | 0.972 | 0.786 | 0 | 2 |
| C1-C3 | abstained: cross-check label | 72 | 0.986 | 0.882 | 0 | 1 |
| C1-C3 | correct: EM/F1 | 72 | 1.000 | 1.000 | 0 | 0 |
| C1-C3 | correct: containment | 72 | 1.000 | 1.000 | 0 | 0 |
| C1-C3 | supported: string match | 72 | 0.972 | 0.486 | 1 | 1 |
| all | abstained: pattern rule | 120 | 0.975 | 0.945 | 0 | 3 |
| all | abstained: exact sentence | 120 | 0.933 | 0.858 | 0 | 8 |
| all | abstained: cross-check label | 120 | 0.975 | 0.945 | 0 | 3 |
| all | correct: EM/F1 | 120 | 0.942 | 0.810 | 0 | 7 |
| all | correct: containment | 120 | 0.958 | 0.879 | 3 | 2 |
| all | supported: string match | 120 | 0.867 | 0.644 | 8 | 8 |
