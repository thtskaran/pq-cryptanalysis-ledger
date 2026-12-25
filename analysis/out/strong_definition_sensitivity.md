# Strong definition: sensitivity of the 78-day cohort comparison to cost recording

Costs coded for 119 NGCC severe tracker findings (85 state a cost; 29 below 2^128). Risk of a first strong event within 78 days; Katz and attacker-cluster bootstrap (5,000 replicates) 95% intervals.

| | definition | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [Katz] [cluster] | NGCC / 2017 [Katz] [cluster] |
|---|---|---:|---:|---:|---|---|
| A | v2.1 coding (NGCC tracker costs unknown) | 26/84 | 14/41 | 14/73 | 0.91 [0.53, 1.54] [0.25, 2.01] | 1.61 [0.91, 2.85] [0.44, 3.72] |
| B | coded costs, below 2^128 | 36/84 | 14/41 | 14/73 | 1.26 [0.77, 2.05] [0.52, 2.59] | 2.23 [1.31, 3.80] [0.89, 4.93] |
| C | coded costs, below 2^120 (all cohorts) | 31/84 | 13/41 | 14/73 | 1.16 [0.69, 1.98] [0.42, 2.61] | 1.92 [1.11, 3.33] [0.68, 4.20] |
| D | below 2^128, NGCC conditional findings excluded | 28/84 | 14/41 | 14/73 | 0.98 [0.58, 1.64] [0.27, 2.16] | 1.74 [0.99, 3.04] [0.49, 3.95] |
| E | below 2^120 and NGCC conditional findings excluded | 28/84 | 13/41 | 14/73 | 1.05 [0.61, 1.81] [0.30, 2.44] | 1.74 [0.99, 3.04] [0.49, 3.95] |

Share of severe rows (KEM/SIG) with a recorded post-attack cost: KpqC 0.25, NGCC 0.58, NIST-ADDSIG 0.43, NIST-PQC 0.52.

