# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=126, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       36 |           0.33 |   0.39 |  0.42 |  0.44 |  0.5  |  0.5  |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0053

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.47 |   0.56 |  0.65 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       27 |           0.32 |   0.35 |  0.39 |  0.42 |  0.49 |  0.49 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0080

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       54 |           0.64 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.56 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.37 |   0.45 |  0.52 |  0.61 |  0.74 |  0.87 |
| SIG    | 104 |       67 |           0.43 |   0.49 |  0.57 |  0.66 |  0.79 |  0.79 |

log-rank p = 0.1921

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
group_braid                 1.806      6.088                0.765               48.483  0.088
group_code                  0.816      2.261                1.449                3.528  0.000
group_hash                 -0.048      0.953                0.347                2.615  0.925
group_isogeny              -0.015      0.985                0.367                2.641  0.976
group_lattice-unstructured  0.434      1.543                0.755                3.153  0.234
group_multivariate          0.959      2.608                1.488                4.573  0.001
group_other                 1.319      3.739                1.775                7.877  0.001
group_symmetric             0.093      1.097                0.503                2.395  0.816
type_SIG                    0.346      1.414                0.917                2.180  0.117
competition_KpqC            0.533      1.704                0.892                3.254  0.106
competition_NIST-ADDSIG     0.085      1.089                0.632                1.877  0.759
competition_NGCC            1.457      4.294                2.700                6.828  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.909  0.009
competition_NGCC                     0.912  0.340
competition_NIST-ADDSIG              4.138  0.042
group_braid                          1.913  0.167
group_code                           6.045  0.014
group_hash                           3.167  0.075
group_isogeny                        0.003  0.953
group_lattice-unstructured           0.085  0.771
group_multivariate                   5.687  0.017
group_other                          0.819  0.365
group_symmetric                      0.180  0.671
type_SIG                             1.705  0.192
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.921                0.943               66.545  0.057
group_code                      2.283                1.463                3.563  0.000
group_hash                      0.979                0.355                2.700  0.967
group_isogeny                   0.973                0.362                2.611  0.956
group_lattice-unstructured      1.606                0.785                3.288  0.195
group_multivariate              2.994                1.685                5.317  0.000
group_other                     4.145                1.934                8.885  0.000
group_symmetric                 1.250                0.567                2.754  0.580
type_SIG                        1.353                0.869                2.109  0.181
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
|                0 |            0.541 |            0.631 |            0.789 |
|                1 |            0.197 |            0.33  |            0.655 |
|                2 |            0.165 |            0.263 |            0.57  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
