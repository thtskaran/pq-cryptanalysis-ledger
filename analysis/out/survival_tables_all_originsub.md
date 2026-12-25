# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=126, time origin = submission deadline, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       36 |           0.24 |   0.37 |  0.41 |  0.43 |  0.49 |  0.49 |
| multivariate |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.29 |   0.35 |  0.42 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0001

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       27 |           0.22 |   0.35 |  0.4  |  0.42 |  0.49 |  0.49 |
| lattice-unstructured |  19 |        9 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.29 |   0.35 |  0.42 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0002

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       54 |           0.36 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.51 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.29 |  0.34 |  0.47 |  0.72 |  0.79 |

log-rank p = 0.0002

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.23 |   0.43 |  0.51 |  0.6  |  0.79 |  0.9  |
| SIG    | 104 |       67 |           0.35 |   0.48 |  0.55 |  0.63 |  0.79 |  0.79 |

log-rank p = 0.2353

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
| NIST-ADDSIG   |           365 |  41 |       19 |           26.7 |                     0.71 |
| NIST-PQC      |            90 |  73 |       15 |           15.8 |                     0.95 |
| NIST-PQC      |           180 |  73 |       21 |           29.4 |                     0.71 |
| NIST-PQC      |           365 |  73 |       25 |           54.4 |                     0.46 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 3.039     20.894                2.402              181.783  0.006
group_code                  0.792      2.207                1.415                3.442  0.000
group_hash                  0.003      1.003                0.365                2.757  0.996
group_isogeny              -0.023      0.977                0.365                2.618  0.963
group_lattice-unstructured  0.413      1.511                0.739                3.088  0.258
group_multivariate          0.964      2.623                1.494                4.607  0.001
group_other                 1.341      3.824                1.806                8.097  0.000
group_symmetric             0.097      1.102                0.505                2.405  0.808
type_SIG                    0.257      1.293                0.835                2.004  0.250
competition_KpqC            0.582      1.789                0.932                3.433  0.080
competition_NIST-ADDSIG     0.108      1.114                0.646                1.923  0.697
competition_NGCC            1.128      3.089                1.964                4.859  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.640  0.006
competition_NGCC                    17.457  0.000
competition_NIST-ADDSIG              2.009  0.156
group_braid                          0.694  0.405
group_code                           3.910  0.048
group_hash                           2.413  0.120
group_isogeny                        0.086  0.769
group_lattice-unstructured           0.086  0.769
group_multivariate                   3.367  0.067
group_other                          0.969  0.325
group_symmetric                      0.027  0.869
type_SIG                             0.000  0.987
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.938                0.945               66.691  0.056
group_code                      2.263                1.450                3.532  0.000
group_hash                      0.980                0.356                2.704  0.970
group_isogeny                   0.982                0.365                2.638  0.971
group_lattice-unstructured      1.627                0.794                3.333  0.184
group_multivariate              2.996                1.687                5.320  0.000
group_other                     4.137                1.930                8.867  0.000
group_symmetric                 1.250                0.567                2.754  0.580
type_SIG                        1.346                0.864                2.098  0.189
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
|                0 |            0.527 |            0.613 |            0.804 |
|                1 |            0.182 |            0.34  |            0.689 |
|                2 |            0.193 |            0.288 |            0.62  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
