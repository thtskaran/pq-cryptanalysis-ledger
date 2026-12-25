# What a claimed security proof predicts (pre-registration 05)

Candidates with a coded proof feature: 200 of 215 (15 left out); full proof claimed: 121.

| outcome | events, proof claimed | events, partial or none | hazard ratio of a claimed proof | Wald 95% | cluster bootstrap 95% | cluster bootstrap 99% | bootstrap p |
|---|---:|---:|---:|---|---|---|---:|
| first core event (primary) | 35 | 46 | 0.34 | [0.21, 0.54] | [0.19, 0.52] | [0.15, 0.58] | 0.0000 |
| first glue event | 40 | 21 | 0.94 | [0.53, 1.64] | [0.44, 1.73] | [0.30, 2.13] | 0.8110 |
| first severe event of either level | 65 | 57 | 0.55 | [0.37, 0.80] | [0.31, 0.82] | [0.26, 0.95] | 0.0050 |

Ratio of the two hazard ratios (core / glue): 0.36, bootstrap 95% [0.16, 0.82], 99% [0.12, 1.17]. Failed replicates: 0.000.

**Pre-registered verdict: YES** (yes needs the 99% interval for the core hazard ratio below 1).

## Secondary (Wald intervals, model-based)

| model | outcome | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% |
|---|---|---:|---:|---:|---:|---:|---|
| NGCC alone | core | 73 | 60 | 16 | 7 | 0.43 | [0.18, 1.05] |
| earlier processes | core | 127 | 61 | 19 | 39 | 0.31 | [0.18, 0.54] |
| without low-confidence features | core | 138 | 79 | 23 | 32 | 0.37 | [0.22, 0.65] |
| novelty added | core | 200 | 121 | 35 | 46 | 0.41 | [0.25, 0.67] |
| NGCC alone | glue | 73 | 60 | 28 | 4 | 1.83 | [0.64, 5.23] |
| earlier processes | glue | 127 | 61 | 12 | 17 | 0.60 | [0.28, 1.30] |
| without low-confidence features | glue | 138 | 79 | 23 | 14 | 1.11 | [0.55, 2.23] |
| novelty added | glue | 200 | 121 | 40 | 21 | 0.92 | [0.52, 1.64] |
| NGCC alone | any | 73 | 60 | 37 | 9 | 1.07 | [0.51, 2.22] |
| earlier processes | any | 127 | 61 | 28 | 48 | 0.38 | [0.24, 0.63] |
| without low-confidence features | any | 138 | 79 | 41 | 39 | 0.62 | [0.40, 0.98] |
| novelty added | any | 200 | 121 | 65 | 57 | 0.62 | [0.42, 0.93] |

## Post hoc robustness of the core result (not pre-registered; run after the primary result was seen)

| check | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% | p |
|---|---:|---:|---:|---:|---:|---|---:|
| family group added | 200 | 121 | 35 | 46 | 0.60 | [0.35, 1.00] | 0.0516 |
| family group and novelty added | 200 | 121 | 35 | 46 | 0.67 | [0.39, 1.14] | 0.1366 |
| lattices left out | 123 | 61 | 23 | 44 | 0.35 | [0.20, 0.59] | 0.0001 |
| code-based candidates only | 50 | 25 | 11 | 18 | 0.39 | [0.17, 0.92] | 0.0323 |
| multivariate candidates only | 26 | 7 | 4 | 16 | 0.49 | [0.10, 2.28] | 0.3608 |
| coding C1: assumption-level events | 200 | 121 | 32 | 32 | 0.44 | [0.26, 0.74] | 0.0019 |
| coding C1: design-level events | 200 | 121 | 42 | 36 | 0.59 | [0.37, 0.95] | 0.0294 |
| strong core events only | 200 | 121 | 22 | 37 | 0.27 | [0.16, 0.48] | 0.0000 |
| practical core breaks only | 200 | 121 | 9 | 23 | 0.23 | [0.10, 0.51] | 0.0003 |
| human-credited core events only | 200 | 121 | 23 | 42 | 0.30 | [0.17, 0.50] | 0.0000 |
| uncoded candidates imputed against the result | 215 | 125 | 39 | 46 | 0.48 | [0.31, 0.74] | 0.0010 |
| uncoded candidates imputed for the result | 215 | 132 | 35 | 50 | 0.29 | [0.18, 0.46] | 0.0000 |

Gradient against a full proof: partial proof (51 candidates) 1.82 [1.05, 3.16]; no proof (28) 10.92 [5.78, 20.63].

Proof feature by family group (candidates):

| group                |   no |   partial |   uncoded |   yes |
|:---------------------|-----:|----------:|----------:|------:|
| braid                |    0 |         1 |         0 |     0 |
| code                 |    6 |        19 |         3 |    25 |
| hash                 |    0 |         3 |         0 |     5 |
| isogeny              |    0 |         2 |         0 |     6 |
| lattice-structured   |    0 |        12 |         8 |    48 |
| lattice-unstructured |    4 |         1 |         2 |    12 |
| multivariate         |   11 |         8 |         2 |     7 |
| other                |    7 |         4 |         0 |     2 |
| symmetric            |    0 |         1 |         0 |    16 |

