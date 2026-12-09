# Survival analysis: all severe events
(n=209 KEM/SIG candidates, events=122, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| code         |  51 |       37 |           0.47 |   0.57 |  0.64 |  0.77 |  0.92 |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  84 |       37 |           0.31 |   0.37 |  0.41 |  0.52 |  0.58 |  0.72 |
| multivariate |  28 |       24 |           0.46 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0060

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| code                 |  51 |       37 |           0.47 |   0.57 |  0.64 |  0.77 |  0.92 |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  65 |       28 |           0.29 |   0.32 |  0.37 |  0.52 |  0.59 |  0.73 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.46 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0100

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.55 |  0.68 |  0.68 |
| NIST-PQC      |  67 |       37 |           0.21 |   0.3  |  0.35 |  0.51 |  0.73 |  0.87 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 106 |       56 |           0.36 |   0.43 |  0.49 |  0.61 |  0.75 |  1    |
| SIG    | 103 |       66 |           0.42 |   0.47 |  0.55 |  0.67 |  0.79 |  0.79 |

log-rank p = 0.2941

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            3.9 |                     0.52 |
| KpqC          |           180 |  17 |        5 |            7.2 |                     0.69 |
| KpqC          |           365 |  17 |       10 |           11.5 |                     0.87 |
| NGCC          |            90 |  84 |       50 |            8.7 |                     5.76 |
| NGCC          |           180 |  84 |       50 |            8.7 |                     5.76 |
| NGCC          |           365 |  84 |       50 |            8.7 |                     5.76 |
| NIST-ADDSIG   |            90 |  41 |       15 |            6.7 |                     2.25 |
| NIST-ADDSIG   |           180 |  41 |       16 |           13   |                     1.24 |
| NIST-ADDSIG   |           365 |  41 |       19 |           24.2 |                     0.78 |
| NIST-PQC      |            90 |  67 |       14 |           13.6 |                     1.03 |
| NIST-PQC      |           180 |  67 |       20 |           25.6 |                     0.78 |
| NIST-PQC      |           365 |  67 |       23 |           48.2 |                     0.48 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_hash                 -0.889      0.411                0.138                1.221  0.110
group_isogeny              -0.663      0.515                0.196                1.353  0.178
group_lattice-structured   -0.765      0.465                0.293                0.737  0.001
group_lattice-unstructured -0.238      0.788                0.398                1.560  0.494
group_multivariate          0.312      1.367                0.776                2.406  0.279
group_other                 0.634      1.886                0.913                3.894  0.086
group_symmetric            -0.569      0.566                0.262                1.222  0.147
type_SIG                    0.267      1.307                0.842                2.028  0.233
competition_NGCC            0.822      2.275                1.305                3.965  0.004
competition_NIST-ADDSIG    -0.490      0.613                0.327                1.149  0.127
competition_NIST-PQC       -0.622      0.537                0.305                0.944  0.031
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_NGCC                     1.521  0.218
competition_NIST-ADDSIG             10.555  0.001
competition_NIST-PQC                 2.254  0.133
group_hash                           0.437  0.509
group_isogeny                        0.526  0.468
group_lattice-structured             1.877  0.171
group_lattice-unstructured           1.001  0.317
group_multivariate                   0.077  0.781
group_other                          4.907  0.027
group_symmetric                      0.514  0.473
type_SIG                             1.842  0.175
```

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.514 |            0.633 |            0.793 |
|                1 |            0.244 |            0.414 |            0.681 |
|                2 |            0.225 |            0.277 |            0.719 |
|                5 |            0.25  |            0.5   |            0.5   |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
