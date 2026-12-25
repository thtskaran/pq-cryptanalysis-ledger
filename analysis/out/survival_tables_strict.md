# Survival analysis: strict (human-confirmed severe events only)
(n=215 KEM/SIG candidates, events=127, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       36 |           0.3  |   0.35 |  0.41 |  0.51 |  0.58 |  0.58 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0089

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       27 |           0.28 |   0.3  |  0.38 |  0.5  |  0.58 |  0.58 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0131

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.34 |   0.42 |  0.49 |  0.59 |  0.73 |  0.87 |
| SIG    | 104 |       71 |           0.42 |   0.48 |  0.57 |  0.69 |  0.9  |  0.9  |

log-rank p = 0.0379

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
| NIST-ADDSIG   |           365 |  41 |       20 |           23.9 |                     0.84 |
| NIST-PQC      |            90 |  73 |       15 |           14.9 |                     1    |
| NIST-PQC      |           180 |  73 |       22 |           28.2 |                     0.78 |
| NIST-PQC      |           365 |  73 |       26 |           52.6 |                     0.49 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 1.762      5.827                0.734               46.235  0.095
group_code                  0.768      2.155                1.381                3.361  0.001
group_hash                 -0.111      0.895                0.328                2.447  0.829
group_isogeny               0.167      1.181                0.477                2.927  0.719
group_lattice-unstructured  0.475      1.607                0.786                3.288  0.194
group_multivariate          0.861      2.365                1.353                4.134  0.003
group_other                 1.322      3.752                1.781                7.907  0.001
group_symmetric             0.091      1.095                0.517                2.320  0.813
type_SIG                    0.475      1.609                1.049                2.468  0.029
competition_KpqC            0.631      1.879                0.998                3.539  0.051
competition_NIST-ADDSIG     0.051      1.052                0.619                1.789  0.852
competition_NGCC            1.349      3.853                2.407                6.169  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.855  0.009
competition_NGCC                     0.827  0.363
competition_NIST-ADDSIG              4.717  0.030
group_braid                          1.252  0.263
group_code                           3.689  0.055
group_hash                           1.562  0.211
group_isogeny                        0.074  0.785
group_lattice-unstructured           0.035  0.852
group_multivariate                   1.933  0.164
group_other                          1.317  0.251
group_symmetric                      0.185  0.667
type_SIG                             0.198  0.656
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.177                0.860               59.905  0.069
group_code                      2.178                1.395                3.400  0.001
group_hash                      0.936                0.341                2.572  0.898
group_isogeny                   1.213                0.488                3.015  0.677
group_lattice-unstructured      1.695                0.826                3.478  0.150
group_multivariate              2.751                1.553                4.874  0.001
group_other                     4.186                1.950                8.985  0.000
group_symmetric                 1.259                0.588                2.696  0.553
type_SIG                        1.527                0.986                2.365  0.058
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            50 |    0.6  |                     5.37 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.533 |            0.648 |            0.839 |
|                1 |            0.246 |            0.378 |            0.77  |
|                2 |            0.175 |            0.389 |            0.695 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
