# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=83, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       25 |           0.26 |   0.36 |  0.48 |  0.65 |  0.65 |  0.77 |
| hash         |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       21 |           0.2  |   0.26 |  0.26 |  0.26 |  0.33 |  0.33 |
| multivariate |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0001

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       25 |           0.26 |   0.36 |  0.48 |  0.65 |  0.65 |  0.77 |
| hash                 |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       13 |           0.16 |   0.19 |  0.19 |  0.19 |  0.28 |  0.28 |
| lattice-unstructured |  19 |        8 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0001

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        8 |           0.12 |   0.24 |  0.41 |  0.53 |  0.53 |  0.53 |
| NGCC          |  84 |       26 |           0.31 |   0.31 |  0.31 |  0.31 |  0.31 |  0.31 |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       30 |           0.19 |   0.27 |  0.32 |  0.4  |  0.55 |  0.61 |

log-rank p = 0.4006

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       35 |           0.2  |   0.28 |  0.33 |  0.44 |  0.55 |  0.67 |
| SIG    | 104 |       48 |           0.33 |   0.37 |  0.43 |  0.49 |  0.63 |  0.63 |

log-rank p = 0.0632

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            3.9 |                     0.52 |
| KpqC          |           180 |  17 |        4 |            7.3 |                     0.54 |
| KpqC          |           365 |  17 |        7 |           13   |                     0.54 |
| NGCC          |            90 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           180 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           365 |  84 |      nan |          nan   |                   nan    |
| NIST-ADDSIG   |            90 |  41 |       14 |            6.9 |                     2.03 |
| NIST-ADDSIG   |           180 |  41 |       14 |           13.5 |                     1.03 |
| NIST-ADDSIG   |           365 |  41 |       16 |           26.4 |                     0.61 |
| NIST-PQC      |            90 |  73 |       14 |           15.1 |                     0.93 |
| NIST-PQC      |           180 |  73 |       20 |           28.7 |                     0.7  |
| NIST-PQC      |           365 |  73 |       23 |           54.4 |                     0.42 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 1.741      5.705                0.707               46.042  0.102
group_code                  0.783      2.188                1.256                3.813  0.006
group_hash                 -1.582      0.206                0.028                1.496  0.118
group_isogeny               0.575      1.776                0.630                5.012  0.278
group_lattice-unstructured  0.773      2.166                0.976                4.809  0.057
group_multivariate          0.847      2.333                1.224                4.448  0.010
group_other                 1.619      5.049                2.289               11.134  0.000
group_symmetric            -0.123      0.884                0.350                2.237  0.795
type_SIG                    0.488      1.629                0.979                2.713  0.060
competition_KpqC            0.257      1.293                0.607                2.758  0.506
competition_NIST-ADDSIG     0.130      1.138                0.623                2.081  0.673
competition_NGCC            0.589      1.802                1.053                3.084  0.032
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.451  0.035
competition_NGCC                     0.007  0.935
competition_NIST-ADDSIG              3.433  0.064
group_braid                          2.079  0.149
group_code                           4.899  0.027
group_hash                           0.090  0.764
group_isogeny                        0.204  0.651
group_lattice-unstructured           1.913  0.167
group_multivariate                   7.173  0.007
group_other                          0.144  0.704
group_symmetric                      0.030  0.862
type_SIG                             1.167  0.280
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.322                0.862               62.234  0.068
group_code                      2.159                1.239                3.762  0.007
group_hash                      0.212                0.029                1.565  0.128
group_isogeny                   1.749                0.618                4.953  0.293
group_lattice-unstructured      2.189                0.984                4.868  0.055
group_multivariate              2.533                1.315                4.882  0.005
group_other                     5.093                2.277               11.392  0.000
group_symmetric                 0.984                0.386                2.508  0.973
type_SIG                        1.532                0.907                2.587  0.110
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            26 |    0.31 |                     1.99 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.379 |            0.461 |            0.592 |
|                1 |            0.132 |            0.158 |            0.436 |
|                2 |            0.03  |            0.134 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
