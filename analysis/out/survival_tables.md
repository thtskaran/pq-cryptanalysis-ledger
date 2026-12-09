# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=122, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       34 |           0.31 |   0.36 |  0.4  |  0.42 |  0.49 |  0.49 |
| multivariate |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0027

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       25 |           0.29 |   0.32 |  0.37 |  0.4  |  0.47 |  0.47 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       24 |           0.43 |   0.54 |  0.66 |  0.8  |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0039

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       50 |           0.6  |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.56 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.34 |   0.42 |  0.49 |  0.59 |  0.73 |  0.87 |
| SIG    | 104 |       66 |           0.42 |   0.48 |  0.56 |  0.65 |  0.79 |  0.79 |

log-rank p = 0.1400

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
group_braid                 1.749      5.747                0.724               45.642  0.098
group_code                  0.841      2.319                1.473                3.650  0.000
group_hash                 -0.249      0.780                0.255                2.381  0.662
group_isogeny               0.035      1.035                0.385                2.788  0.945
group_lattice-unstructured  0.496      1.642                0.799                3.376  0.177
group_multivariate          0.979      2.661                1.512                4.681  0.001
group_other                 1.340      3.820                1.808                8.074  0.000
group_symmetric             0.118      1.125                0.514                2.463  0.769
type_SIG                    0.384      1.468                0.948                2.272  0.085
competition_KpqC            0.534      1.705                0.892                3.259  0.106
competition_NIST-ADDSIG     0.066      1.069                0.619                1.844  0.812
competition_NGCC            1.365      3.917                2.450                6.262  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     6.648  0.010
competition_NGCC                     0.362  0.547
competition_NIST-ADDSIG              4.255  0.039
group_braid                          1.888  0.169
group_code                           6.662  0.010
group_hash                           2.304  0.129
group_isogeny                        0.018  0.893
group_lattice-unstructured           0.192  0.662
group_multivariate                   5.829  0.016
group_other                          0.695  0.404
group_symmetric                      0.240  0.624
type_SIG                             1.402  0.236
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.886                0.938               66.290  0.057
group_code                      2.303                1.463                3.623  0.000
group_hash                      0.812                0.264                2.493  0.716
group_isogeny                   1.023                0.379                2.759  0.964
group_lattice-unstructured      1.705                0.828                3.512  0.148
group_multivariate              3.045                1.707                5.430  0.000
group_other                     4.171                1.942                8.959  0.000
group_symmetric                 1.280                0.579                2.830  0.543
type_SIG                        1.388                0.887                2.170  0.151
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            50 |    0.6  |                     5.76 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.526 |            0.62  |            0.782 |
|                1 |            0.197 |            0.33  |            0.655 |
|                2 |            0.165 |            0.263 |            0.57  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
