# Same-window cohort comparison: first 78 days after public release, exact 95% CIs

Source: analysis/rate_ratios_78d.py on analysis/out/survival_table*.csv. Every scheme censored at 78 d.

## Event set: all severe

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        3 |           3.22 |   0.93 |    0.19 |    2.73 |
| NGCC          |  84 |       54 |           8.61 |   6.28 |    4.71 |    8.19 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         2.43 |    1.35 |    4.64 |
| NGCC / NIST-PQC         |         5.46 |    3.03 |   10.41 |
| NGCC / KpqC             |         6.73 |    2.18 |   33.65 |
| NGCC / pooled 2017-2023 |         4.2  |    2.67 |    6.68 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 54.0/84.0 vs 15.0/41.0 |         1.76 | [1.14, 2.71]  | [0.97, 3.14]              |         2.43 | [0.84, 6.18]                     |
| NGCC / NIST-PQC    | 54.0/84.0 vs 15.0/73.0 |         3.13 | [1.94, 5.05]  | [1.67, 6.08]              |         5.46 | [2.02, 13.84]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

### 78-day-truncated Cox (all severe; reference: structured lattice, KEM, NIST-PQC; ridge 0.05)

| covariate               |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |
|:------------------------|------------:|----------------------:|----------------------:|------:|
| competition_KpqC        |       0.729 |                 0.258 |                 2.058 | 0.551 |
| competition_NGCC        |       3.986 |                 2.435 |                 6.526 | 0     |
| competition_NIST-ADDSIG |       1.415 |                 0.728 |                 2.752 | 0.306 |

## Event set: harmonised (256-bit caps removed)

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        3 |           3.22 |   0.93 |    0.19 |    2.73 |
| NGCC          |  84 |       44 |          10.26 |   4.29 |    3.12 |    5.76 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.66 |    0.91 |    3.22 |
| NGCC / NIST-PQC         |         3.73 |    2.03 |    7.21 |
| NGCC / KpqC             |         4.6  |    1.47 |   23.15 |
| NGCC / pooled 2017-2023 |         2.87 |    1.79 |    4.65 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 44.0/84.0 vs 15.0/41.0 |         1.43 | [0.91, 2.25]  | [0.73, 2.71]              |         1.66 | [0.57, 4.36]                     |
| NGCC / NIST-PQC    | 44.0/84.0 vs 15.0/73.0 |         2.55 | [1.55, 4.18]  | [1.22, 5.14]              |         3.73 | [1.29, 9.30]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

## Event set: strong

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        3 |           3.22 |   0.93 |    0.19 |    2.73 |
| NGCC          |  84 |       34 |          12.43 |   2.73 |    1.89 |    3.82 |
| NIST-ADDSIG   |  41 |       14 |           6    |   2.33 |    1.28 |    3.92 |
| NIST-PQC      |  73 |       14 |          13.15 |   1.06 |    0.58 |    1.79 |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.17 |    0.61 |    2.36 |
| NGCC / NIST-PQC         |         2.57 |    1.34 |    5.18 |
| NGCC / KpqC             |         2.93 |    0.92 |   14.92 |
| NGCC / pooled 2017-2023 |         1.97 |    1.18 |    3.32 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 34.0/84.0 vs 14.0/41.0 |         1.19 | [0.72, 1.95]  | [0.52, 2.41]              |         1.17 | [0.37, 3.19]                     |
| NGCC / NIST-PQC    | 34.0/84.0 vs 14.0/73.0 |         2.11 | [1.23, 3.61]  | [0.88, 4.52]              |         2.57 | [0.83, 6.57]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 48

## Event set: practical breaks only

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       20 |          14.15 |   1.41 |    0.86 |    2.18 |
| NIST-ADDSIG   |  41 |        8 |           7.26 |   1.1  |    0.48 |    2.17 |
| NIST-PQC      |  73 |       10 |          13.97 |   0.72 |    0.34 |    1.32 |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.28 |    0.54 |    3.37 |
| NGCC / NIST-PQC         |         1.97 |    0.88 |    4.72 |
| NGCC / KpqC             |         2.38 |    0.58 |   20.97 |
| NGCC / pooled 2017-2023 |         1.74 |    0.89 |    3.4  |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 20.0/84.0 vs 8.0/41.0  |         1.22 | [0.59, 2.53]  | [0.36, 3.85]              |         1.28 | [0.30, 5.04]                     |
| NGCC / NIST-PQC    | 20.0/84.0 vs 10.0/73.0 |         1.74 | [0.87, 3.47]  | [0.49, 5.01]              |         1.97 | [0.46, 6.57]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 36, NIST-ADDSIG 50, NIST-PQC 78

## Event set: strict (human-confirmed)

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        3 |           3.22 |   0.93 |    0.19 |    2.73 |
| NGCC          |  84 |       50 |           9.31 |   5.37 |    3.98 |    7.08 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         2.08 |    1.15 |    3.99 |
| NGCC / NIST-PQC         |         4.67 |    2.58 |    8.95 |
| NGCC / KpqC             |         5.76 |    1.86 |   28.85 |
| NGCC / pooled 2017-2023 |         3.59 |    2.27 |    5.75 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 50.0/84.0 vs 15.0/41.0 |         1.63 | [1.05, 2.53]  | [0.85, 2.98]              |         2.08 | [0.71, 5.24]                     |
| NGCC / NIST-PQC    | 50.0/84.0 vs 15.0/73.0 |         2.9  | [1.78, 4.70]  | [1.51, 5.71]              |         4.67 | [1.70, 11.75]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 74, NIST-ADDSIG 42, NIST-PQC 57

## Event set: AI-credited removed

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        3 |           3.22 |   0.93 |    0.19 |    2.73 |
| NGCC          |  84 |       16 |          15.58 |   1.03 |    0.59 |    1.67 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         0.4  |    0.18 |    0.86 |
| NGCC / NIST-PQC         |         0.89 |    0.41 |    1.94 |
| NGCC / KpqC             |         1.1  |    0.32 |    5.9  |
| NGCC / pooled 2017-2023 |         0.69 |    0.35 |    1.28 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 16.0/84.0 vs 15.0/41.0 |         0.52 | [0.29, 0.95]  | [0.24, 1.06]              |         0.4  | [0.15, 1.00]                     |
| NGCC / NIST-PQC    | 16.0/84.0 vs 15.0/73.0 |         0.93 | [0.49, 1.74]  | [0.43, 2.05]              |         0.89 | [0.37, 2.22]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 64, NIST-ADDSIG 42, NIST-PQC 57
