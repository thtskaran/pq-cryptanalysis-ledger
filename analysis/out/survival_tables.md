# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=131, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       39 |           0.33 |   0.39 |  0.44 |  0.49 |  0.62 |  0.62 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0169

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       30 |           0.32 |   0.35 |  0.42 |  0.48 |  0.63 |  0.63 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0268

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.64 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.58 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       38 |           0.21 |   0.3  |  0.36 |  0.47 |  0.74 |  0.82 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.37 |   0.45 |  0.52 |  0.61 |  0.74 |  0.87 |
| SIG    | 104 |       72 |           0.43 |   0.49 |  0.58 |  0.68 |  0.91 |  0.91 |

log-rank p = 0.0614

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
group_braid                 1.727      5.626                0.712               44.474  0.102
group_code                  0.742      2.100                1.357                3.249  0.001
group_hash                 -0.206      0.814                0.300                2.208  0.686
group_isogeny               0.065      1.067                0.434                2.627  0.887
group_lattice-unstructured  0.369      1.447                0.712                2.938  0.307
group_multivariate          0.802      2.230                1.286                3.866  0.004
group_other                 1.251      3.495                1.670                7.317  0.001
group_symmetric             0.016      1.016                0.482                2.139  0.967
type_SIG                    0.449      1.567                1.025                2.395  0.038
competition_KpqC            0.643      1.901                1.009                3.581  0.047
competition_NIST-ADDSIG     0.142      1.153                0.680                1.954  0.598
competition_NGCC            1.487      4.425                2.777                7.051  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.698  0.006
competition_NGCC                     1.058  0.304
competition_NIST-ADDSIG              3.106  0.078
group_braid                          1.413  0.235
group_code                           3.902  0.048
group_hash                           1.613  0.204
group_isogeny                        0.158  0.691
group_lattice-unstructured           0.000  0.993
group_multivariate                   2.313  0.128
group_other                          1.205  0.272
group_symmetric                      0.061  0.805
type_SIG                             0.243  0.622
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.913                0.832               57.471  0.074
group_code                      2.131                1.374                3.304  0.001
group_hash                      0.859                0.314                2.344  0.766
group_isogeny                   1.094                0.443                2.701  0.845
group_lattice-unstructured      1.514                0.743                3.084  0.253
group_multivariate              2.546                1.449                4.473  0.001
group_other                     3.813                1.791                8.120  0.001
group_symmetric                 1.136                0.533                2.419  0.742
type_SIG                        1.492                0.965                2.305  0.072
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            54 |    0.64 |                     6.28 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.547 |            0.646 |            0.849 |
|                1 |            0.22  |            0.355 |            0.778 |
|                2 |            0.173 |            0.431 |            0.716 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
