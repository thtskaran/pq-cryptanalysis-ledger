# Survival analysis: strict (human-confirmed severe events only)
(n=215 KEM/SIG candidates, events=121, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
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
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       23 |           0.28 |   0.3  |  0.35 |  0.38 |  0.38 |  0.38 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0021

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       22 |           0.37 |   0.39 |  0.46 |  0.56 |  0.61 |  0.61 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.34 |   0.42 |  0.49 |  0.59 |  0.73 |  0.87 |
| SIG    | 104 |       65 |           0.42 |   0.48 |  0.56 |  0.65 |  0.76 |  0.76 |

log-rank p = 0.1550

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
group_braid                 1.913      6.772                0.843               54.399  0.072
group_code                  0.877      2.404                1.523                3.793  0.000
group_hash                  0.105      1.111                0.400                3.082  0.840
group_isogeny               0.141      1.151                0.425                3.119  0.782
group_lattice-unstructured  0.567      1.762                0.854                3.637  0.125
group_multivariate          1.081      2.947                1.662                5.227  0.000
group_other                 1.427      4.165                1.959                8.855  0.000
group_symmetric             0.217      1.243                0.564                2.739  0.590
type_SIG                    0.333      1.396                0.900                2.164  0.136
competition_KpqC            0.568      1.764                0.922                3.375  0.086
competition_NIST-ADDSIG     0.036      1.037                0.598                1.798  0.897
competition_NGCC            1.342      3.825                2.390                6.121  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.152  0.007
competition_NGCC                     0.898  0.343
competition_NIST-ADDSIG              5.417  0.020
group_braid                          1.982  0.159
group_code                           6.603  0.010
group_hash                           3.718  0.054
group_isogeny                        0.001  0.977
group_lattice-unstructured           0.040  0.842
group_multivariate                   6.418  0.011
group_other                          0.718  0.397
group_symmetric                      0.610  0.435
type_SIG                             2.227  0.136
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.751                1.033               74.139  0.047
group_code                      2.413                1.531                3.805  0.000
group_hash                      1.137                0.408                3.168  0.806
group_isogeny                   1.157                0.427                3.137  0.775
group_lattice-unstructured      1.851                0.895                3.826  0.097
group_multivariate              3.452                1.919                6.209  0.000
group_other                     4.730                2.183               10.250  0.000
group_symmetric                 1.452                0.653                3.230  0.361
type_SIG                        1.328                0.848                2.077  0.215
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
|                0 |            0.526 |            0.62  |            0.769 |
|                1 |            0.197 |            0.33  |            0.634 |
|                2 |            0.165 |            0.217 |            0.544 |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
