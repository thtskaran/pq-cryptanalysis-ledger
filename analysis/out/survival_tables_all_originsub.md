# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=131, time origin = submission deadline, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       39 |           0.24 |   0.37 |  0.43 |  0.48 |  0.61 |  0.61 |
| multivariate |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0006

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       30 |           0.22 |   0.35 |  0.42 |  0.49 |  0.63 |  0.63 |
| lattice-unstructured |  19 |        9 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0011

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.36 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.53 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       38 |           0.21 |   0.29 |  0.34 |  0.47 |  0.77 |  0.85 |

log-rank p = 0.0001

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.23 |   0.43 |  0.51 |  0.6  |  0.79 |  0.9  |
| SIG    | 104 |       72 |           0.35 |   0.48 |  0.56 |  0.66 |  0.91 |  0.91 |

log-rank p = 0.0783

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            4   |                     0.5  |
| KpqC          |           180 |  17 |        5 |            7.5 |                     0.66 |
| KpqC          |           365 |  17 |       10 |           12.3 |                     0.81 |
| NGCC          |            90 |  84 |       29 |           20.4 |                     1.42 |
| NGCC          |           180 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           365 |  84 |      nan |          nan   |                   nan    |
| NIST-ADDSIG   |            90 |  41 |       15 |            8.6 |                     1.75 |
| NIST-ADDSIG   |           180 |  41 |       16 |           15   |                     1.07 |
| NIST-ADDSIG   |           365 |  41 |       20 |           26.5 |                     0.76 |
| NIST-PQC      |            90 |  73 |       15 |           15.8 |                     0.95 |
| NIST-PQC      |           180 |  73 |       21 |           29.4 |                     0.71 |
| NIST-PQC      |           365 |  73 |       25 |           54.4 |                     0.46 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 2.965     19.387                2.245              167.443  0.007
group_code                  0.718      2.050                1.325                3.171  0.001
group_hash                 -0.158      0.854                0.314                2.322  0.757
group_isogeny               0.056      1.057                0.430                2.601  0.903
group_lattice-unstructured  0.354      1.424                0.701                2.893  0.328
group_multivariate          0.805      2.237                1.289                3.882  0.004
group_other                 1.274      3.575                1.699                7.522  0.001
group_symmetric             0.021      1.021                0.485                2.150  0.956
type_SIG                    0.366      1.441                0.939                2.212  0.095
competition_KpqC            0.697      2.007                1.060                3.800  0.032
competition_NIST-ADDSIG     0.165      1.179                0.694                2.002  0.543
competition_NGCC            1.162      3.197                2.027                5.041  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     9.233  0.002
competition_NGCC                    17.634  0.000
competition_NIST-ADDSIG              1.239  0.266
group_braid                          0.483  0.487
group_code                           2.268  0.132
group_hash                           1.162  0.281
group_isogeny                        0.297  0.586
group_lattice-unstructured           0.002  0.963
group_multivariate                   0.963  0.326
group_other                          1.390  0.238
group_symmetric                      0.001  0.977
type_SIG                             0.607  0.436
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.919                0.832               57.519  0.073
group_code                      2.108                1.359                3.269  0.001
group_hash                      0.859                0.315                2.345  0.767
group_isogeny                   1.105                0.447                2.728  0.829
group_lattice-unstructured      1.534                0.753                3.128  0.239
group_multivariate              2.546                1.449                4.472  0.001
group_other                     3.803                1.786                8.096  0.001
group_symmetric                 1.135                0.533                2.417  0.743
type_SIG                        1.485                0.961                2.294  0.075
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.57 |
| NGCC          |  84 |             0 |    0    |                     0    |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     1.82 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.08 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.533 |            0.629 |            0.866 |
|                1 |            0.205 |            0.365 |            0.809 |
|                2 |            0.201 |            0.451 |            0.76  |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
