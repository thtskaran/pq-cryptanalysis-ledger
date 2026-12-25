# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=93, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       33 |           0.42 |   0.49 |  0.59 |  0.72 |  0.72 |  0.82 |
| hash         |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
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
| code                 |  53 |       33 |           0.42 |   0.49 |  0.59 |  0.72 |  0.72 |  0.82 |
| hash                 |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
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
| NGCC          |  84 |       36 |           0.43 |   0.43 |  0.43 |  0.43 |  0.43 |  0.43 |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       30 |           0.19 |   0.27 |  0.32 |  0.4  |  0.55 |  0.61 |

log-rank p = 0.0207

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       43 |           0.27 |   0.34 |  0.39 |  0.49 |  0.59 |  0.7  |
| SIG    | 104 |       50 |           0.35 |   0.38 |  0.45 |  0.51 |  0.64 |  0.64 |

log-rank p = 0.2148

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
group_braid                 1.959      7.093                0.870               57.847  0.067
group_code                  1.031      2.804                1.668                4.713  0.000
group_hash                 -0.255      0.775                0.209                2.871  0.703
group_isogeny               0.564      1.757                0.625                4.936  0.285
group_lattice-unstructured  0.718      2.050                0.933                4.505  0.074
group_multivariate          0.894      2.445                1.290                4.635  0.006
group_other                 1.675      5.338                2.429               11.729  0.000
group_symmetric            -0.078      0.925                0.367                2.334  0.869
type_SIG                    0.378      1.460                0.895                2.382  0.130
competition_KpqC            0.269      1.309                0.617                2.778  0.483
competition_NIST-ADDSIG     0.185      1.203                0.660                2.190  0.546
competition_NGCC            0.913      2.493                1.505                4.128  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.480  0.034
competition_NGCC                     0.626  0.429
competition_NIST-ADDSIG              3.723  0.054
group_braid                          2.396  0.122
group_code                           6.046  0.014
group_hash                           0.074  0.786
group_isogeny                        0.119  0.730
group_lattice-unstructured           1.480  0.224
group_multivariate                   7.281  0.007
group_other                          0.187  0.665
group_symmetric                      0.033  0.855
type_SIG                             1.255  0.263
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.667                1.013               74.183  0.049
group_code                      2.814                1.674                4.731  0.000
group_hash                      0.810                0.217                3.019  0.753
group_isogeny                   1.776                0.630                5.007  0.278
group_lattice-unstructured      2.097                0.952                4.616  0.066
group_multivariate              2.634                1.378                5.034  0.003
group_other                     5.556                2.489               12.402  0.000
group_symmetric                 1.027                0.404                2.609  0.955
type_SIG                        1.399                0.846                2.314  0.191
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            36 |    0.43 |                     2.98 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.418 |            0.495 |            0.617 |
|                1 |            0.132 |            0.158 |            0.436 |
|                2 |            0.03  |            0.134 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
