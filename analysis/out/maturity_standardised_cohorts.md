# Cohort comparison standardised for coded submission maturity (v2.2)

78-day risk of a first event. *Expected* is the NGCC risk predicted from the earlier cohort's risk in each (assumption novelty x claimed proof) stratum, at NGCC's own mix of strata. *Standardised ratio* = observed / expected; *crude ratio* is Table 4's. Attacker-cluster bootstrap 95% intervals (5,000 replicates).

## First events within 78 days by stratum (all severe): events / candidates

| stratum | NIST 2017 | 2023 signatures | NGCC |
|---|---:|---:|---:|
| established, no full proof | 5/20 | 2/3 | 14/20 |
| established, proof | 1/29 | 1/18 | 23/42 |
| novel, no full proof | 9/18 | 9/14 | 3/4 |
| novel, proof | 0/2 | 3/6 | 14/18 |

Candidates with coded features: NGCC 84, NIST-PQC 69, NIST-ADDSIG 41, KpqC 17. NGCC feature confidence: {'low': 58, 'medium': 26}.

## Standardised comparison

| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |
|---|---|---:|---:|---:|---|---:|
| all severe | NIST 2017 | 0.643 | 0.101 | 2.96 | 6.39 [2.93, 15.65] | 693 |
| all severe | 2023 signatures | 0.643 | 0.324 | 1.76 | 1.98 [1.05, 6.55] | 284 |
| strong | NIST 2017 | 0.405 | 0.083 | 1.99 | 4.86 [1.89, 12.83] | 662 |
| strong | 2023 signatures | 0.405 | 0.296 | 1.19 | 1.37 [0.58, 5.32] | 255 |
| practical breaks only | NIST 2017 | 0.238 | 0.045 | 1.64 | 5.29 [1.36, 27.50] | 680 |
| practical breaks only | 2023 signatures | 0.238 | 0.179 | 1.22 | 1.33 [0.37, 19.32] | 267 |

Reading as of v2.2: the expected NGCC risk is at or below the earlier cohorts' own risk, because NGCC submissions appear to claim proofs more often and rest on novel assumptions no more often.

**v2.4 caution.** A blind re-coding of the proof feature for 64 sampled candidates agreed with the feature file on 72% (Cohen's kappa 0.40; analysis/out/proof_recode_check.md), and in that sample the difference between cohorts in proof claims did not appear. The proof half of the strata above is therefore not reliable. The table below standardises on assumption novelty alone.

## Standardised on assumption novelty alone (added in v2.4)

| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |
|---|---|---:|---:|---:|---|---:|
| all severe | NIST 2017 | 0.643 | 0.208 | 2.96 | 3.09 [1.80, 5.81] | 0 |
| all severe | 2023 signatures | 0.643 | 0.263 | 1.76 | 2.45 [1.38, 4.89] | 0 |
| strong | NIST 2017 | 0.405 | 0.193 | 1.99 | 2.10 [0.97, 4.24] | 0 |
| strong | 2023 signatures | 0.405 | 0.227 | 1.19 | 1.78 [0.81, 3.78] | 0 |
| practical breaks only | NIST 2017 | 0.238 | 0.135 | 1.64 | 1.77 [0.54, 4.72] | 4 |
| practical breaks only | 2023 signatures | 0.238 | 0.149 | 1.22 | 1.60 [0.47, 5.61] | 8 |

Novel-assumption candidates by process: KpqC 4/17, NGCC 22/84, NIST-ADDSIG 20/41, NIST-PQC 20/69.

## Standardised on the blind-coded statement (added in v2.6, not pre-registered)

Strata from two blind readings of every specification (`data/ledger/proof_statement/final.csv`): no full-scheme security statement; a full statement resting on assumptions studied before the submission; a full statement resting on an assumption of the submission's own (13 candidates whose two readers differ on the assumption are counted here).

| stratum (all severe, first events within 78 days / candidates) | NIST 2017 | 2023 signatures | KpqC | NGCC |
|---|---:|---:|---:|---:|
| full statement, earlier assumption | 4/37 | 3/16 | 0/7 | 28/45 |
| full statement, own assumption | 4/14 | 3/11 | 1/5 | 20/31 |
| no full statement | 7/22 | 9/14 | 2/5 | 6/8 |

| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |
|---|---|---:|---:|---:|---|---:|
| all severe | NIST 2017 | 0.643 | 0.194 | 3.13 | 3.32 [1.66, 7.87] | 0 |
| all severe | 2023 signatures | 0.643 | 0.262 | 1.76 | 2.45 [1.24, 5.79] | 0 |
| strong | NIST 2017 | 0.405 | 0.179 | 2.11 | 2.26 [0.96, 5.98] | 0 |
| strong | 2023 signatures | 0.405 | 0.229 | 1.19 | 1.77 [0.74, 4.48] | 1 |
| practical breaks only | NIST 2017 | 0.238 | 0.140 | 1.74 | 1.70 [0.50, 6.05] | 2 |
| practical breaks only | 2023 signatures | 0.238 | 0.108 | 1.22 | 2.21 [0.58, 11.38] | 3 |

