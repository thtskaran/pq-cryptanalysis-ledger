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
| all severe | NIST 2017 | 0.643 | 0.101 | 2.96 | 6.39 [2.95, 15.12] | 672 |
| all severe | 2023 signatures | 0.643 | 0.324 | 1.76 | 1.98 [1.04, 6.05] | 258 |
| strong | NIST 2017 | 0.429 | 0.083 | 2.11 | 5.14 [1.99, 13.27] | 662 |
| strong | 2023 signatures | 0.429 | 0.296 | 1.26 | 1.45 [0.57, 5.70] | 258 |
| practical breaks only | NIST 2017 | 0.286 | 0.045 | 1.97 | 6.35 [1.32, 31.17] | 735 |
| practical breaks only | 2023 signatures | 0.286 | 0.179 | 1.46 | 1.59 [0.35, 21.81] | 296 |

Reading: the expected NGCC risk is at or below the earlier cohorts' own risk, because NGCC submissions claim proofs more often and rest on novel assumptions no more often. The coded maturity features therefore do not account for the NGCC excess; a claimed proof, which marked the survivors of earlier processes, does not mark them in NGCC.

