# A stated security reduction and core breaks (pre-registration 07)

Two blind coding passes; 215 of 215 candidates coded by both. Agreement on full against not: **0.97**, Cohen's kappa **0.92** (bar: 0.60). On the three theorem codes: 0.97, kappa 0.92. On the assumption code: 0.93, kappa 0.88.

| pass A    |   component |   full |   none |
|:----------|------------:|-------:|-------:|
| component |          33 |      4 |      1 |
| full      |           2 |    161 |      0 |
| none      |           0 |      0 |     14 |

By process (agree on full against not / coded by both): NIST-PQC 70/73, KpqC 17/17, NIST-ADDSIG 40/41, NGCC 82/84.

Adjudicated coding: full 166, component 35, none 14; left out (no specification) 0. Decided by: both passes agree 208, third reading 6, passes agree it is not full (component against none, not adjudicated) 1.

| outcome | events, full theorem | events, not | hazard ratio of a full theorem | Wald 95% | cluster bootstrap 95% | cluster bootstrap 99.29% | bootstrap p |
|---|---:|---:|---:|---|---|---|---:|
| first core event (primary) | 57 | 29 | 0.37 | [0.22, 0.60] | [0.21, 0.61] | [0.17, 0.75] | 0.0000 |
| first glue event | 55 | 13 | 1.17 | [0.63, 2.18] | [0.56, 2.50] | [0.44, 3.23] | 0.6680 |
| first severe event of either level | 98 | 34 | 0.64 | [0.42, 0.97] | [0.37, 1.01] | [0.30, 1.23] | 0.0550 |

Ratio of the hazard ratios (core / glue): 0.31, bootstrap 95% [0.13, 0.77]. Failed replicates: 0.000.

**Pre-registered verdict: YES** (yes needs kappa at least 0.6 and the 99.29% interval for the core hazard ratio below 1).

## Secondary (Wald intervals, model-based)

| model | n | full theorem | events, full | events, not | hazard ratio | Wald 95% | p |
|---|---:|---:|---:|---:|---:|---|---:|
| family group added as a covariate | 215 | 166 | 57 | 29 | 0.60 | [0.35, 1.01] | 0.0555 |
| stratified by family group instead of process | 215 | 166 | 57 | 29 | 0.78 | [0.47, 1.29] | 0.3290 |
| earlier processes alone | 131 | 90 | 37 | 24 | 0.41 | [0.24, 0.71] | 0.0014 |
| NGCC alone | 84 | 76 | 20 | 5 | 0.23 | [0.08, 0.64] | 0.0051 |
| lattices left out | 128 | 91 | 44 | 26 | 0.44 | [0.26, 0.73] | 0.0015 |
| pass A's coding alone | 215 | 163 | 56 | 30 | 0.40 | [0.25, 0.65] | 0.0002 |
| pass B's coding alone | 215 | 165 | 56 | 30 | 0.35 | [0.21, 0.57] | 0.0000 |

Three levels, against candidates with no full theorem (49 candidates, 29 core events): full theorem under a standard assumption (105 candidates, 29 events) 0.27 [0.16, 0.47]; full theorem under an assumption of the submission's own (61, 28) 0.59 [0.34, 1.04].

Agreement of the new coding with the old feature file (`has_security_proof = yes` against `theorem = full`), 200 candidates: 0.76, kappa 0.46.

Full theorem by process: NIST-PQC 51/73, KpqC 12/17, NIST-ADDSIG 27/41, NGCC 76/84.

## Added after the adversarial review (not pre-registered)

Wald intervals at 95% and at the level the test was held to (99.29%). Hazard ratios are for a full statement unless the row says otherwise.

| model | hazard ratio | 95% | 99.29% |
|---|---:|---|---|
| process strata (the pre-registered model) | 0.37 | [0.22, 0.60] | [0.19, 0.72] |
| family group added as a covariate | 0.60 | [0.35, 1.01] | [0.29, 1.23] |
| stratified by family group | 0.78 | [0.47, 1.29] | [0.38, 1.56] |
| stratified by process and family group | 0.61 | [0.34, 1.10] | [0.28, 1.37] |
| NIST 2017 alone | 0.68 | [0.31, 1.48] | [0.23, 1.99] |
| within family strata: component statement against full | 1.13 | [0.64, 1.99] | [0.52, 2.46] |
| within family strata: no statement against full | 1.97 | [0.89, 4.37] | [0.66, 5.88] |
| design-level events, coding S (as registered) | 1.17 | [0.63, 2.18] | [0.50, 2.75] |
| design-level events, coding C1 | 0.74 | [0.45, 1.24] | [0.37, 1.50] |
| core events, coding C1 | 0.29 | [0.17, 0.51] | [0.14, 0.63] |

For comparison, a rule that reads no specification (family group is multivariate, braid or other) marks 42 candidates and catches 31 of the 86 core-broken ones (sensitivity 0.36, specificity 0.91). Inside those families 17 of 22 candidates without a full statement were core-broken and 14 of 20 with one.

As a flag at submission, "no full statement" marks 49 of 215 candidates and catches 29 of the 86 that had a core break (sensitivity 0.34, specificity 0.84; 29 of 49 flagged candidates were core-broken, against a base rate of 0.40). A design-level severe finding was recorded for 55 of 166 candidates with a full statement and 13 of 49 without. Assumption codes on which the two readers differ, counted as the submission's own in the three-level model: 13.


## Candidates with a severe finding of each level, by process (coding S; added in v2.6)

| process | candidates | design-level within 78 days | design-level while under observation | core within 78 days | core while under observation |
|---|---:|---:|---:|---:|---:|
| NIST-PQC | 73 | 3 | 10 | 12 | 32 |
| NIST-ADDSIG | 41 | 8 | 13 | 12 | 20 |
| KpqC | 17 | 1 | 6 | 2 | 9 |
| NGCC | 84 | 39 | 39 | 25 | 25 |

