# Recurrence of severe results (pre-registrations 02 and 03)

Candidates: 215; severe rows inside observation: 257; attacker clusters: 167.

## 02. Does a first severe result predict an independent second one?

Primary: hazard ratio of Z = **0.73**; attacker-cluster bootstrap 95% [0.47, 1.06], 99% [0.41, 1.22]; bootstrap p = 0.0810; failed replicates 0.000. First events: 132; independent second events: 37, among 131 candidates observed after a first event.

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% interval above 1).

Secondary (Wald intervals, model-based):

| model | events with Z = 0 | events with Z = 1 | candidates ever exposed | hazard ratio of Z | Wald 95% | note |
|---|---:|---:|---:|---:|---|---|
| without NGCC | 78 | 17 | 77 | 0.63 | [0.36, 1.11] | |
| NGCC alone | 54 | 20 | 54 | 0.83 | [0.47, 1.45] | |
| first event a break | 132 | 23 | 82 | 0.71 | [0.44, 1.13] | |
| first event a category-drop | 132 | 14 | 49 | 0.76 | [0.42, 1.37] | |
| first event patched | 132 | 11 | 46 | 0.61 | [0.31, 1.21] | |
| first event not patched | 132 | 26 | 85 | 0.79 | [0.50, 1.25] | |
| family group added | 132 | 37 | 131 | 0.65 | [0.44, 0.97] | |
| second event must also differ in level | 132 | 17 | 131 | 0.29 | [0.17, 0.49] | |

Counts: 132 candidates with a first event; 123 stayed under observation at least 30 days afterwards; 36 of those had an independent second event (median gap 12 days).

By process (candidates observed at least 30 days after a first event: with an independent second event / all):

| process | with second / observed | patched first event: with second / observed |
|---|---|---|
| NIST-PQC | 5/35 | 3/21 |
| KpqC | 2/13 | 2/11 |
| NIST-ADDSIG | 9/25 | 6/14 |
| NGCC | 20/50 | 0/0 |

## 03. Do glue findings predict a later break of the core mathematics?

Primary: hazard ratio of Z = **1.15**; attacker-cluster bootstrap 95% [0.47, 2.58], 99% [0.30, 3.49]; bootstrap p = 0.7720; failed replicates 0.000. First core events: 86, of which 13 followed a glue finding; 59 candidates were observed after a glue finding and before any core event.

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% interval above 1; no association needs the 95% interval inside 0.5 to 2.0).

Secondary (Wald intervals, model-based):

| model | events with Z = 0 | events with Z = 1 | candidates ever exposed | hazard ratio of Z | Wald 95% | note |
|---|---:|---:|---:|---:|---|---|
| NGCC alone | 20 | 5 | 34 | 0.64 | [0.22, 1.85] | |
| earlier processes alone | 53 | 8 | 25 | 1.82 | [0.80, 4.13] | |
| mirror: core finding, then first glue event | 61 | 7 | 70 | 0.70 | [0.30, 1.64] | |
| exposure: glue other than generic-bound-cap | 77 | 9 | 43 | 1.00 | [0.47, 2.11] | |
| exposure: strong glue findings | 77 | 9 | 33 | 1.45 | [0.69, 3.06] | |
| outcome: strong core events | 54 | 9 | 62 | 1.27 | [0.58, 2.82] | |

Candidates by ever-glue and ever-core within observation:

| process | neither | glue only | core only | both |
|---|---:|---:|---:|---:|
| NIST-PQC | 34 | 7 | 29 | 3 |
| KpqC | 4 | 4 | 7 | 2 |
| NIST-ADDSIG | 15 | 6 | 13 | 7 |
| NGCC | 30 | 29 | 15 | 10 |

