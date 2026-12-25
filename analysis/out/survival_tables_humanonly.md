# Survival analysis: HUMAN-FOUND severe events only (AI-found events removed)
(n=215 KEM/SIG candidates, events=87, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice      |  87 |       16 |           0.11 |   0.18 |  0.23 |  0.26 |  0.26 |  0.26 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric    |  17 |        6 |           0.24 |   0.24 |  0.39 |  0.39 |  0.39 |  0.39 |

log-rank p = 0.0000

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice-structured   |  68 |       10 |           0.09 |   0.12 |  0.18 |  0.22 |  0.22 |  0.22 |
| lattice-unstructured |  19 |        6 |           0.21 |   0.39 |  0.39 |  0.39 |  0.39 |  0.39 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric            |  17 |        6 |           0.24 |   0.24 |  0.39 |  0.39 |  0.39 |  0.39 |

log-rank p = 0.0000

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       16 |           0.19 |   0.19 |  0.19 |  0.19 |  0.19 |  0.19 |
| NIST-ADDSIG   |  41 |       22 |           0.37 |   0.39 |  0.46 |  0.56 |  0.61 |  0.61 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.2612

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       39 |           0.19 |   0.29 |  0.38 |  0.49 |  0.67 |  0.84 |
| SIG    | 104 |       48 |           0.26 |   0.33 |  0.43 |  0.55 |  0.69 |  0.69 |

log-rank p = 0.2216

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            3.9 |                     0.52 |
| KpqC          |           180 |  17 |        5 |            7.2 |                     0.69 |
| KpqC          |           365 |  17 |       10 |           11.5 |                     0.87 |
| NGCC          |            90 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           180 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           365 |  84 |      nan |          nan   |                   nan    |
| NIST-ADDSIG   |            90 |  41 |       15 |            6.7 |                     2.25 |
| NIST-ADDSIG   |           180 |  41 |       16 |           13   |                     1.24 |
| NIST-ADDSIG   |           365 |  41 |       19 |           24.2 |                     0.78 |
| NIST-PQC      |            90 |  73 |       15 |           14.9 |                     1    |
| NIST-PQC      |           180 |  73 |       22 |           28.2 |                     0.78 |
| NIST-PQC      |           365 |  73 |       26 |           52.6 |                     0.49 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 2.383     10.840                1.288               91.237  0.028
group_code                  1.035      2.815                1.624                4.880  0.000
group_hash                  0.621      1.861                0.562                6.158  0.309
group_isogeny              -0.021      0.979                0.262                3.665  0.975
group_lattice-unstructured  0.590      1.804                0.751                4.335  0.187
group_multivariate          1.364      3.910                2.063                7.409  0.000
group_other                 1.600      4.955                2.159               11.370  0.000
group_symmetric             0.278      1.320                0.532                3.274  0.549
type_SIG                    0.068      1.070                0.633                1.809  0.799
competition_KpqC            0.771      2.163                1.119                4.180  0.022
competition_NIST-ADDSIG     0.238      1.269                0.710                2.269  0.421
competition_NGCC            0.114      1.120                0.626                2.005  0.702
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     5.621  0.018
competition_NGCC                     0.345  0.557
competition_NIST-ADDSIG              5.099  0.024
group_braid                          1.238  0.266
group_code                           4.336  0.037
group_hash                           1.995  0.158
group_isogeny                        0.314  0.575
group_lattice-unstructured           0.044  0.833
group_multivariate                   6.470  0.011
group_other                          0.787  0.375
group_symmetric                      0.523  0.470
type_SIG                             0.945  0.331
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                    11.996                1.368              105.175  0.025
group_code                      2.767                1.598                4.791  0.000
group_hash                      1.952                0.586                6.501  0.276
group_isogeny                   0.963                0.258                3.600  0.956
group_lattice-unstructured      1.841                0.764                4.435  0.174
group_multivariate              4.429                2.305                8.510  0.000
group_other                     5.590                2.387               13.094  0.000
group_symmetric                 1.540                0.613                3.871  0.358
type_SIG                        0.996                0.583                1.700  0.987
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            16 |    0.19 |                     1.03 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.405 |            0.522 |            0.709 |
|                1 |            0.197 |            0.33  |            0.634 |
|                2 |            0.165 |            0.217 |            0.544 |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
