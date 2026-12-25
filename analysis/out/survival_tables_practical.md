# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=57, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           0    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       14 |           0.13 |   0.19 |  0.32 |  0.39 |  0.39 |  0.39 |
| hash         |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       16 |           0.17 |   0.17 |  0.17 |  0.22 |  0.22 |  0.22 |
| multivariate |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other        |  13 |        8 |           0.54 |   0.54 |  0.54 |  1    |  1    |  1    |
| symmetric    |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0001

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           0    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       14 |           0.13 |   0.19 |  0.32 |  0.39 |  0.39 |  0.39 |
| hash                 |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       10 |           0.13 |   0.13 |  0.13 |  0.19 |  0.19 |  0.19 |
| lattice-unstructured |  19 |        6 |           0.32 |   0.32 |  0.32 |  0.32 |  0.32 |  0.32 |
| multivariate         |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.54 |  1    |  1    |  1    |
| symmetric            |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0001

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        7 |           0.12 |   0.18 |  0.35 |  0.46 |  0.46 |  0.46 |
| NGCC          |  84 |       20 |           0.24 |   0.24 |  0.24 |  0.24 |  0.24 |  0.24 |
| NIST-ADDSIG   |  41 |       12 |           0.2  |   0.2  |  0.27 |  0.29 |  0.29 |  0.29 |
| NIST-PQC      |  73 |       18 |           0.14 |   0.19 |  0.21 |  0.24 |  0.38 |  0.38 |

log-rank p = 0.2413

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       24 |           0.15 |   0.19 |  0.24 |  0.27 |  0.42 |  0.42 |
| SIG    | 104 |       33 |           0.22 |   0.26 |  0.31 |  0.36 |  0.46 |  0.46 |

log-rank p = 0.1505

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
group_braid                 1.970      7.170                0.858               59.936  0.069
group_code                  0.390      1.478                0.771                2.830  0.239
group_hash                 -1.349      0.260                0.032                2.080  0.204
group_isogeny               0.844      2.325                0.801                6.750  0.121
group_lattice-unstructured  0.703      2.019                0.824                4.951  0.124
group_multivariate          0.743      2.101                0.998                4.425  0.051
group_other                 1.715      5.555                2.379               12.971  0.000
group_symmetric            -0.535      0.586                0.179                1.914  0.376
type_SIG                    0.393      1.481                0.836                2.622  0.178
competition_KpqC            0.587      1.798                0.778                4.155  0.170
competition_NIST-ADDSIG     0.111      1.117                0.549                2.274  0.760
competition_NGCC            0.703      2.020                1.090                3.747  0.026
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.572  0.010
competition_NGCC                     0.104  0.747
competition_NIST-ADDSIG              0.207  0.649
group_braid                          2.525  0.112
group_code                           4.612  0.032
group_hash                           0.069  0.793
group_isogeny                        0.078  0.780
group_lattice-unstructured           0.734  0.391
group_multivariate                   3.600  0.058
group_other                          0.519  0.471
group_symmetric                      0.097  0.755
type_SIG                             0.901  0.342
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.850                0.898               68.633  0.063
group_code                      1.518                0.792                2.910  0.208
group_hash                      0.268                0.033                2.184  0.219
group_isogeny                   2.318                0.795                6.758  0.124
group_lattice-unstructured      2.068                0.840                5.092  0.114
group_multivariate              2.419                1.132                5.169  0.023
group_other                     5.951                2.482               14.267  0.000
group_symmetric                 0.622                0.189                2.042  0.434
type_SIG                        1.396                0.775                2.515  0.266
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            20 |    0.24 |                     1.41 |
| NIST-ADDSIG   |  41 |             8 |    0.2  |                     1.1  |
| NIST-PQC      |  73 |            10 |    0.14 |                     0.72 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.274 |            0.317 |            0.445 |
|                1 |            0.059 |            0.059 |            0.236 |
|                2 |            0     |            0     |            0.187 |
|                5 |            0     |            0     |            0     |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
