# Recurrence of severe results (pre-registrations 02 and 03)

Candidates: 215; severe rows inside observation: 256; attacker clusters: 165.

## 02. Does a first severe result predict an independent second one?

Primary: hazard ratio of Z = **0.72**; attacker-cluster bootstrap 95% [0.46, 1.04], 99% [0.40, 1.20]; bootstrap p = 0.0690; failed replicates 0.000. First events: 132; independent second events: 36, among 131 candidates observed after a first event.

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% interval above 1).

Secondary (Wald intervals, model-based):

| model | events with Z = 0 | events with Z = 1 | candidates ever exposed | hazard ratio of Z | Wald 95% | note |
|---|---:|---:|---:|---:|---|---|
| without NGCC | 78 | 16 | 77 | 0.61 | [0.35, 1.09] | |
| NGCC alone | 54 | 20 | 54 | 0.83 | [0.47, 1.45] | |
| first event a break | 132 | 23 | 83 | 0.70 | [0.44, 1.13] | |
| first event a category-drop | 132 | 13 | 48 | 0.74 | [0.40, 1.36] | |
| first event patched | 132 | 10 | 45 | 0.59 | [0.29, 1.20] | |
| first event not patched | 132 | 26 | 86 | 0.78 | [0.49, 1.24] | |
| family group added | 132 | 36 | 131 | 0.64 | [0.43, 0.95] | |
| second event must also differ in level | 132 | 16 | 131 | 0.28 | [0.16, 0.48] | |

Counts: 132 candidates with a first event; 122 stayed under observation at least 30 days afterwards; 35 of those had an independent second event (median gap 10 days).

By process (candidates observed at least 30 days after a first event: with an independent second event / all):

| process | with second / observed | patched first event: with second / observed |
|---|---|---|
| NIST-PQC | 5/35 | 3/21 |
| KpqC | 1/12 | 1/10 |
| NIST-ADDSIG | 9/25 | 6/14 |
| NGCC | 20/50 | 0/0 |

## 03. Do glue findings predict a later break of the core mathematics?

Primary: hazard ratio of Z = **1.18**; attacker-cluster bootstrap 95% [0.49, 2.70], 99% [0.38, 3.59]; bootstrap p = 0.6950; failed replicates 0.000. First core events: 85, of which 13 followed a glue finding; 60 candidates were observed after a glue finding and before any core event.

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% interval above 1; no association needs the 95% interval inside 0.5 to 2.0).

Secondary (Wald intervals, model-based):

| model | events with Z = 0 | events with Z = 1 | candidates ever exposed | hazard ratio of Z | Wald 95% | note |
|---|---:|---:|---:|---:|---|---|
| NGCC alone | 20 | 5 | 34 | 0.64 | [0.22, 1.85] | |
| earlier processes alone | 52 | 8 | 26 | 1.91 | [0.84, 4.33] | |
| mirror: core finding, then first glue event | 62 | 6 | 69 | 0.61 | [0.25, 1.51] | |
| exposure: glue other than generic-bound-cap | 76 | 9 | 44 | 1.03 | [0.49, 2.18] | |
| exposure: strong glue findings | 76 | 9 | 33 | 1.50 | [0.71, 3.17] | |
| outcome: strong core events | 53 | 9 | 63 | 1.31 | [0.59, 2.91] | |

Candidates by ever-glue and ever-core within observation:

| process | neither | glue only | core only | both |
|---|---:|---:|---:|---:|
| NIST-PQC | 34 | 7 | 29 | 3 |
| KpqC | 4 | 5 | 7 | 1 |
| NIST-ADDSIG | 15 | 6 | 13 | 7 |
| NGCC | 30 | 29 | 15 | 10 |

