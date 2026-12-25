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
| lattice      |  87 |       16 |           0.18 |   0.18 |  0.18 |  0.18 |  0.18 |  0.18 |
| multivariate |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other        |  13 |        8 |           0.54 |   0.54 |  0.54 |  1    |  1    |  1    |
| symmetric    |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0002

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           0    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       14 |           0.13 |   0.19 |  0.32 |  0.39 |  0.39 |  0.39 |
| hash                 |   8 |        0 |           0    |   0    |  0    |  0    |  0    |  0    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       10 |           0.15 |   0.15 |  0.15 |  0.15 |  0.15 |  0.15 |
| lattice-unstructured |  19 |        6 |           0.32 |   0.32 |  0.32 |  0.32 |  0.32 |  0.32 |
| multivariate         |  28 |       12 |           0.21 |   0.3  |  0.43 |  0.43 |  0.72 |  0.72 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.54 |  1    |  1    |  1    |
| symmetric            |  17 |        2 |           0.12 |   0.12 |  0.12 |  0.12 |  0.12 |  0.12 |

log-rank p = 0.0002

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        7 |           0.12 |   0.18 |  0.35 |  0.46 |  0.46 |  0.46 |
| NGCC          |  84 |       21 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| NIST-ADDSIG   |  41 |       12 |           0.2  |   0.2  |  0.27 |  0.29 |  0.29 |  0.29 |
| NIST-PQC      |  73 |       17 |           0.14 |   0.19 |  0.21 |  0.21 |  0.35 |  0.35 |

log-rank p = 0.1547

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       24 |           0.15 |   0.19 |  0.24 |  0.27 |  0.42 |  0.42 |
| SIG    | 104 |       33 |           0.23 |   0.27 |  0.32 |  0.34 |  0.45 |  0.45 |

log-rank p = 0.1408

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
group_braid                 1.982      7.255                0.867               60.722  0.068
group_code                  0.385      1.469                0.768                2.813  0.245
group_hash                 -1.359      0.257                0.032                2.049  0.200
group_isogeny               0.839      2.315                0.797                6.722  0.123
group_lattice-unstructured  0.690      1.994                0.814                4.881  0.131
group_multivariate          0.755      2.128                1.010                4.482  0.047
group_other                 1.706      5.506                2.361               12.839  0.000
group_symmetric            -0.521      0.594                0.182                1.943  0.389
type_SIG                    0.390      1.477                0.835                2.614  0.181
competition_KpqC            0.621      1.861                0.802                4.318  0.148
competition_NIST-ADDSIG     0.150      1.162                0.569                2.373  0.681
competition_NGCC            0.768      2.156                1.166                3.988  0.014
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.994  0.005
competition_NGCC                     0.240  0.624
competition_NIST-ADDSIG              0.037  0.847
group_braid                          3.103  0.078
group_code                           5.784  0.016
group_hash                           0.103  0.749
group_isogeny                        0.163  0.687
group_lattice-unstructured           0.999  0.317
group_multivariate                   5.159  0.023
group_other                          0.334  0.564
group_symmetric                      0.033  0.855
type_SIG                             1.572  0.210
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.863                0.899               68.750  0.062
group_code                      1.513                0.790                2.898  0.212
group_hash                      0.267                0.033                2.167  0.216
group_isogeny                   2.319                0.795                6.767  0.124
group_lattice-unstructured      2.050                0.833                5.044  0.118
group_multivariate              2.462                1.151                5.265  0.020
group_other                     5.892                2.461               14.107  0.000
group_symmetric                 0.624                0.190                2.050  0.437
type_SIG                        1.392                0.773                2.506  0.270
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            21 |    0.25 |                     1.5  |
| NIST-ADDSIG   |  41 |             8 |    0.2  |                     1.1  |
| NIST-PQC      |  73 |            10 |    0.14 |                     0.72 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.278 |            0.306 |            0.436 |
|                1 |            0.038 |            0.038 |            0.218 |
|                2 |            0     |            0     |            0.187 |
|                5 |            0     |            0     |            0     |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
