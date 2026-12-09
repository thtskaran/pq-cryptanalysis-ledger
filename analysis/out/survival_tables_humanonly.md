# Survival analysis: HUMAN-FOUND severe events only (AI-found events removed)
(n=215 KEM/SIG candidates, events=84, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       26 |           0.21 |   0.34 |  0.47 |  0.71 |  0.89 |  1    |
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
| code                 |  53 |       26 |           0.21 |   0.34 |  0.47 |  0.71 |  0.89 |  1    |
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
| NGCC          |  84 |       13 |           0.15 |   0.15 |  0.15 |  0.15 |  0.15 |  0.15 |
| NIST-ADDSIG   |  41 |       22 |           0.37 |   0.39 |  0.46 |  0.56 |  0.61 |  0.61 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.1337

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       36 |           0.16 |   0.27 |  0.36 |  0.48 |  0.66 |  0.83 |
| SIG    | 104 |       48 |           0.26 |   0.33 |  0.43 |  0.55 |  0.69 |  0.69 |

log-rank p = 0.1226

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
group_braid                 2.272      9.702                1.160               81.137  0.036
group_code                  0.949      2.582                1.469                4.538  0.001
group_hash                  0.619      1.856                0.561                6.148  0.311
group_isogeny              -0.012      0.988                0.264                3.702  0.985
group_lattice-unstructured  0.617      1.853                0.768                4.470  0.170
group_multivariate          1.338      3.810                2.009                7.227  0.000
group_other                 1.589      4.898                2.131               11.260  0.000
group_symmetric             0.261      1.298                0.523                3.222  0.574
type_SIG                    0.125      1.133                0.666                1.929  0.644
competition_KpqC            0.777      2.176                1.123                4.217  0.021
competition_NIST-ADDSIG     0.209      1.232                0.689                2.202  0.481
competition_NGCC           -0.049      0.952                0.519                1.748  0.874
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     5.528  0.019
competition_NGCC                     0.056  0.812
competition_NIST-ADDSIG              4.766  0.029
group_braid                          1.279  0.258
group_code                           4.530  0.033
group_hash                           2.000  0.157
group_isogeny                        0.333  0.564
group_lattice-unstructured           0.063  0.802
group_multivariate                   6.632  0.010
group_other                          0.689  0.407
group_symmetric                      0.587  0.444
type_SIG                             1.058  0.304
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                    11.169                1.279               97.578  0.029
group_code                      2.529                1.440                4.442  0.001
group_hash                      1.945                0.583                6.491  0.279
group_isogeny                   0.969                0.259                3.626  0.962
group_lattice-unstructured      1.891                0.782                4.574  0.158
group_multivariate              4.296                2.230                8.273  0.000
group_other                     5.529                2.354               12.987  0.000
group_symmetric                 1.515                0.602                3.813  0.378
type_SIG                        1.055                0.613                1.816  0.848
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            13 |    0.15 |                     0.83 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.394 |            0.514 |            0.704 |
|                1 |            0.197 |            0.33  |            0.634 |
|                2 |            0.165 |            0.217 |            0.544 |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
