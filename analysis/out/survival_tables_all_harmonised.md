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
| lattice      |  87 |       32 |           0.26 |   0.32 |  0.36 |  0.43 |  0.55 |  0.55 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0038

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       23 |           0.24 |   0.26 |  0.32 |  0.4  |  0.55 |  0.55 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0049

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       44 |           0.52 |   0.52 |  0.52 |  0.52 |  0.52 |  0.52 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.46 |  0.56 |  0.84 |  0.84 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0002

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       52 |           0.31 |   0.39 |  0.47 |  0.57 |  0.72 |  0.86 |
| SIG    | 104 |       68 |           0.4  |   0.46 |  0.54 |  0.66 |  0.88 |  0.88 |

log-rank p = 0.0327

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
group_braid                 1.753      5.773                0.726               45.920  0.098
group_code                  0.879      2.409                1.515                3.829  0.000
group_hash                  0.023      1.023                0.371                2.823  0.965
group_isogeny               0.300      1.350                0.541                3.373  0.520
group_lattice-unstructured  0.519      1.680                0.813                3.474  0.161
group_multivariate          0.777      2.175                1.225                3.864  0.008
group_other                 1.390      4.013                1.887                8.534  0.000
group_symmetric             0.152      1.164                0.545                2.487  0.695
type_SIG                    0.494      1.639                1.053                2.553  0.029
competition_KpqC            0.470      1.601                0.837                3.059  0.155
competition_NIST-ADDSIG     0.077      1.080                0.630                1.850  0.780
competition_NGCC            1.126      3.084                1.915                4.964  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.923  0.026
competition_NGCC                     0.302  0.583
competition_NIST-ADDSIG              3.861  0.049
group_braid                          1.432  0.232
group_code                           5.425  0.020
group_hash                           1.948  0.163
group_isogeny                        0.345  0.557
group_lattice-unstructured           0.554  0.457
group_multivariate                   4.454  0.035
group_other                          0.781  0.377
group_symmetric                      0.566  0.452
type_SIG                             0.374  0.541
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.045                0.843               58.865  0.071
group_code                      2.385                1.502                3.789  0.000
group_hash                      1.067                0.384                2.962  0.901
group_isogeny                   1.319                0.526                3.307  0.554
group_lattice-unstructured      1.725                0.833                3.572  0.142
group_multivariate              2.349                1.307                4.223  0.004
group_other                     4.225                1.958                9.116  0.000
group_symmetric                 1.254                0.580                2.710  0.565
type_SIG                        1.576                1.001                2.480  0.049
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            44 |    0.52 |                     4.29 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.505 |            0.615 |            0.831 |
|                1 |            0.223 |            0.354 |            0.772 |
|                2 |            0.168 |            0.413 |            0.706 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
