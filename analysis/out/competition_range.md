# NGCC against nine human-era competitions, with the competition as the unit (pre-registration 08)

Two coding passes, 73 candidates in both. Agreement on 'severe within 78 days': 1.00, Cohen's kappa 1.00 (bar 0.60).

By competition (agree / coded): AES 1998 15/15, eSTREAM 2005 34/34, PHC 2014 24/24.

Merged codes: 73 candidates; decided by: both passes agree 69, both passes agree on 78 days; they differ on the later record 2, both passes agree (earlier date, pass B) 2. Candidates on whose later record the passes differ (no effect on the 78-day code): 2. Severe results that could not be dated to the day: 0.

## 78-day risk of a first severe result, by competition

| competition | candidates | severe within 78 days | risk | exact 95% | run breaks |
|---|---:|---:|---:|---|---:|
| PHC 2014 | 24 | 0 | 0.00 | [0.00, 0.14] | 0 |
| KpqC 2022 | 17 | 2 | 0.12 | [0.01, 0.36] | 2 |
| AES 1998 | 15 | 2 | 0.13 | [0.02, 0.40] | 0 |
| eSTREAM 2005 | 34 | 6 | 0.18 | [0.07, 0.35] | 0 |
| NIST PQC 2017 | 73 | 15 | 0.21 | [0.12, 0.32] | 10 |
| NIST LWC 2019 | 56 | 13 | 0.23 | [0.13, 0.36] | 11 |
| CAESAR 2014 | 57 | 16 | 0.28 | [0.17, 0.42] | 1 |
| NIST additional signatures 2023 | 41 | 15 | 0.37 | [0.22, 0.53] | 8 |
| SHA-3 2008 | 51 | 20 | 0.39 | [0.26, 0.54] | 5 |
| **NGCC 2026, all first-round candidates** | 119 | 67 | 0.56 | | |
| NGCC 2026, key encapsulation, key exchange and signature | 84 | 54 | 0.64 | | |
| NGCC 2026, hash functions | 35 | 13 | 0.37 | | |

Human-era competitions: 9; mean risk 0.21, standard deviation 0.12, range 0.00 to 0.39. NIST PQC 2017 is number 5 from the lowest.

## Primary: NGCC (all 119) against the human-era competitions, logit scale

logit of NGCC's risk 0.25; human-era mean -1.47, standard deviation 1.02 (k = 9); attacker-cluster variance of NGCC's logit 0.159. **T = 1.50 on 8 degrees of freedom, two-sided p = 0.1724** (needed: below 0.00625).

**Pre-registered verdict: INCONCLUSIVE.**

## Secondary (descriptive)

| variant | k | NGCC | T | df | p |
|---|---:|---|---:|---:|---:|
| raw scale | 9 | 67/119 | 2.17 | 8 | 0.0622 |
| NGCC key encapsulation, key exchange and signature only (84) | 9 | 54/84 | 1.75 | 8 | 0.1178 |
| the same, raw scale | 9 | 54/84 | 2.57 | 8 | 0.0331 |
| clock of SHA-3, eSTREAM and PHC started at the submission deadline | 9 | 67/119 | 1.55 | 8 | 0.1602 |
| without PHC 2014 | 8 | 67/119 | 2.12 | 7 | 0.0722 |
| without KpqC 2022 | 8 | 67/119 | 1.38 | 7 | 0.2104 |
| without AES 1998 | 8 | 67/119 | 1.39 | 7 | 0.2082 |
| without eSTREAM 2005 | 8 | 67/119 | 1.40 | 7 | 0.2031 |
| without NIST PQC 2017 | 8 | 67/119 | 1.42 | 7 | 0.1983 |
| without NIST LWC 2019 | 8 | 67/119 | 1.44 | 7 | 0.1922 |
| without CAESAR 2014 | 8 | 67/119 | 1.49 | 7 | 0.1804 |
| without NIST additional signatures 2023 | 8 | 67/119 | 1.59 | 7 | 0.1569 |
| without SHA-3 2008 | 8 | 67/119 | 1.62 | 7 | 0.1492 |
| symmetric competitions only, against NGCC's hash track | 6 | 13/35 | 0.75 | 5 | 0.4847 |

With the clock started at the submission deadline: SHA-3 2008 19/51, eSTREAM 2005 4/34, PHC 2014 0/24.

## Pooled over candidates (as in attempt 6)

| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |
|---|---|---|---:|---|---|---|---|
| NGCC, all 119 / all human-era candidates | 67/119 (0.56) | 89/368 (0.24) | 2.33 | [1.83, 2.96] | [1.33, 3.25] | [1.68, 3.22] | [1.03, 3.67] |
| NGCC, 84 / all human-era candidates | 54/84 (0.64) | 89/368 (0.24) | 2.66 | [2.09, 3.38] | [1.50, 3.64] | [1.92, 3.68] | [1.09, 4.07] |

