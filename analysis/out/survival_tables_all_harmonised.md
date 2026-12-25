# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=119, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       31 |           0.26 |   0.32 |  0.36 |  0.38 |  0.52 |  0.52 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0024

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       22 |           0.24 |   0.26 |  0.32 |  0.35 |  0.51 |  0.51 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0030

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       44 |           0.52 |   0.52 |  0.52 |  0.52 |  0.52 |  0.52 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.46 |  0.56 |  0.84 |  0.84 |
| NIST-PQC      |  73 |       38 |           0.21 |   0.3  |  0.36 |  0.47 |  0.74 |  0.82 |

log-rank p = 0.0002

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       52 |           0.31 |   0.39 |  0.47 |  0.57 |  0.72 |  0.86 |
| SIG    | 104 |       67 |           0.4  |   0.46 |  0.54 |  0.64 |  0.87 |  0.87 |

log-rank p = 0.0409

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
group_braid                 1.816      6.150                0.770               49.127  0.087
group_code                  0.909      2.482                1.557                3.957  0.000
group_hash                  0.073      1.076                0.389                2.979  0.888
group_isogeny               0.338      1.402                0.560                3.509  0.471
group_lattice-unstructured  0.540      1.717                0.829                3.556  0.146
group_multivariate          0.834      2.301                1.292                4.100  0.005
group_other                 1.423      4.149                1.947                8.842  0.000
group_symmetric             0.195      1.215                0.567                2.603  0.616
type_SIG                    0.457      1.579                1.011                2.465  0.045
competition_KpqC            0.510      1.665                0.870                3.187  0.124
competition_NIST-ADDSIG     0.118      1.126                0.655                1.933  0.668
competition_NGCC            1.145      3.142                1.949                5.064  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     5.694  0.017
competition_NGCC                     0.390  0.532
competition_NIST-ADDSIG              3.353  0.067
group_braid                          1.632  0.201
group_code                           6.097  0.014
group_hash                           2.356  0.125
group_isogeny                        0.434  0.510
group_lattice-unstructured           0.694  0.405
group_multivariate                   5.541  0.019
group_other                          0.618  0.432
group_symmetric                      0.786  0.375
type_SIG                             0.683  0.409
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.461                0.889               62.580  0.064
group_code                      2.455                1.541                3.911  0.000
group_hash                      1.131                0.406                3.152  0.814
group_isogeny                   1.371                0.546                3.445  0.502
group_lattice-unstructured      1.764                0.850                3.659  0.128
group_multivariate              2.506                1.390                4.517  0.002
group_other                     4.377                2.024                9.469  0.000
group_symmetric                 1.307                0.603                2.834  0.498
type_SIG                        1.510                0.957                2.382  0.076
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
|                0 |            0.505 |            0.603 |            0.824 |
|                1 |            0.197 |            0.33  |            0.763 |
|                2 |            0.165 |            0.411 |            0.705 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
