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
| lattice      |  87 |       40 |           0.33 |   0.39 |  0.44 |  0.53 |  0.65 |  0.65 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0235

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       31 |           0.32 |   0.35 |  0.42 |  0.53 |  0.66 |  0.66 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.35 |   0.35 |  0.48 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0374

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.64 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.58 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.37 |   0.45 |  0.52 |  0.61 |  0.74 |  0.87 |
| SIG    | 104 |       73 |           0.43 |   0.49 |  0.58 |  0.7  |  0.91 |  0.91 |

log-rank p = 0.0498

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
group_braid                 1.670      5.312                0.675               41.834  0.113
group_code                  0.716      2.047                1.326                3.161  0.001
group_hash                 -0.251      0.778                0.288                2.106  0.622
group_isogeny               0.032      1.032                0.420                2.536  0.945
group_lattice-unstructured  0.352      1.422                0.701                2.883  0.329
group_multivariate          0.750      2.116                1.224                3.661  0.007
group_other                 1.222      3.394                1.624                7.092  0.001
group_symmetric            -0.023      0.977                0.465                2.052  0.951
type_SIG                    0.485      1.624                1.065                2.477  0.024
competition_KpqC            0.609      1.838                0.977                3.458  0.059
competition_NIST-ADDSIG     0.102      1.108                0.655                1.874  0.703
competition_NGCC            1.469      4.345                2.731                6.915  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.911  0.009
competition_NGCC                     0.903  0.342
competition_NIST-ADDSIG              3.609  0.057
group_braid                          1.244  0.265
group_code                           3.434  0.064
group_hash                           1.315  0.252
group_isogeny                        0.111  0.739
group_lattice-unstructured           0.003  0.953
group_multivariate                   1.657  0.198
group_other                          1.395  0.238
group_symmetric                      0.016  0.899
type_SIG                             0.074  0.786
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.569                0.793               54.429  0.081
group_code                      2.081                1.345                3.220  0.001
group_hash                      0.816                0.300                2.222  0.691
group_isogeny                   1.059                0.430                2.608  0.901
group_lattice-unstructured      1.487                0.731                3.023  0.274
group_multivariate              2.399                1.369                4.206  0.002
group_other                     3.695                1.739                7.851  0.001
group_symmetric                 1.094                0.515                2.324  0.815
type_SIG                        1.551                1.005                2.391  0.047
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
|                0 |            0.547 |            0.658 |            0.855 |
|                1 |            0.246 |            0.378 |            0.786 |
|                2 |            0.175 |            0.433 |            0.717 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
