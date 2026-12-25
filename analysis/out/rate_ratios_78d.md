# Same-window cohort comparison: first 78 days after public release, exact 95% CIs

Source: analysis/rate_ratios_78d.py on analysis/out/survival_table*.csv. Every scheme censored at 78 d.

## Event set: all severe

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       54 |           8.61 |   6.28 |    4.71 |    8.19 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         2.43 |    1.35 |    4.64 |
| NGCC / NIST-PQC         |         5.46 |    3.03 |   10.41 |
| NGCC / KpqC             |        10.55 |    2.78 |   89.33 |
| NGCC / pooled 2017-2023 |         4.36 |    2.76 |    6.97 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 54.0/84.0 vs 15.0/41.0 |         1.76 | [1.14, 2.71]  | [0.95, 3.22]              |         2.43 | [0.82, 6.39]                     |
| NGCC / NIST-PQC    | 54.0/84.0 vs 15.0/73.0 |         3.13 | [1.94, 5.05]  | [1.63, 6.21]              |         5.46 | [1.87, 13.93]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

### 78-day-truncated Cox (all severe; reference: structured lattice, KEM, NIST-PQC; ridge 0.05)

| covariate               |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |
|:------------------------|------------:|----------------------:|----------------------:|------:|
| competition_KpqC        |       0.557 |                 0.178 |                 1.738 | 0.313 |
| competition_NGCC        |       4.036 |                 2.461 |                 6.619 | 0     |
| competition_NIST-ADDSIG |       1.445 |                 0.741 |                 2.817 | 0.28  |

## Event set: harmonised (256-bit caps removed)

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       44 |          10.26 |   4.29 |    3.12 |    5.76 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.66 |    0.91 |    3.22 |
| NGCC / NIST-PQC         |         3.73 |    2.03 |    7.21 |
| NGCC / KpqC             |         7.21 |    1.88 |   61.38 |
| NGCC / pooled 2017-2023 |         2.98 |    1.85 |    4.85 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 44.0/84.0 vs 15.0/41.0 |         1.43 | [0.91, 2.25]  | [0.70, 2.75]              |         1.66 | [0.54, 4.45]                     |
| NGCC / NIST-PQC    | 44.0/84.0 vs 15.0/73.0 |         2.55 | [1.55, 4.18]  | [1.21, 5.08]              |         3.73 | [1.26, 9.71]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

## Event set: strong

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       36 |          12.07 |   2.98 |    2.09 |    4.13 |
| NIST-ADDSIG   |  41 |       14 |           6    |   2.33 |    1.28 |    3.92 |
| NIST-PQC      |  73 |       14 |          13.15 |   1.06 |    0.58 |    1.79 |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.28 |    0.67 |    2.56 |
| NGCC / NIST-PQC         |         2.8  |    1.47 |    5.62 |
| NGCC / KpqC             |         5.01 |    1.29 |   42.98 |
| NGCC / pooled 2017-2023 |         2.24 |    1.34 |    3.76 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 36.0/84.0 vs 14.0/41.0 |         1.26 | [0.77, 2.05]  | [0.52, 2.59]              |         1.28 | [0.37, 3.61]                     |
| NGCC / NIST-PQC    | 36.0/84.0 vs 14.0/73.0 |         2.23 | [1.31, 3.80]  | [0.89, 4.93]              |         2.8  | [0.84, 7.70]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 48

## Event set: practical breaks only

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       24 |          13.42 |   1.79 |    1.15 |    2.66 |
| NIST-ADDSIG   |  41 |        8 |           7.26 |   1.1  |    0.48 |    2.17 |
| NIST-PQC      |  73 |       10 |          13.97 |   0.72 |    0.34 |    1.32 |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.62 |    0.71 |    4.18 |
| NGCC / NIST-PQC         |         2.5  |    1.15 |    5.85 |
| NGCC / KpqC             |         3.01 |    0.75 |   26.25 |
| NGCC / pooled 2017-2023 |         2.2  |    1.16 |    4.2  |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 24.0/84.0 vs 8.0/41.0  |         1.46 | [0.72, 2.97]  | [0.35, 4.43]              |         1.62 | [0.29, 6.26]                     |
| NGCC / NIST-PQC    | 24.0/84.0 vs 10.0/73.0 |         2.09 | [1.07, 4.07]  | [0.46, 6.19]              |         2.5  | [0.43, 9.10]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 36, NIST-ADDSIG 50, NIST-PQC 78

## Event set: strict (human-confirmed)

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       50 |           9.31 |   5.37 |    3.98 |    7.08 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         2.08 |    1.15 |    3.99 |
| NGCC / NIST-PQC         |         4.67 |    2.58 |    8.95 |
| NGCC / KpqC             |         9.02 |    2.37 |   76.57 |
| NGCC / pooled 2017-2023 |         3.73 |    2.35 |    6    |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 50.0/84.0 vs 15.0/41.0 |         1.63 | [1.05, 2.53]  | [0.82, 3.00]              |         2.08 | [0.68, 5.33]                     |
| NGCC / NIST-PQC    | 50.0/84.0 vs 15.0/73.0 |         2.9  | [1.78, 4.70]  | [1.42, 5.66]              |         4.67 | [1.59, 11.47]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

## Event set: AI-credited removed

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       16 |          15.58 |   1.03 |    0.59 |    1.67 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         0.4  |    0.18 |    0.86 |
| NGCC / NIST-PQC         |         0.89 |    0.41 |    1.94 |
| NGCC / KpqC             |         1.73 |    0.41 |   15.48 |
| NGCC / pooled 2017-2023 |         0.71 |    0.37 |    1.34 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 16.0/84.0 vs 15.0/41.0 |         0.52 | [0.29, 0.95]  | [0.23, 1.08]              |         0.4  | [0.15, 1.01]                     |
| NGCC / NIST-PQC    | 16.0/84.0 vs 15.0/73.0 |         0.93 | [0.49, 1.74]  | [0.40, 2.06]              |         0.89 | [0.34, 2.23]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 64, NIST-ADDSIG 42, NIST-PQC 57
