# A stated security reduction and core breaks (pre-registration 07)

Two blind coding passes; 215 of 215 candidates coded by both. Agreement on full against not: **0.97**, Cohen's kappa **0.92** (bar: 0.60). On the three theorem codes: 0.97, kappa 0.92. On the assumption code: 0.93, kappa 0.88.

| pass A    |   component |   full |   none |
|:----------|------------:|-------:|-------:|
| component |          33 |      4 |      1 |
| full      |           2 |    161 |      0 |
| none      |           0 |      0 |     14 |

By process (agree on full against not / coded by both): NIST-PQC 70/73, KpqC 17/17, NIST-ADDSIG 40/41, NGCC 82/84.

Adjudicated coding: full 166, component 35, none 14; left out (no specification) 0. Decided by: both passes agree 209, third reading 6.

| outcome | events, full theorem | events, not | hazard ratio of a full theorem | Wald 95% | cluster bootstrap 95% | cluster bootstrap 99.29% | bootstrap p |
|---|---:|---:|---:|---|---|---|---:|
| first core event (primary) | 56 | 29 | 0.35 | [0.21, 0.57] | [0.20, 0.57] | [0.16, 0.74] | 0.0000 |
| first glue event | 55 | 13 | 1.17 | [0.63, 2.18] | [0.55, 2.38] | [0.38, 3.45] | 0.6650 |
| first severe event of either level | 98 | 34 | 0.62 | [0.41, 0.95] | [0.36, 0.97] | [0.30, 1.20] | 0.0440 |

Ratio of the hazard ratios (core / glue): 0.30, bootstrap 95% [0.12, 0.75]. Failed replicates: 0.000.

**Pre-registered verdict: YES** (yes needs kappa at least 0.6 and the 99.29% interval for the core hazard ratio below 1).

## Secondary (Wald intervals, model-based)

| model | n | full theorem | events, full | events, not | hazard ratio | Wald 95% | p |
|---|---:|---:|---:|---:|---:|---|---:|
| family group added as a covariate | 215 | 166 | 56 | 29 | 0.58 | [0.34, 0.98] | 0.0424 |
| stratified by family group instead of process | 215 | 166 | 56 | 29 | 0.77 | [0.46, 1.28] | 0.3078 |
| earlier processes alone | 131 | 90 | 36 | 24 | 0.39 | [0.23, 0.67] | 0.0007 |
| NGCC alone | 84 | 76 | 20 | 5 | 0.23 | [0.08, 0.64] | 0.0051 |
| lattices left out | 128 | 91 | 44 | 26 | 0.44 | [0.26, 0.73] | 0.0015 |
| pass A's coding alone | 215 | 163 | 55 | 30 | 0.38 | [0.24, 0.62] | 0.0001 |
| pass B's coding alone | 215 | 165 | 55 | 30 | 0.33 | [0.20, 0.54] | 0.0000 |

Three levels, against candidates with no full theorem (49 candidates, 29 core events): full theorem under a standard assumption (105 candidates, 29 events) 0.26 [0.15, 0.46]; full theorem under an assumption of the submission's own (61, 27) 0.55 [0.31, 0.97].

Agreement of the new coding with the old feature file (`has_security_proof = yes` against `theorem = full`), 200 candidates: 0.76, kappa 0.46.

Full theorem by process: NIST-PQC 51/73, KpqC 12/17, NIST-ADDSIG 27/41, NGCC 76/84.

