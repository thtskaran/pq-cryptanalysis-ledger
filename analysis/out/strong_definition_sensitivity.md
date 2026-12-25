# Strong definition: sensitivity of the 78-day cohort comparison to cost recording

Costs coded for 119 NGCC severe tracker findings (85 state a cost; 29 below 2^128). Risk of a first strong event within 78 days; Katz and attacker-cluster bootstrap (5,000 replicates) 95% intervals.

| | definition | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [Katz] [cluster] | NGCC / 2017 [Katz] [cluster] |
|---|---|---:|---:|---:|---|---|
| A | v2.1 coding (NGCC tracker costs unknown) | 23/84 | 14/41 | 14/73 | 0.80 [0.46, 1.39] [0.23, 1.73] | 1.43 [0.79, 2.56] [0.43, 3.32] |
| B | coded costs, below 2^128 | 34/84 | 14/41 | 14/73 | 1.19 [0.72, 1.95] [0.47, 2.43] | 2.11 [1.23, 3.61] [0.81, 4.50] |
| C | coded costs, below 2^120 (all cohorts) | 29/84 | 13/41 | 14/73 | 1.09 [0.64, 1.86] [0.39, 2.43] | 1.80 [1.03, 3.14] [0.66, 3.97] |
| D | below 2^128, NGCC conditional findings excluded | 25/84 | 14/41 | 14/73 | 0.87 [0.51, 1.49] [0.25, 1.88] | 1.55 [0.87, 2.76] [0.42, 3.59] |
| E | below 2^120 and NGCC conditional findings excluded | 25/84 | 13/41 | 14/73 | 0.94 [0.54, 1.64] [0.27, 2.14] | 1.55 [0.87, 2.76] [0.42, 3.59] |

Share of severe rows (KEM/SIG) with a recorded post-attack cost: KpqC 0.29, NGCC 0.58, NIST-ADDSIG 0.43, NIST-PQC 0.53.

