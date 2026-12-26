# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=132, time origin = submission deadline, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       40 |           0.25 |   0.39 |  0.44 |  0.51 |  0.63 |  0.63 |
| multivariate |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0010

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       31 |           0.24 |   0.36 |  0.44 |  0.52 |  0.65 |  0.65 |
| lattice-unstructured |  19 |        9 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0019

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.18 |   0.35 |  0.65 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.36 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.53 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.29 |  0.34 |  0.5  |  0.78 |  0.86 |

log-rank p = 0.0001

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.23 |   0.43 |  0.51 |  0.6  |  0.79 |  0.9  |
| SIG    | 104 |       73 |           0.36 |   0.49 |  0.57 |  0.67 |  0.91 |  0.91 |

log-rank p = 0.0553

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        3 |            3.9 |                     0.76 |
| KpqC          |           180 |  17 |        6 |            7.2 |                     0.83 |
| KpqC          |           365 |  17 |       11 |           11.5 |                     0.96 |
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
group_braid                 2.875     17.724                2.065              152.104  0.009
group_code                  0.676      1.967                1.275                3.035  0.002
group_hash                 -0.221      0.802                0.296                2.171  0.664
group_isogeny               0.006      1.006                0.410                2.469  0.990
group_lattice-unstructured  0.324      1.383                0.683                2.802  0.368
group_multivariate          0.733      2.081                1.203                3.600  0.009
group_other                 1.228      3.414                1.626                7.168  0.001
group_symmetric            -0.035      0.966                0.460                2.027  0.927
type_SIG                    0.415      1.514                0.989                2.316  0.056
competition_KpqC            0.704      2.023                1.072                3.817  0.030
competition_NIST-ADDSIG     0.116      1.123                0.663                1.902  0.666
competition_NGCC            1.114      3.047                1.939                4.788  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.148  0.013
competition_NGCC                    16.854  0.000
competition_NIST-ADDSIG              1.572  0.210
group_braid                          0.431  0.511
group_code                           2.319  0.128
group_hash                           1.063  0.303
group_isogeny                        0.342  0.559
group_lattice-unstructured           0.001  0.976
group_multivariate                   0.850  0.356
group_other                          1.453  0.228
group_symmetric                      0.000  0.987
type_SIG                             0.698  0.404
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.381                0.772               52.769  0.086
group_code                      2.014                1.303                3.113  0.002
group_hash                      0.797                0.293                2.166  0.657
group_isogeny                   1.053                0.427                2.597  0.911
group_lattice-unstructured      1.490                0.733                3.029  0.271
group_multivariate              2.324                1.329                4.066  0.003
group_other                     3.610                1.701                7.663  0.001
group_symmetric                 1.058                0.499                2.242  0.884
type_SIG                        1.573                1.022                2.422  0.039
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.86 |
| NGCC          |  84 |             0 |    0    |                     0    |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     1.82 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.08 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.538 |            0.638 |            0.87  |
|                1 |            0.215 |            0.376 |            0.812 |
|                2 |            0.205 |            0.453 |            0.761 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
