# Survival analysis: HUMAN-FOUND severe events only (AI-found events removed)
(n=215 KEM/SIG candidates, events=93, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        3 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice      |  87 |       20 |           0.13 |   0.2  |  0.27 |  0.36 |  0.46 |  0.46 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric    |  17 |        7 |           0.24 |   0.24 |  0.39 |  0.39 |  0.69 |  0.69 |

log-rank p = 0.0000

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        3 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice-structured   |  68 |       14 |           0.1  |   0.13 |  0.23 |  0.35 |  0.46 |  0.46 |
| lattice-unstructured |  19 |        6 |           0.21 |   0.39 |  0.39 |  0.39 |  0.39 |  0.39 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric            |  17 |        7 |           0.24 |   0.24 |  0.39 |  0.39 |  0.69 |  0.69 |

log-rank p = 0.0001

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.18 |   0.35 |  0.65 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       16 |           0.19 |   0.19 |  0.19 |  0.19 |  0.19 |  0.19 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0670

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       39 |           0.19 |   0.29 |  0.38 |  0.49 |  0.67 |  0.84 |
| SIG    | 104 |       54 |           0.27 |   0.34 |  0.46 |  0.6  |  0.86 |  0.86 |

log-rank p = 0.0414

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
group_braid                 2.101      8.177                0.995               67.228  0.051
group_code                  0.861      2.365                1.393                4.014  0.001
group_hash                  0.292      1.339                0.417                4.303  0.624
group_isogeny               0.080      1.084                0.349                3.361  0.889
group_lattice-unstructured  0.443      1.558                0.660                3.677  0.312
group_multivariate          1.053      2.866                1.548                5.308  0.001
group_other                 1.455      4.286                1.897                9.685  0.000
group_symmetric             0.101      1.106                0.473                2.586  0.816
type_SIG                    0.277      1.319                0.794                2.191  0.286
competition_KpqC            0.834      2.303                1.212                4.377  0.011
competition_NIST-ADDSIG     0.224      1.251                0.715                2.187  0.433
competition_NGCC            0.083      1.087                0.608                1.941  0.779
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.268  0.039
competition_NGCC                     0.253  0.615
competition_NIST-ADDSIG              4.621  0.032
group_braid                          0.654  0.419
group_code                           2.420  0.120
group_hash                           0.534  0.465
group_isogeny                        0.895  0.344
group_lattice-unstructured           0.024  0.876
group_multivariate                   2.000  0.157
group_other                          1.223  0.269
group_symmetric                      0.253  0.615
type_SIG                             0.000  0.984
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.738                1.021               74.767  0.048
group_code                      2.316                1.363                3.934  0.002
group_hash                      1.430                0.442                4.632  0.551
group_isogeny                   1.099                0.353                3.422  0.871
group_lattice-unstructured      1.582                0.668                3.746  0.297
group_multivariate              3.164                1.690                5.926  0.000
group_other                     4.669                2.028               10.752  0.000
group_symmetric                 1.236                0.523                2.924  0.629
type_SIG                        1.233                0.734                2.071  0.429
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.93 |
| NGCC          |  84 |            16 |    0.19 |                     1.03 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.418 |            0.555 |            0.796 |
|                1 |            0.235 |            0.369 |            0.766 |
|                2 |            0.175 |            0.389 |            0.695 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
