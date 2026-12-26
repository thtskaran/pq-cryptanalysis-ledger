# Were most first severe results obtained with techniques already published at release? (pre-registration 09)

Two coding passes over 145 rows of 132 candidates (0 rows missing from a pass). Candidate level, known against not: agreement **0.97**, Cohen's kappa **0.93** (bar 0.60). Row level, four codes: agreement 0.97, kappa 0.95.

| pass A        |   known-applied |   known-pitfall |   new |   unclear |
|:--------------|----------------:|----------------:|------:|----------:|
| known-applied |              48 |               1 |     0 |         0 |
| known-pitfall |               0 |              52 |     2 |         0 |
| new           |               1 |               1 |    39 |         0 |
| unclear       |               0 |               0 |     0 |         1 |

Adjudicated: row codes known-pitfall 52, known-applied 50, new 42, unclear 1.

## Primary

First severe event obtained with a technique or pitfall already published at release: **93 of 132 candidates (0.70)**; attacker-cluster bootstrap 95% [0.58, 0.80], 99.44% [0.52, 0.83].

**Pre-registered verdict: YES, MOST** (yes needs the 99.44% lower limit above 0.5).

## Secondary (descriptive)

| group | candidates | known | share | cluster 95% |
|---|---:|---:|---:|---|
| NIST-PQC | 39 | 22 | 0.56 | [0.39, 0.73] |
| NIST-ADDSIG | 26 | 16 | 0.62 | [0.42, 0.79] |
| KpqC | 13 | 9 | 0.69 | [0.42, 0.93] |
| NGCC | 54 | 46 | 0.85 | [0.64, 0.94] |
| three earlier processes | 78 | 47 | 0.60 | [0.48, 0.72] |
| first event is a core result | 72 | 45 | 0.62 | [0.48, 0.75] |
| first event is design-level | 60 | 48 | 0.80 | [0.65, 0.89] |
| family: lattice-structured | 31 | 26 | 0.84 | [0.68, 0.95] |
| family: lattice-unstructured | 9 | 7 | 0.78 | [0.50, 1.00] |
| family: code | 40 | 27 | 0.68 | [0.44, 0.84] |
| family: multivariate | 24 | 13 | 0.54 | [0.29, 0.75] |
| first event within 78 days | 87 | 71 | 0.82 | [0.68, 0.90] |
| candidates whose first event is strong | 78 | 49 | 0.63 | [0.49, 0.75] |
| unclear left out | 131 | 93 | 0.71 | [0.58, 0.80] |
| laxer rule: any first-day row known | 132 | 94 | 0.71 | [0.59, 0.81] |
| pass A's own coding | 132 | 94 | 0.71 | [0.59, 0.80] |
| pass B's own coding | 132 | 94 | 0.71 | [0.59, 0.81] |

NGCC minus the three earlier processes: +0.25, cluster 95% [0.00, 0.40]. Rows coded known-applied: 50; known-pitfall: 52; new: 42; unclear: 1. Median days from release to the first event: known 12, not known 144.

## Added after the adversarial review (not pre-registered)

The margin of the primary test over 0.5 is 0.020. Subsets on which the reviewer showed it is not kept:

| subset | candidates | known | share | cluster 95% | 99.44% lower limit |
|---|---:|---:|---:|---|---:|
| all (the pre-registered test) | 132 | 93 | 0.70 | [0.58, 0.80] | 0.52 |
| without NGCC | 78 | 47 | 0.60 | [0.48, 0.72] | 0.44 |
| NGCC alone | 54 | 46 | 0.85 | [0.64, 0.94] | 0.48 |
| without candidates whose first-day rows are all a length cap or a parameter shortfall | 110 | 71 | 0.65 | [0.52, 0.75] | 0.46 |
| first event run, or below 128 bits | 78 | 49 | 0.63 | [0.49, 0.75] | 0.42 |
| first event aimed at the hardness problem | 72 | 45 | 0.62 | [0.48, 0.75] | 0.42 |
| without the largest attacker cluster | 120 | 81 | 0.68 | [0.55, 0.77] | 0.50 |

Candidates whose first-day rows are all a length cap or a parameter shortfall: 22 (known: 22). Largest attacker cluster: Saarinen2026 (12 candidates). Of the 93 candidates with a known first event, 48 have a later severe row in the ledger; those rows are not coded.

Median days from release to the first event, by process (known / not known; candidates): NIST-PQC 44.5 / 349.0 (22 / 17); NIST-ADDSIG 10.0 / 388.5 (16 / 10); KpqC 240.0 / 142.5 (9 / 4); NGCC 9.0 / 6.5 (46 / 8); three earlier processes 42.0 / 256.0.

The reviewer's own re-coding of four flagged lines gives 89 of 132 and a lower limit of 0.49; its range over the doubtful lines is 80 to 96 of 132 (0.61 to 0.73). The two coders are instances of one model; a coder on another model could not be run.

