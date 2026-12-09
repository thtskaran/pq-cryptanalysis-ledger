# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=60, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           0    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       16 |           0.17 |   0.23 |  0.35 |  0.41 |  0.41 |  0.41 |
| hash         |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       16 |           0.18 |   0.18 |  0.18 |  0.18 |  0.18 |  0.18 |
| multivariate |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.62 |  1    |  1    |  1    |
| symmetric    |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0000

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           0    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       16 |           0.17 |   0.23 |  0.35 |  0.41 |  0.41 |  0.41 |
| hash                 |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       10 |           0.15 |   0.15 |  0.15 |  0.15 |  0.15 |  0.15 |
| lattice-unstructured |  19 |        6 |           0.32 |   0.32 |  0.32 |  0.32 |  0.32 |  0.32 |
| multivariate         |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.62 |  1    |  1    |  1    |
| symmetric            |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0000

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        7 |           0.12 |   0.18 |  0.35 |  0.46 |  0.46 |  0.46 |
| NGCC          |  84 |       24 |           0.29 |   0.29 |  0.29 |  0.29 |  0.29 |  0.29 |
| NIST-ADDSIG   |  41 |       12 |           0.2  |   0.2  |  0.27 |  0.29 |  0.29 |  0.29 |
| NIST-PQC      |  73 |       17 |           0.14 |   0.19 |  0.21 |  0.21 |  0.35 |  0.35 |

log-rank p = 0.0554

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       24 |           0.15 |   0.19 |  0.24 |  0.27 |  0.42 |  0.42 |
| SIG    | 104 |       36 |           0.26 |   0.3  |  0.35 |  0.36 |  0.47 |  0.47 |

log-rank p = 0.0588

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            3.9 |                     0.52 |
| KpqC          |           180 |  17 |        3 |            7.4 |                     0.41 |
| KpqC          |           365 |  17 |        6 |           13.6 |                     0.44 |
| NGCC          |            90 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           180 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           365 |  84 |      nan |          nan   |                   nan    |
| NIST-ADDSIG   |            90 |  41 |        8 |            8.3 |                     0.96 |
| NIST-ADDSIG   |           180 |  41 |        8 |           16.5 |                     0.49 |
| NIST-ADDSIG   |           365 |  41 |       11 |           31.9 |                     0.34 |
| NIST-PQC      |            90 |  73 |       10 |           16   |                     0.62 |
| NIST-PQC      |           180 |  73 |       14 |           31   |                     0.45 |
| NIST-PQC      |           365 |  73 |       15 |           59.9 |                     0.25 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 1.909      6.749                0.813               56.037  0.077
group_code                  0.539      1.714                0.911                3.227  0.095
group_hash                 -1.437      0.238                0.031                1.835  0.168
group_isogeny               0.792      2.208                0.763                6.386  0.144
group_lattice-unstructured  0.718      2.050                0.837                5.018  0.116
group_multivariate          0.698      2.010                0.963                4.199  0.063
group_other                 1.881      6.560                2.897               14.855  0.000
group_symmetric            -0.550      0.577                0.178                1.872  0.360
type_SIG                    0.583      1.791                1.025                3.127  0.041
competition_KpqC            0.588      1.800                0.778                4.165  0.170
competition_NIST-ADDSIG     0.065      1.068                0.528                2.160  0.856
competition_NGCC            0.920      2.509                1.374                4.581  0.003
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     8.108  0.004
competition_NGCC                     0.399  0.528
competition_NIST-ADDSIG              0.075  0.784
group_braid                          3.161  0.075
group_code                           6.367  0.012
group_hash                           0.106  0.745
group_isogeny                        0.192  0.662
group_lattice-unstructured           0.992  0.319
group_multivariate                   5.397  0.020
group_other                          0.039  0.843
group_symmetric                      0.054  0.817
type_SIG                             1.160  0.281
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.427                0.856               64.474  0.069
group_code                      1.751                0.930                3.297  0.083
group_hash                      0.247                0.031                1.939  0.183
group_isogeny                   2.222                0.765                6.457  0.142
group_lattice-unstructured      2.117                0.860                5.210  0.103
group_multivariate              2.334                1.101                4.945  0.027
group_other                     6.804                2.936               15.764  0.000
group_symmetric                 0.609                0.187                1.988  0.411
type_SIG                        1.678                0.946                2.976  0.077
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            24 |    0.29 |                     1.79 |
| NIST-ADDSIG   |  41 |             8 |    0.2  |                     1.1  |
| NIST-PQC      |  73 |            10 |    0.14 |                     0.72 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.291 |            0.318 |            0.446 |
|                1 |            0.038 |            0.038 |            0.218 |
|                2 |            0     |            0     |            0.187 |
|                5 |            0     |            0     |            0     |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
