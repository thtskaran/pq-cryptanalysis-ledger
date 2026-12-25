# Survival analysis: strict (human-confirmed severe events only)
(n=215 KEM/SIG candidates, events=126, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       35 |           0.3  |   0.35 |  0.41 |  0.46 |  0.54 |  0.54 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0060

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       26 |           0.28 |   0.3  |  0.38 |  0.45 |  0.54 |  0.54 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0085

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       38 |           0.21 |   0.3  |  0.36 |  0.47 |  0.74 |  0.82 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.34 |   0.42 |  0.49 |  0.59 |  0.73 |  0.87 |
| SIG    | 104 |       70 |           0.42 |   0.48 |  0.57 |  0.67 |  0.89 |  0.89 |

log-rank p = 0.0473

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
group_braid                 1.823      6.189                0.777               49.312  0.085
group_code                  0.796      2.216                1.417                3.465  0.000
group_hash                 -0.063      0.939                0.343                2.574  0.903
group_isogeny               0.202      1.224                0.493                3.039  0.663
group_lattice-unstructured  0.494      1.639                0.800                3.360  0.177
group_multivariate          0.917      2.501                1.427                4.382  0.001
group_other                 1.354      3.873                1.834                8.176  0.000
group_symmetric             0.133      1.142                0.538                2.425  0.730
type_SIG                    0.439      1.550                1.008                2.384  0.046
competition_KpqC            0.665      1.944                1.031                3.667  0.040
competition_NIST-ADDSIG     0.090      1.095                0.642                1.865  0.740
competition_NGCC            1.368      3.926                2.449                6.292  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.659  0.006
competition_NGCC                     0.984  0.321
competition_NIST-ADDSIG              4.132  0.042
group_braid                          1.431  0.232
group_code                           4.215  0.040
group_hash                           1.911  0.167
group_isogeny                        0.117  0.733
group_lattice-unstructured           0.013  0.911
group_multivariate                   2.689  0.101
group_other                          1.120  0.290
group_symmetric                      0.314  0.575
type_SIG                             0.451  0.502
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.577                0.904               63.474  0.062
group_code                      2.236                1.429                3.499  0.000
group_hash                      0.987                0.358                2.721  0.980
group_isogeny                   1.257                0.505                3.129  0.623
group_lattice-unstructured      1.731                0.842                3.559  0.136
group_multivariate              2.931                1.650                5.205  0.000
group_other                     4.330                2.013                9.315  0.000
group_symmetric                 1.310                0.610                2.813  0.488
type_SIG                        1.468                0.946                2.279  0.087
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
|                0 |            0.533 |            0.635 |            0.832 |
|                1 |            0.22  |            0.355 |            0.761 |
|                2 |            0.173 |            0.387 |            0.694 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
