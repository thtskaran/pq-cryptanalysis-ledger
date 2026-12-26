# Severe results aimed at the hardness problem, by design family (exploratory, added in v2.6)

Not pre-registered; first seen in a cross-tabulation, then reviewed adversarially (verdict: weakened; this output carries the checks that review asked for). Candidates: the 215 key-encapsulation and signature candidates. "Core": a severe event whose technique targets the hardness problem or trapdoor (coding S); "design-level": every other severe event. A "margin finding" is a core event that was not run and whose stated cost is less than 10% below the claimed level.

| family group | candidates | with a core event | share | only margin findings | with a core event that is not a margin finding | with a run core break | with a design-level severe finding | with any severe event |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| lattice-structured | 68 | 10 | 0.15 | 3 | 7 | 1 | 24 | 31 |
| lattice-unstructured | 19 | 5 | 0.26 | 0 | 5 | 3 | 6 | 9 |
| code | 53 | 31 | 0.58 | 8 | 23 | 7 | 14 | 40 |
| multivariate | 28 | 21 | 0.75 | 0 | 21 | 11 | 8 | 24 |
| isogeny | 8 | 2 | 0.25 | 0 | 2 | 2 | 4 | 5 |
| symmetric | 17 | 4 | 0.24 | 2 | 2 | 0 | 5 | 9 |
| hash | 8 | 2 | 0.25 | 0 | 2 | 0 | 3 | 4 |
| other | 14 | 10 | 0.71 | 1 | 9 | 9 | 4 | 10 |

"other" includes the single braid-group candidate. Shares are over the whole observation of each candidate, which differs by process.

Candidates whose only core events are margin findings: lattice-structured: COMPASS-KEM, Rudraksh2, ZEN; code: SYDO, BIKE-MLThre, BRA, HARE, QUBE, TriQ-KEM, BIKE, HQC; symmetric: SDitH, AIMer; other: TRINE.

## Hazard ratio against structured lattices (Cox, stratified by process, with type)

First core event, no penalty: code-based 5.15 [2.51, 10.59], attacker-cluster bootstrap 95% [2.79, 14.84]; multivariate 13.56 [5.52, 33.30], bootstrap [5.43, 47.77] (946 of 1000 replicates converged). Wald intervals below.

| outcome or model | structured lattice | code-based | hazard ratio | multivariate | hazard ratio |
|---|---|---|---|---|---|
| first core event (as above) | 10/68 | 31/53 | 5.15 [2.51, 10.59] | 21/28 | 13.56 [5.52, 33.30] |
| the same, ridge penalty 0.01 | 10/68 | 31/53 | 4.26 [2.23, 8.14] | 21/28 | 10.21 [4.53, 23.02] |
| the same, ridge penalty 0.05 (the penalty of Section 4.2) | 10/68 | 31/53 | 2.91 [1.71, 4.97] | 21/28 | 5.66 [2.89, 11.09] |
| core events that are not margin findings | 7/68 | 23/53 | 4.70 [2.00, 11.03] | 21/28 | 15.18 [5.60, 41.18] |
| core breaks that were run | 1/68 | 7/53 | 9.70 [1.18, 79.77] | 11/28 | 71.49 [7.85, 650.82] |
| core, technique coding C1 | 9/68 | 23/53 | 4.28 [1.96, 9.32] | 14/28 | 11.54 [4.10, 32.50] |
| core, adjusted for a novel assumption, an own assumption, a prior designer and no full statement | 10/68 | 31/53 | 5.26 [2.50, 11.09] | 21/28 | 9.54 [3.74, 24.36] |
| core, three earlier processes, these three families only | 5/33 | 19/32 | 5.52 [2.02, 15.06] | 18/22 | 16.89 [5.16, 55.31] |
| core, NGCC alone, these three families only | 5/35 | 12/21 | 5.25 [1.83, 15.03] | 3/6 | 13.73 [1.98, 95.03] |
| core not margin, NGCC alone, these three families only | 2/35 | 6/21 | 5.11 [1.03, 25.38] | 3/6 | 27.52 [2.17, 348.54] |
| first design-level severe finding (coding S) | 24/68 | 14/53 | 1.07 [0.55, 2.11] | 8/28 | 0.53 [0.23, 1.25] |
| design-level, technique coding C1 | 24/68 | 22/53 | 1.63 [0.90, 2.96] | 12/28 | 1.05 [0.49, 2.24] |
| design-level with margin findings counted as design-level | 26/68 | 27/53 | 2.21 [1.26, 3.86] | 11/28 | 0.85 [0.40, 1.81] |
| first severe event of any kind | 31/68 | 40/53 | 2.48 [1.53, 4.02] | 24/28 | 2.84 [1.53, 5.27] |

Events are candidates with the event over candidates in the fit. Section 4.2's model for any severe event uses process indicators and a ridge penalty of 0.05, so its figures (2.0 and 2.1) differ from the last row.

