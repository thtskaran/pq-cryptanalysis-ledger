# Severe results aimed at the hardness problem, by design family (exploratory, added in v2.6)

Not pre-registered; first seen in a cross-tabulation, then reviewed adversarially (verdict: weakened; this output carries the checks that review asked for). Candidates: the 215 key-encapsulation and signature candidates. "Core": a severe event whose technique targets the hardness problem or trapdoor (coding S); "design-level": every other severe event. A "margin finding" is a core event that was not run and whose stated cost is less than 10% below the claimed level.

| family group | candidates | with a core event | share | only margin findings | with a core event that is not a margin finding | with a run core break | with a design-level severe finding | with any severe event |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| lattice-structured | 68 | 11 | 0.16 | 3 | 8 | 1 | 24 | 31 |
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

First core event, no penalty: code-based 4.63 [2.31, 9.29], attacker-cluster bootstrap 95% [2.41, 12.28]; multivariate 11.58 [4.85, 27.69], bootstrap [5.05, 41.28] (944 of 1000 replicates converged). Wald intervals below.

| outcome or model | structured lattice | code-based | hazard ratio | multivariate | hazard ratio |
|---|---|---|---|---|---|
| first core event (as above) | 11/68 | 31/53 | 4.63 [2.31, 9.29] | 21/28 | 11.58 [4.85, 27.69] |
| the same, ridge penalty 0.01 | 11/68 | 31/53 | 3.93 [2.08, 7.40] | 21/28 | 9.04 [4.08, 20.05] |
| the same, ridge penalty 0.05 (the penalty of Section 4.2) | 11/68 | 31/53 | 2.78 [1.64, 4.71] | 21/28 | 5.29 [2.72, 10.29] |
| core events that are not margin findings | 8/68 | 23/53 | 4.08 [1.81, 9.18] | 21/28 | 12.49 [4.81, 32.44] |
| core breaks that were run | 1/68 | 7/53 | 9.70 [1.18, 79.77] | 11/28 | 71.49 [7.85, 650.82] |
| core, technique coding C1 | 10/68 | 23/53 | 3.82 [1.80, 8.09] | 14/28 | 9.48 [3.49, 25.73] |
| core, adjusted for a novel assumption, an own assumption, a prior designer and no full statement | 11/68 | 31/53 | 4.66 [2.26, 9.58] | 21/28 | 7.99 [3.22, 19.84] |
| core, three earlier processes, these three families only | 6/33 | 19/32 | 4.59 [1.80, 11.70] | 18/22 | 12.70 [4.17, 38.68] |
| core, NGCC alone, these three families only | 5/35 | 12/21 | 5.25 [1.83, 15.03] | 3/6 | 13.73 [1.98, 95.03] |
| core not margin, NGCC alone, these three families only | 2/35 | 6/21 | 5.11 [1.03, 25.38] | 3/6 | 27.52 [2.17, 348.54] |
| first design-level severe finding (coding S) | 24/68 | 14/53 | 1.07 [0.55, 2.11] | 8/28 | 0.53 [0.23, 1.25] |
| design-level, technique coding C1 | 24/68 | 22/53 | 1.63 [0.90, 2.96] | 12/28 | 1.05 [0.49, 2.24] |
| design-level with margin findings counted as design-level | 26/68 | 27/53 | 2.21 [1.26, 3.86] | 11/28 | 0.85 [0.40, 1.81] |
| first severe event of any kind | 31/68 | 40/53 | 2.40 [1.48, 3.89] | 24/28 | 2.72 [1.47, 5.03] |

Events are candidates with the event over candidates in the fit. Section 4.2's model for any severe event uses process indicators and a ridge penalty of 0.05, so its figures (2.0 and 2.1) differ from the last row.

