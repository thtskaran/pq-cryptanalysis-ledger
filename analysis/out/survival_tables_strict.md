# Survival analysis: strict (human-confirmed severe events only)
(n=215 KEM/SIG candidates, events=119, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       32 |           0.3  |   0.35 |  0.39 |  0.41 |  0.41 |  0.41 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0016

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       23 |           0.28 |   0.3  |  0.35 |  0.38 |  0.38 |  0.38 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0020

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       48 |           0.57 |   0.57 |  0.57 |  0.57 |  0.57 |  0.57 |
| NIST-ADDSIG   |  41 |       22 |           0.37 |   0.39 |  0.46 |  0.56 |  0.61 |  0.61 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       55 |           0.33 |   0.42 |  0.49 |  0.58 |  0.73 |  0.86 |
| SIG    | 104 |       64 |           0.41 |   0.47 |  0.55 |  0.64 |  0.76 |  0.76 |

log-rank p = 0.1564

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
group_braid                 1.865      6.459                0.806               51.745  0.079
group_code                  0.850      2.341                1.478                3.706  0.000
group_hash                 -0.143      0.867                0.281                2.671  0.804
group_isogeny               0.145      1.156                0.426                3.132  0.776
group_lattice-unstructured  0.570      1.767                0.856                3.650  0.124
group_multivariate          1.070      2.915                1.643                5.170  0.000
group_other                 1.413      4.108                1.932                8.732  0.000
group_symmetric             0.209      1.232                0.559                2.717  0.605
type_SIG                    0.338      1.403                0.903                2.179  0.132
competition_KpqC            0.562      1.755                0.917                3.358  0.089
competition_NIST-ADDSIG     0.034      1.035                0.596                1.797  0.903
competition_NGCC            1.295      3.650                2.274                5.860  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.950  0.008
competition_NGCC                     0.601  0.438
competition_NIST-ADDSIG              5.393  0.020
group_braid                          1.935  0.164
group_code                           6.346  0.012
group_hash                           2.571  0.109
group_isogeny                        0.001  0.974
group_lattice-unstructured           0.044  0.834
group_multivariate                   6.261  0.012
group_other                          0.749  0.387
group_symmetric                      0.610  0.435
type_SIG                             2.219  0.136
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.575                1.013               72.590  0.049
group_code                      2.336                1.477                3.694  0.000
group_hash                      0.893                0.288                2.763  0.844
group_isogeny                   1.163                0.428                3.155  0.767
group_lattice-unstructured      1.855                0.896                3.838  0.096
group_multivariate              3.407                1.893                6.133  0.000
group_other                     4.636                2.140               10.042  0.000
group_symmetric                 1.437                0.646                3.200  0.374
type_SIG                        1.329                0.847                2.083  0.216
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            48 |    0.57 |                     5.13 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.519 |            0.614 |            0.765 |
|                1 |            0.197 |            0.33  |            0.634 |
|                2 |            0.165 |            0.217 |            0.544 |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
