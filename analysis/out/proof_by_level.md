# What a claimed security proof predicts (pre-registration 05)

Candidates with a coded proof feature: 200 of 215 (15 left out); full proof claimed: 121.

| outcome | events, proof claimed | events, partial or none | hazard ratio of a claimed proof | Wald 95% | cluster bootstrap 95% | cluster bootstrap 99% | bootstrap p |
|---|---:|---:|---:|---|---|---|---:|
| first core event (primary) | 35 | 47 | 0.33 | [0.21, 0.53] | [0.18, 0.50] | [0.14, 0.57] | 0.0000 |
| first glue event | 40 | 21 | 0.94 | [0.53, 1.64] | [0.46, 1.75] | [0.35, 2.13] | 0.8250 |
| first severe event of either level | 65 | 57 | 0.54 | [0.37, 0.79] | [0.31, 0.81] | [0.25, 0.92] | 0.0030 |

Ratio of the two hazard ratios (core / glue): 0.36, bootstrap 95% [0.15, 0.77], 99% [0.12, 1.05]. Failed replicates: 0.000.

**Pre-registered verdict: YES** (yes needs the 99% interval for the core hazard ratio below 1).

## Secondary (Wald intervals, model-based)

| model | outcome | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% |
|---|---|---:|---:|---:|---:|---:|---|
| NGCC alone | core | 73 | 60 | 16 | 7 | 0.43 | [0.18, 1.05] |
| earlier processes | core | 127 | 61 | 19 | 40 | 0.30 | [0.17, 0.53] |
| without low-confidence features | core | 138 | 79 | 23 | 33 | 0.36 | [0.21, 0.63] |
| novelty added | core | 200 | 121 | 35 | 47 | 0.40 | [0.25, 0.65] |
| NGCC alone | glue | 73 | 60 | 28 | 4 | 1.83 | [0.64, 5.23] |
| earlier processes | glue | 127 | 61 | 12 | 17 | 0.60 | [0.28, 1.30] |
| without low-confidence features | glue | 138 | 79 | 23 | 14 | 1.11 | [0.55, 2.23] |
| novelty added | glue | 200 | 121 | 40 | 21 | 0.92 | [0.52, 1.64] |
| NGCC alone | any | 73 | 60 | 37 | 9 | 1.07 | [0.51, 2.22] |
| earlier processes | any | 127 | 61 | 28 | 48 | 0.38 | [0.23, 0.62] |
| without low-confidence features | any | 138 | 79 | 41 | 39 | 0.61 | [0.39, 0.96] |
| novelty added | any | 200 | 121 | 65 | 57 | 0.62 | [0.41, 0.91] |

## Post hoc robustness of the core result (not pre-registered; run after the primary result was seen)

| check | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% | p |
|---|---:|---:|---:|---:|---:|---|---:|
| family group added | 200 | 121 | 35 | 47 | 0.57 | [0.34, 0.97] | 0.0373 |
| family group and novelty added | 200 | 121 | 35 | 47 | 0.64 | [0.38, 1.09] | 0.1015 |
| lattices left out | 123 | 61 | 23 | 44 | 0.35 | [0.20, 0.59] | 0.0001 |
| code-based candidates only | 50 | 25 | 11 | 18 | 0.39 | [0.17, 0.92] | 0.0323 |
| multivariate candidates only | 26 | 7 | 4 | 16 | 0.49 | [0.10, 2.28] | 0.3608 |
| coding C1: assumption-level events | 200 | 121 | 32 | 33 | 0.43 | [0.26, 0.72] | 0.0013 |
| coding C1: design-level events | 200 | 121 | 42 | 36 | 0.59 | [0.37, 0.95] | 0.0294 |
| strong core events only | 200 | 121 | 22 | 38 | 0.27 | [0.16, 0.47] | 0.0000 |
| practical core breaks only | 200 | 121 | 9 | 23 | 0.23 | [0.10, 0.51] | 0.0003 |
| human-credited core events only | 200 | 121 | 23 | 43 | 0.29 | [0.17, 0.49] | 0.0000 |
| uncoded candidates imputed against the result | 215 | 125 | 39 | 47 | 0.47 | [0.30, 0.73] | 0.0007 |
| uncoded candidates imputed for the result | 215 | 132 | 35 | 51 | 0.29 | [0.18, 0.45] | 0.0000 |

Gradient against a full proof: partial proof (51 candidates) 1.90 [1.10, 3.28]; no proof (28) 10.53 [5.58, 19.86].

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

