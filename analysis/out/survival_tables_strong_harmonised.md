# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=92, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       32 |           0.4  |   0.47 |  0.57 |  0.71 |  0.71 |  0.81 |
| hash         |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       21 |           0.2  |   0.26 |  0.26 |  0.26 |  0.33 |  0.33 |
| multivariate |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0002

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       32 |           0.4  |   0.47 |  0.57 |  0.71 |  0.71 |  0.81 |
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
| NGCC          |  84 |       35 |           0.42 |   0.42 |  0.42 |  0.42 |  0.42 |  0.42 |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       30 |           0.19 |   0.27 |  0.32 |  0.4  |  0.55 |  0.61 |

log-rank p = 0.0319

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       43 |           0.27 |   0.34 |  0.39 |  0.49 |  0.59 |  0.7  |
| SIG    | 104 |       49 |           0.34 |   0.37 |  0.44 |  0.5  |  0.63 |  0.63 |

log-rank p = 0.2650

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
group_braid                 1.990      7.316                0.895               59.827  0.063
group_code                  0.980      2.663                1.581                4.486  0.000
group_hash                 -0.224      0.800                0.215                2.975  0.739
group_isogeny               0.575      1.777                0.632                4.995  0.276
group_lattice-unstructured  0.706      2.027                0.923                4.453  0.079
group_multivariate          0.916      2.500                1.316                4.750  0.005
group_other                 1.673      5.328                2.423               11.715  0.000
group_symmetric            -0.064      0.938                0.371                2.371  0.892
type_SIG                    0.313      1.368                0.837                2.236  0.212
competition_KpqC            0.284      1.329                0.626                2.821  0.459
competition_NIST-ADDSIG     0.212      1.236                0.677                2.255  0.491
competition_NGCC            0.882      2.416                1.455                4.014  0.001
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.510  0.034
competition_NGCC                     0.542  0.462
competition_NIST-ADDSIG              3.517  0.061
group_braid                          2.397  0.122
group_code                           5.864  0.015
group_hash                           0.081  0.776
group_isogeny                        0.120  0.729
group_lattice-unstructured           1.450  0.229
group_multivariate                   7.425  0.006
group_other                          0.204  0.652
group_symmetric                      0.027  0.870
type_SIG                             1.474  0.225
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.950                1.042               76.844  0.046
group_code                      2.665                1.583                4.488  0.000
group_hash                      0.839                0.224                3.143  0.795
group_isogeny                   1.795                0.636                5.066  0.269
group_lattice-unstructured      2.070                0.941                4.554  0.071
group_multivariate              2.702                1.410                5.179  0.003
group_other                     5.576                2.495               12.464  0.000
group_symmetric                 1.042                0.409                2.655  0.931
type_SIG                        1.302                0.786                2.158  0.305
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            35 |    0.42 |                     2.86 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.414 |            0.491 |            0.615 |
|                1 |            0.132 |            0.158 |            0.436 |
|                2 |            0.03  |            0.134 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
