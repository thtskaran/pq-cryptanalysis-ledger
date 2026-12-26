# Strong definition: sensitivity of the 78-day cohort comparison to cost recording

Costs coded for 119 NGCC severe tracker findings (85 state a cost; 29 below 2^128). Risk of a first strong event within 78 days; Katz and attacker-cluster bootstrap (5,000 replicates) 95% intervals.

| | definition | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [Katz] [cluster] | NGCC / 2017 [Katz] [cluster] |
|---|---|---:|---:|---:|---|---|
| A | v2.1 coding (NGCC tracker costs unknown) | 23/84 | 14/41 | 14/73 | 0.80 [0.46, 1.39] [0.27, 1.75] | 1.43 [0.79, 2.56] [0.46, 3.24] |
| B | coded costs, below 2^128 | 34/84 | 14/41 | 14/73 | 1.19 [0.72, 1.95] [0.52, 2.41] | 2.11 [1.23, 3.61] [0.88, 4.52] |
| C | coded costs, below 2^120 (all cohorts) | 29/84 | 13/41 | 14/73 | 1.09 [0.64, 1.86] [0.42, 2.37] | 1.80 [1.03, 3.14] [0.67, 3.95] |
| D | below 2^128, NGCC conditional findings excluded | 25/84 | 14/41 | 14/73 | 0.87 [0.51, 1.49] [0.28, 1.86] | 1.55 [0.87, 2.76] [0.49, 3.48] |
| E | below 2^120 and NGCC conditional findings excluded | 25/84 | 13/41 | 14/73 | 0.94 [0.54, 1.64] [0.30, 2.09] | 1.55 [0.87, 2.76] [0.49, 3.48] |

Share of severe rows (KEM/SIG) with a recorded post-attack cost: KpqC 0.32, NGCC 0.58, NIST-ADDSIG 0.43, NIST-PQC 0.53.

