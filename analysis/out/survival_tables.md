# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=132, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       40 |           0.34 |   0.4  |  0.45 |  0.52 |  0.64 |  0.64 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0257

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       31 |           0.34 |   0.36 |  0.43 |  0.52 |  0.66 |  0.66 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0407

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.18 |   0.35 |  0.65 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.64 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.58 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.37 |   0.45 |  0.52 |  0.61 |  0.74 |  0.87 |
| SIG    | 104 |       73 |           0.44 |   0.5  |  0.59 |  0.7  |  0.91 |  0.91 |

log-rank p = 0.0441

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        3 |            3.7 |                     0.82 |
| KpqC          |           180 |  17 |        6 |            6.8 |                     0.88 |
| KpqC          |           365 |  17 |       11 |           10.6 |                     1.04 |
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
group_braid                 1.629      5.097                0.649               40.026  0.121
group_code                  0.707      2.028                1.314                3.130  0.001
group_hash                 -0.266      0.766                0.283                2.073  0.600
group_isogeny               0.020      1.021                0.415                2.507  0.965
group_lattice-unstructured  0.349      1.417                0.699                2.873  0.333
group_multivariate          0.734      2.082                1.204                3.600  0.009
group_other                 1.214      3.366                1.611                7.033  0.001
group_symmetric            -0.038      0.962                0.458                2.020  0.919
type_SIG                    0.498      1.646                1.079                2.509  0.021
competition_KpqC            0.635      1.886                1.004                3.545  0.049
competition_NIST-ADDSIG     0.099      1.105                0.653                1.868  0.711
competition_NGCC            1.449      4.260                2.683                6.765  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.228  0.013
competition_NGCC                     0.755  0.385
competition_NIST-ADDSIG              3.529  0.060
group_braid                          1.259  0.262
group_code                           3.516  0.061
group_hash                           1.377  0.241
group_isogeny                        0.120  0.729
group_lattice-unstructured           0.003  0.960
group_multivariate                   1.746  0.186
group_other                          1.342  0.247
group_symmetric                      0.018  0.892
type_SIG                             0.098  0.754
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.374                0.771               52.713  0.086
group_code                      2.035                1.317                3.145  0.001
group_hash                      0.797                0.293                2.165  0.656
group_isogeny                   1.043                0.423                2.571  0.927
group_lattice-unstructured      1.471                0.724                2.987  0.286
group_multivariate              2.324                1.329                4.067  0.003
group_other                     3.619                1.705                7.683  0.001
group_symmetric                 1.058                0.499                2.243  0.883
type_SIG                        1.581                1.027                2.434  0.037
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.93 |
| NGCC          |  84 |            54 |    0.64 |                     6.28 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.552 |            0.657 |            0.854 |
|                1 |            0.235 |            0.369 |            0.783 |
|                2 |            0.175 |            0.433 |            0.717 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
