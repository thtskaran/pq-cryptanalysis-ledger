# Same-window cohort comparison: first 78 days after public release, exact 95% CIs

Source: analysis/rate_ratios_78d.py on analysis/out/survival_table*.csv. Every scheme censored at 78 d.

## Event set: all severe

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       50 |           8.68 |   5.76 |    4.28 |    7.6  |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         2.24 |    1.23 |    4.29 |
| NGCC / NIST-PQC         |         5.01 |    2.77 |    9.61 |
| NGCC / KpqC             |         9.69 |    2.55 |   82.2  |
| NGCC / pooled 2017-2023 |         4    |    2.52 |    6.45 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 50.0/84.0 vs 15.0/41.0 |         1.63 | [1.05, 2.53]  | [0.78, 2.98]              |         2.24 | [0.66, 5.90]                     |
| NGCC / NIST-PQC    | 50.0/84.0 vs 15.0/73.0 |         2.9  | [1.78, 4.70]  | [1.37, 5.81]              |         5.01 | [1.54, 13.22]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 42, NIST-ADDSIG 42, NIST-PQC 57

### 78-day-truncated Cox (all severe; reference: structured lattice, KEM, NIST-PQC; ridge 0.05)

| covariate               |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |
|:------------------------|------------:|----------------------:|----------------------:|------:|
| competition_KpqC        |       0.558 |                 0.179 |                 1.743 | 0.316 |
| competition_NGCC        |       3.701 |                 2.244 |                 6.104 | 0     |
| competition_NIST-ADDSIG |       1.423 |                 0.728 |                 2.779 | 0.302 |

## Event set: harmonised (256-bit caps removed)

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       47 |           9.58 |   4.91 |    3.61 |    6.53 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.9  |    1.05 |    3.67 |
| NGCC / NIST-PQC         |         4.27 |    2.34 |    8.21 |
| NGCC / KpqC             |         8.25 |    2.16 |   70.12 |
| NGCC / pooled 2017-2023 |         3.41 |    2.13 |    5.52 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 47.0/84.0 vs 15.0/41.0 |         1.53 | [0.98, 2.39]  | [0.73, 2.84]              |         1.9  | [0.61, 4.95]                     |
| NGCC / NIST-PQC    | 47.0/84.0 vs 15.0/73.0 |         2.72 | [1.67, 4.44]  | [1.28, 5.46]              |         4.27 | [1.41, 10.86]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 66, NIST-ADDSIG 42, NIST-PQC 57

## Event set: strong

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       26 |          13.08 |   1.99 |    1.3  |    2.91 |
| NIST-ADDSIG   |  41 |       14 |           6    |   2.33 |    1.28 |    3.92 |
| NIST-PQC      |  73 |       14 |          13.15 |   1.06 |    0.58 |    1.79 |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         0.85 |    0.43 |    1.77 |
| NGCC / NIST-PQC         |         1.87 |    0.94 |    3.87 |
| NGCC / KpqC             |         3.34 |    0.84 |   29.06 |
| NGCC / pooled 2017-2023 |         1.49 |    0.85 |    2.61 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 26.0/84.0 vs 14.0/41.0 |         0.91 | [0.53, 1.54]  | [0.25, 2.01]              |         0.85 | [0.17, 2.62]                     |
| NGCC / NIST-PQC    | 26.0/84.0 vs 14.0/73.0 |         1.61 | [0.91, 2.85]  | [0.44, 3.72]              |         1.87 | [0.39, 5.57]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 59, NIST-ADDSIG 42, NIST-PQC 48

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
| NGCC          |  84 |       48 |           9.36 |   5.13 |    3.78 |    6.8  |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         1.99 |    1.09 |    3.82 |
| NGCC / NIST-PQC         |         4.46 |    2.45 |    8.57 |
| NGCC / KpqC             |         8.62 |    2.26 |   73.2  |
| NGCC / pooled 2017-2023 |         3.56 |    2.23 |    5.75 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 48.0/84.0 vs 15.0/41.0 |         1.56 | [1.00, 2.43]  | [0.75, 2.90]              |         1.99 | [0.61, 5.15]                     |
| NGCC / NIST-PQC    | 48.0/84.0 vs 15.0/73.0 |         2.78 | [1.71, 4.53]  | [1.27, 5.42]              |         4.46 | [1.39, 11.09]                    |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 42, NIST-ADDSIG 42, NIST-PQC 57

## Event set: AI-credited removed

| competition   |   n |   events |   scheme_years |   rate |   ci_lo |   ci_hi |
|:--------------|----:|---------:|---------------:|-------:|--------:|--------:|
| KpqC          |  17 |        2 |           3.36 |   0.59 |    0.07 |    2.15 |
| NGCC          |  84 |       13 |          15.7  |   0.83 |    0.44 |    1.42 |
| NIST-ADDSIG   |  41 |       15 |           5.82 |   2.58 |    1.44 |    4.25 |
| NIST-PQC      |  73 |       15 |          13.04 |   1.15 |    0.64 |    1.9  |

| comparison              |   rate ratio |   ci_lo |   ci_hi |
|:------------------------|-------------:|--------:|--------:|
| NGCC / NIST-ADDSIG      |         0.32 |    0.14 |    0.72 |
| NGCC / NIST-PQC         |         0.72 |    0.32 |    1.62 |
| NGCC / KpqC             |         1.39 |    0.32 |   12.71 |
| NGCC / pooled 2017-2023 |         0.58 |    0.28 |    1.13 |

78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:

| comparison         | events / schemes       |   risk ratio | Katz 95% CI   | attacker-cluster 95% CI   |   rate ratio | attacker-cluster 95% CI (rate)   |
|:-------------------|:-----------------------|-------------:|:--------------|:--------------------------|-------------:|:---------------------------------|
| NGCC / NIST-ADDSIG | 13.0/84.0 vs 15.0/41.0 |         0.42 | [0.22, 0.80]  | [0.18, 0.86]              |         0.32 | [0.11, 0.81]                     |
| NGCC / NIST-PQC    | 13.0/84.0 vs 15.0/73.0 |         0.75 | [0.38, 1.48]  | [0.31, 1.64]              |         0.72 | [0.26, 1.78]                     |

Latest first-event day within the window, by cohort: KpqC 36, NGCC 59, NIST-ADDSIG 42, NIST-PQC 57
