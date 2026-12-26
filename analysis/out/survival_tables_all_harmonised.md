# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=120, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       32 |           0.28 |   0.33 |  0.37 |  0.42 |  0.55 |  0.55 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0043

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       23 |           0.25 |   0.28 |  0.33 |  0.38 |  0.54 |  0.54 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0055

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.18 |   0.35 |  0.65 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       44 |           0.52 |   0.52 |  0.52 |  0.52 |  0.52 |  0.52 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.46 |  0.56 |  0.84 |  0.84 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0003

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       52 |           0.31 |   0.39 |  0.47 |  0.57 |  0.72 |  0.86 |
| SIG    | 104 |       68 |           0.41 |   0.47 |  0.55 |  0.66 |  0.88 |  0.88 |

log-rank p = 0.0286

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        3 |            3.7 |                     0.82 |
| KpqC          |           180 |  17 |        6 |            6.8 |                     0.88 |
| KpqC          |           365 |  17 |       11 |           10.6 |                     1.04 |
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
group_braid                 1.712      5.540                0.699               43.939  0.105
group_code                  0.870      2.386                1.502                3.792  0.000
group_hash                  0.010      1.010                0.366                2.785  0.985
group_isogeny               0.292      1.339                0.536                3.343  0.532
group_lattice-unstructured  0.515      1.674                0.810                3.459  0.164
group_multivariate          0.763      2.144                1.207                3.808  0.009
group_other                 1.382      3.984                1.874                8.472  0.000
group_symmetric             0.138      1.148                0.538                2.450  0.722
type_SIG                    0.505      1.656                1.064                2.578  0.025
competition_KpqC            0.490      1.632                0.855                3.115  0.138
competition_NIST-ADDSIG     0.075      1.078                0.630                1.846  0.784
competition_NGCC            1.104      3.018                1.879                4.846  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.230  0.040
competition_NGCC                     0.212  0.645
competition_NIST-ADDSIG              3.771  0.052
group_braid                          1.473  0.225
group_code                           5.697  0.017
group_hash                           2.089  0.148
group_isogeny                        0.390  0.532
group_lattice-unstructured           0.604  0.437
group_multivariate                   4.747  0.029
group_other                          0.704  0.402
group_symmetric                      0.635  0.426
type_SIG                             0.463  0.496
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.819                0.818               56.859  0.076
group_code                      2.324                1.465                3.687  0.000
group_hash                      1.038                0.375                2.878  0.942
group_isogeny                   1.300                0.518                3.261  0.576
group_lattice-unstructured      1.702                0.823                3.519  0.151
group_multivariate              2.270                1.265                4.074  0.006
group_other                     4.130                1.916                8.901  0.000
group_symmetric                 1.209                0.561                2.607  0.628
type_SIG                        1.607                1.023                2.525  0.040
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.93 |
| NGCC          |  84 |            44 |    0.52 |                     4.29 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.51  |            0.614 |            0.83  |
|                1 |            0.211 |            0.344 |            0.768 |
|                2 |            0.168 |            0.413 |            0.706 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
