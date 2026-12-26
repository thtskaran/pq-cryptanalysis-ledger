# Survival analysis: strict (human-confirmed severe events only)
(n=215 KEM/SIG candidates, events=127, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       36 |           0.31 |   0.37 |  0.42 |  0.5  |  0.57 |  0.57 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0099

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       27 |           0.29 |   0.32 |  0.4  |  0.49 |  0.57 |  0.57 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0145

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.18 |   0.35 |  0.65 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.34 |   0.42 |  0.49 |  0.59 |  0.73 |  0.87 |
| SIG    | 104 |       71 |           0.43 |   0.49 |  0.58 |  0.69 |  0.89 |  0.89 |

log-rank p = 0.0331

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
group_braid                 1.720      5.583                0.706               44.172  0.103
group_code                  0.757      2.132                1.367                3.324  0.001
group_hash                 -0.126      0.882                0.323                2.408  0.806
group_isogeny               0.155      1.167                0.471                2.892  0.738
group_lattice-unstructured  0.471      1.602                0.783                3.275  0.197
group_multivariate          0.844      2.326                1.331                4.064  0.003
group_other                 1.314      3.720                1.766                7.838  0.001
group_symmetric             0.075      1.078                0.509                2.282  0.845
type_SIG                    0.488      1.630                1.063                2.499  0.025
competition_KpqC            0.655      1.926                1.024                3.624  0.042
competition_NIST-ADDSIG     0.048      1.049                0.617                1.783  0.860
competition_NGCC            1.328      3.773                2.362                6.027  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.088  0.014
competition_NGCC                     0.688  0.407
competition_NIST-ADDSIG              4.599  0.032
group_braid                          1.276  0.259
group_code                           3.818  0.051
group_hash                           1.647  0.199
group_isogeny                        0.087  0.768
group_lattice-unstructured           0.031  0.861
group_multivariate                   2.062  0.151
group_other                          1.249  0.264
group_symmetric                      0.199  0.656
type_SIG                             0.253  0.615
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.952                0.834               57.916  0.073
group_code                      2.127                1.364                3.316  0.001
group_hash                      0.912                0.332                2.502  0.858
group_isogeny                   1.196                0.481                2.974  0.700
group_lattice-unstructured      1.674                0.817                3.431  0.159
group_multivariate              2.659                1.504                4.703  0.001
group_other                     4.096                1.911                8.782  0.000
group_symmetric                 1.215                0.569                2.595  0.615
type_SIG                        1.557                1.007                2.408  0.046
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.93 |
| NGCC          |  84 |            50 |    0.6  |                     5.37 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.538 |            0.646 |            0.838 |
|                1 |            0.235 |            0.369 |            0.766 |
|                2 |            0.175 |            0.389 |            0.695 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
