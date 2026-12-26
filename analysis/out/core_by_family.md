# Breaks of the core mathematics by design family (exploratory, added in v2.6)

Not pre-registered; first seen in a cross-tabulation. Candidates: the 215 key-encapsulation and signature candidates. "Core": a severe event that attacks the underlying mathematics (coding S); "design-level": every other severe event.

| family group | candidates | with a core break | share | with a design-level severe finding | share | with any severe event |
|---|---:|---:|---:|---:|---:|---:|
| lattice-structured | 68 | 10 | 0.15 | 24 | 0.35 | 31 |
| lattice-unstructured | 19 | 5 | 0.26 | 6 | 0.32 | 9 |
| code | 53 | 31 | 0.58 | 14 | 0.26 | 40 |
| multivariate | 28 | 21 | 0.75 | 8 | 0.29 | 24 |
| isogeny | 8 | 2 | 0.25 | 4 | 0.50 | 5 |
| symmetric | 17 | 4 | 0.24 | 5 | 0.29 | 9 |
| hash | 8 | 2 | 0.25 | 3 | 0.38 | 4 |
| other | 14 | 10 | 0.71 | 4 | 0.29 | 10 |

"other" includes the single braid-group candidate. Shares are over the whole observation of each candidate, which differs by process.

## Hazard ratio against structured lattices (Cox, stratified by process, with type)

| outcome | family | hazard ratio | Wald 95% | attacker-cluster bootstrap 95% |
|---|---|---:|---|---|
| first core break | code | 4.26 | [2.23, 8.14] | [2.50, 8.66] |
| first core break | multivariate | 10.21 | [4.53, 23.02] | [4.84, 25.36] |
| first design-level severe finding | code | 1.06 | [0.55, 2.05] | [0.50, 2.67] |
| first design-level severe finding | multivariate | 0.56 | [0.25, 1.29] | [0.19, 1.59] |
| first severe event of any kind | code | 2.37 | [1.48, 3.81] | [1.50, 4.08] |
| first severe event of any kind | multivariate | 2.72 | [1.48, 4.98] | [1.46, 5.91] |

The model has a small ridge penalty (0.01) so that families with few events do not stop it converging; Section 4.2's model uses 0.05 and process indicators, so its figures for any severe event differ slightly from the last two rows.

