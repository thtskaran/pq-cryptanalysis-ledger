# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=92, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash         |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       22 |           0.2  |   0.26 |  0.26 |  0.3  |  0.37 |  0.37 |
| multivariate |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0004

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash                 |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       14 |           0.16 |   0.19 |  0.19 |  0.24 |  0.33 |  0.33 |
| lattice-unstructured |  19 |        8 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0003

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        8 |           0.12 |   0.24 |  0.41 |  0.53 |  0.53 |  0.53 |
| NGCC          |  84 |       34 |           0.4  |   0.4  |  0.4  |  0.4  |  0.4  |  0.4  |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       31 |           0.19 |   0.27 |  0.32 |  0.43 |  0.57 |  0.63 |

log-rank p = 0.0546

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       43 |           0.27 |   0.34 |  0.39 |  0.49 |  0.59 |  0.7  |
| SIG    | 104 |       49 |           0.33 |   0.37 |  0.43 |  0.52 |  0.65 |  0.65 |

log-rank p = 0.2773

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
group_braid                 1.946      7.002                0.859               57.097  0.069
group_code                  0.892      2.441                1.452                4.103  0.001
group_hash                 -0.246      0.782                0.211                2.901  0.713
group_isogeny               0.538      1.713                0.611                4.801  0.306
group_lattice-unstructured  0.669      1.953                0.892                4.275  0.094
group_multivariate          0.873      2.393                1.262                4.537  0.007
group_other                 1.632      5.116                2.333               11.220  0.000
group_symmetric            -0.106      0.899                0.356                2.270  0.823
type_SIG                    0.294      1.342                0.822                2.191  0.240
competition_KpqC            0.256      1.292                0.610                2.738  0.503
competition_NIST-ADDSIG     0.189      1.208                0.663                2.202  0.538
competition_NGCC            0.830      2.294                1.379                3.816  0.001
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     3.852  0.050
competition_NGCC                     0.369  0.543
competition_NIST-ADDSIG              4.080  0.043
group_braid                          2.051  0.152
group_code                           4.888  0.027
group_hash                           0.026  0.871
group_isogeny                        0.055  0.814
group_lattice-unstructured           1.161  0.281
group_multivariate                   5.906  0.015
group_other                          0.362  0.547
group_symmetric                      0.092  0.761
type_SIG                             1.024  0.312
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.630                1.007               73.938  0.049
group_code                      2.444                1.455                4.107  0.001
group_hash                      0.817                0.219                3.049  0.764
group_isogeny                   1.729                0.615                4.862  0.299
group_lattice-unstructured      1.992                0.909                4.368  0.085
group_multivariate              2.579                1.348                4.933  0.004
group_other                     5.380                2.412               12.000  0.000
group_symmetric                 1.011                0.398                2.571  0.981
type_SIG                        1.279                0.773                2.117  0.339
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            34 |    0.4  |                     2.73 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.41  |            0.502 |            0.623 |
|                1 |            0.156 |            0.182 |            0.452 |
|                2 |            0.031 |            0.135 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
