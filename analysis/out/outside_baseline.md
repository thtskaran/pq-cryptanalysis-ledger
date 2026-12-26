# The AI-era early break rate against three human-era competitions (pre-registration 06)

Two coding passes, 165 candidates in both. Agreement on 'severe within 78 days': 0.99, Cohen's kappa 0.99.

By competition (agree / coded): SHA-3 2008 51/51, CAESAR 2014 58/58, NIST LWC 2019 55/56.

Codes used: adjudicated codes (final.csv). Candidates: SHA-3 2008 51, CAESAR 2014 57, NIST LWC 2019 56.

## Risk of a first severe result within 78 days of public release

| cohort | era | candidates | with a severe result within 78 days | risk | of which run breaks |
|---|---|---:|---:|---:|---:|
| SHA-3 2008 | human | 51 | 20 | 0.39 | 5 |
| CAESAR 2014 | human | 57 | 16 | 0.28 | 1 |
| NIST LWC 2019 | human | 56 | 13 | 0.23 | 11 |
| NIST PQC 2017 | human | 73 | 15 | 0.21 | 10 |
| KpqC 2022 | human | 17 | 2 | 0.12 | 2 |
| NIST additional signatures 2023 | human | 41 | 15 | 0.37 | 8 |
| NGCC 2026 (KEM and signature) | AI | 84 | 54 | 0.64 | 20 |
| NGCC 2026 (hash functions) | AI | 35 | 13 | 0.37 | 3 |

## Primary: NGCC (KEM and signature candidates) against the three competitions pooled

| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |
|---|---|---|---:|---|---|---|---|
| NGCC / pooled three | 54/84 (0.64) | 49/164 (0.30) | 2.15 | [1.62, 2.86] | [1.20, 3.21] | [1.47, 3.15] | [0.85, 3.74] |

**Pre-registered verdict: INCONCLUSIVE** (yes needs both 99.17% intervals above 1 and NGCC above each competition singly).

## Secondary 1: each competition

| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |
|---|---|---|---:|---|---|---|---|
| NGCC / SHA-3 2008 | 54/84 (0.64) | 20/51 (0.39) | 1.64 | [1.12, 2.39] | [0.88, 3.16] | [0.99, 2.72] | [0.63, 4.40] |
| NGCC / CAESAR 2014 | 54/84 (0.64) | 16/57 (0.28) | 2.29 | [1.47, 3.57] | [1.19, 4.35] | [1.26, 4.17] | [0.86, 5.94] |
| NGCC / NIST LWC 2019 | 54/84 (0.64) | 13/56 (0.23) | 2.77 | [1.68, 4.58] | [1.40, 6.10] | [1.41, 5.45] | [1.01, 9.47] |
| SHA-3 2008 / NIST PQC 2017 | 20/51 (0.39) | 15/73 (0.21) | 1.91 | [1.08, 3.36] | [0.90, 3.92] | [0.89, 4.09] | [0.63, 5.29] |
| CAESAR 2014 / NIST PQC 2017 | 16/57 (0.28) | 15/73 (0.21) | 1.37 | [0.74, 2.52] | [0.66, 2.91] | [0.60, 3.12] | [0.48, 4.04] |
| NIST LWC 2019 / NIST PQC 2017 | 13/56 (0.23) | 15/73 (0.21) | 1.13 | [0.59, 2.18] | [0.47, 2.47] | [0.47, 2.73] | [0.30, 3.44] |
| pooled three / NIST PQC 2017 | 49/164 (0.30) | 15/73 (0.21) | 1.45 | [0.87, 2.42] | [0.85, 2.89] | [0.73, 2.88] | [0.71, 3.93] |

## Secondary 2: like for like, hash functions

| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |
|---|---|---|---:|---|---|---|---|
| NGCC hash track / SHA-3 2008 | 13/35 (0.37) | 20/51 (0.39) | 0.95 | [0.55, 1.64] | [0.28, 2.08] | [0.45, 1.99] | [0.12, 2.89] |

## Secondary 3: risk within one year (cohorts whose first round lasted a year)

CAESAR 2014: 23/57 = 0.40; NIST PQC 2017: 26/73 = 0.36. SHA-3's first round ended after about seven months and the lightweight round after four, so they have no one-year figure.

## Secondary 4: spread over the six human-era cohorts

78-day risk: KpqC 2022 0.12, NIST PQC 2017 0.21, NIST LWC 2019 0.23, CAESAR 2014 0.28, NIST additional signatures 2023 0.37, SHA-3 2008 0.39. Mean 0.27, standard deviation 0.10, highest 0.39. NGCC (KEM and signature): 0.64, which is 3.7 standard deviations above the human-era mean and 1.64 times the highest human-era cohort.

## Secondary 5 and 6: weaker results counted as events; run breaks only

| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |
|---|---|---|---:|---|---|---|---|
| NGCC / pooled three, weaker results counted for the three | 54/84 (0.64) | 89/164 (0.54) | 1.18 | [0.96, 1.47] | [0.67, 1.56] | [0.89, 1.58] | [0.48, 1.70] |
| NGCC / pooled three, run breaks only | 20/84 (0.24) | 17/164 (0.10) | 2.30 | [1.27, 4.15] | [0.63, 5.06] | [1.04, 5.09] | [0.30, 7.01] |

Candidates with a severe result whose date could not be fixed to the day (counted as no event within 78 days): 0.

## Added after the result was seen: who set the first events, and the SHA-3 time origin

Nothing in this section was pre-registered; it describes the data behind the tables above.

Attacker groups, as the cluster bootstrap counts them: NGCC's 54 first events within 78 days come from 17 groups, the three largest setting 12, 12, 11 (35 together); the three earlier competitions' 49 come from 34 groups, the three largest setting 4, 3, 2.

SHA-3 time origin. The pre-registered origin is NIST's posting of the accepted candidates (2008-12-10), 40 days after the submission deadline of 2008-10-31, and many submitters published their designs themselves in between. **10 of SHA-3's 20 results within 78 days are dated before the origin** and count as day 0 under the codebook's rule. No CAESAR or lightweight result is dated before its origin.

| reading of SHA-3 | hit | of | risk | NGCC KEM and signature / SHA-3 | NGCC hash track / SHA-3 |
|---|---:|---:|---:|---:|---:|
| pre-registered: within 78 days of NIST's posting, earlier results at day 0 | 20 | 51 | 0.39 | 1.64 | 0.95 |
| clock started at the submission deadline for every candidate | 19 | 51 | 0.37 | 1.73 | 1.00 |
| results after NIST's posting only, all candidates | 10 | 51 | 0.20 | 3.28 | 1.89 |
| results after NIST's posting only, candidates not already hit | 10 | 41 | 0.24 | 2.64 | 1.52 |

The second row gives every candidate at most 78 days of public exposure (less for those not published before NIST's posting), so it cannot overstate SHA-3's rate; the last two rows discard the results of the first 40 days and so understate it.

