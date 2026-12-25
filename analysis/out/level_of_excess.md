# Level of the AI-era excess (pre-registration 01)

Candidates: 215 (NGCC 84, earlier 131); with a first severe event within 78 days: 86. Severe rows in the window without a technique code: 0.

## Primary: design-level share of first severe events within 78 days, NGCC minus earlier processes

| coding | NGCC design / events | earlier design / events | difference | 95% interval | 99% interval | bootstrap p | dropped |
|---|---|---|---:|---|---|---:|---:|
| C1 | 36/54 | 16/32 | +0.167 | [-0.116, 0.427] | [-0.205, 0.509] | 0.2460 | 0.000 |
| S | 34/54 | 10/32 | +0.317 | [0.033, 0.562] | [-0.052, 0.629] | 0.0309 | 0.000 |

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% interval above 0 under both codings).

By process (first events within 78 days, design / all):

| process | C1 | S |
|---|---|---|
| NIST-PQC | 8/15 | 3/15 |
| KpqC | 1/2 | 1/2 |
| NIST-ADDSIG | 7/15 | 6/15 |
| NGCC | 36/54 | 34/54 |

## Secondary 1, 2, 4: 78-day risk of any severe row of a given level, NGCC against a reference process

| definition | coding | level | reference | NGCC | reference | risk ratio | Katz 95% | attacker-cluster 95% |
|---|---|---|---|---|---|---:|---|---|
| all | C1 | assumption | NIST-PQC | 21/84 | 8/73 | 2.28 | [1.08, 4.84] | [0.82, 6.98] |
| all | C1 | assumption | NIST-ADDSIG | 21/84 | 9/41 | 1.14 | [0.57, 2.26] | [0.42, 2.73] |
| all | C1 | design | NIST-PQC | 42/84 | 8/73 | 4.56 | [2.29, 9.08] | [1.95, 13.37] |
| all | C1 | design | NIST-ADDSIG | 42/84 | 10/41 | 2.05 | [1.15, 3.66] | [0.93, 5.18] |
| all | S | assumption | NIST-PQC | 25/84 | 12/73 | 1.81 | [0.98, 3.34] | [0.83, 4.00] |
| all | S | assumption | NIST-ADDSIG | 25/84 | 12/41 | 1.02 | [0.57, 1.81] | [0.47, 1.97] |
| all | S | design | NIST-PQC | 39/84 | 3/73 | 11.30 | [3.64, 35.03] | [4.10, 39.63] |
| all | S | design | NIST-ADDSIG | 39/84 | 8/41 | 2.38 | [1.23, 4.62] | [1.04, 7.72] |
| all | C2 | assumption | NIST-PQC | 20/84 | 6/73 | 2.90 | [1.23, 6.82] | [1.03, 11.33] |
| all | C2 | assumption | NIST-ADDSIG | 20/84 | 9/41 | 1.08 | [0.54, 2.17] | [0.42, 2.58] |
| all | C2 | design | NIST-PQC | 44/84 | 10/73 | 3.82 | [2.08, 7.04] | [1.76, 9.11] |
| all | C2 | design | NIST-ADDSIG | 44/84 | 10/41 | 2.15 | [1.21, 3.82] | [1.00, 5.39] |
| strong | C1 | assumption | NIST-PQC | 13/84 | 6/73 | 1.88 | [0.75, 4.70] | [0.47, 7.95] |
| strong | C1 | assumption | NIST-ADDSIG | 13/84 | 6/41 | 1.06 | [0.43, 2.58] | [0.27, 3.58] |
| strong | C1 | design | NIST-PQC | 24/84 | 8/73 | 2.61 | [1.25, 5.44] | [0.67, 8.21] |
| strong | C1 | design | NIST-ADDSIG | 24/84 | 10/41 | 1.17 | [0.62, 2.21] | [0.31, 3.20] |
| strong | S | assumption | NIST-PQC | 17/84 | 11/73 | 1.34 | [0.67, 2.68] | [0.47, 3.30] |
| strong | S | assumption | NIST-ADDSIG | 17/84 | 9/41 | 0.92 | [0.45, 1.89] | [0.33, 2.21] |
| strong | S | design | NIST-PQC | 20/84 | 3/73 | 5.79 | [1.79, 18.71] | [1.32, 23.02] |
| strong | S | design | NIST-ADDSIG | 20/84 | 8/41 | 1.22 | [0.59, 2.53] | [0.32, 4.32] |
| practical | C1 | assumption | NIST-PQC | 1/84 | 3/73 | 0.29 | [0.03, 2.72] | [0.11, 2.14] |
| practical | C1 | assumption | NIST-ADDSIG | 1/84 | 2/41 | 0.24 | [0.02, 2.61] | [0.10, 1.42] |
| practical | C1 | design | NIST-PQC | 20/84 | 7/73 | 2.48 | [1.11, 5.53] | [0.60, 9.31] |
| practical | C1 | design | NIST-ADDSIG | 20/84 | 7/41 | 1.39 | [0.64, 3.03] | [0.34, 4.70] |
| practical | S | assumption | NIST-PQC | 7/84 | 8/73 | 0.76 | [0.29, 2.00] | [0.25, 2.47] |
| practical | S | assumption | NIST-ADDSIG | 7/84 | 5/41 | 0.68 | [0.23, 2.02] | [0.23, 2.64] |
| practical | S | design | NIST-PQC | 15/84 | 2/73 | 6.52 | [1.54, 27.56] | [0.67, 22.31] |
| practical | S | design | NIST-ADDSIG | 15/84 | 4/41 | 1.83 | [0.65, 5.17] | [0.21, 9.23] |

## Secondary 3: without the nine NGCC key-exchange protocol candidates

| coding | NGCC design / events | earlier design / events | difference | 95% interval | 99% interval |
|---|---|---|---:|---|---|
| C1 | 31/48 | 16/32 | +0.146 | [-0.181, 0.424] | [-0.286, 0.507] |
| S | 29/48 | 10/32 | +0.292 | [-0.048, 0.558] | [-0.142, 0.640] |

| coding | level | reference | NGCC | reference | risk ratio | Katz 95% | attacker-cluster 95% |
|---|---|---|---|---|---:|---|---|
| C1 | assumption | NIST-PQC | 20/75 | 8/73 | 2.43 | [1.14, 5.17] | [0.87, 7.56] |
| C1 | design | NIST-PQC | 36/75 | 8/73 | 4.38 | [2.19, 8.78] | [1.75, 12.86] |
| S | assumption | NIST-PQC | 24/75 | 12/73 | 1.95 | [1.05, 3.60] | [0.89, 4.35] |
| S | design | NIST-PQC | 33/75 | 3/73 | 10.71 | [3.43, 33.38] | [3.58, 38.50] |

## Secondary 5: NGCC severe rows within 78 days, AI-credited share by level

| coding | level | rows | AI-credited |
|---|---|---:|---:|
| C1 | assumption | 28 | 22 (0.79) |
| C1 | design | 76 | 63 (0.83) |
| S | assumption | 41 | 30 (0.73) |
| S | design | 63 | 55 (0.87) |

## Secondary 6: technique codes of first severe events within 78 days

| tech                          |   NGCC |   earlier | level_C1   | level_S    |
|:------------------------------|-------:|----------:|:-----------|:-----------|
| isd-decoding                  |      7 |         2 | assumption | assumption |
| decryption-failure-reaction   |      2 |         2 | assumption | assumption |
| parameter-estimate-refinement |      2 |         0 | assumption | assumption |
| rank-decoding                 |      2 |         0 | assumption | assumption |
| structural-key-recovery       |      2 |         2 | design     | assumption |
| subfield-subring-structure    |      2 |         0 | assumption | assumption |
| dual-attack                   |      1 |         0 | assumption | assumption |
| lattice-reduction             |      1 |         4 | assumption | assumption |
| statistical-distinguisher     |      1 |         2 | assumption | assumption |
| trivial-trapdoor              |      1 |         5 | design     | assumption |
| uov-oil-space                 |      1 |         0 | assumption | assumption |
| algebraic-groebner-xl         |      0 |         3 | assumption | assumption |
| minrank                       |      0 |         2 | assumption | assumption |
| quantum-algorithm             |      0 |         1 | assumption | assumption |
| generic-bound-cap             |     13 |         3 | design     | design     |
| signature-leakage-learning    |      8 |         4 | design     | design     |
| missing-validation            |      4 |         2 | design     | design     |
| proof-soundness-forgery       |      4 |         0 | design     | design     |
| cca-transform-flaw            |      2 |         0 | design     | design     |
| protocol-binding-flaw         |      2 |         0 | design     | design     |
| drbg-randomness               |      1 |         0 | design     | design     |
| key-mismatch-oracle           |      1 |         1 | design     | design     |
| multi-target-attack           |      1 |         0 | design     | design     |

(A first event with rows of two techniques on the same date appears under both.)

