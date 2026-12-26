# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=93, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash         |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       23 |           0.21 |   0.27 |  0.27 |  0.32 |  0.38 |  0.38 |
| multivariate |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0006

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash                 |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       15 |           0.18 |   0.2  |  0.2  |  0.26 |  0.34 |  0.34 |
| lattice-unstructured |  19 |        8 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0006

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        9 |           0.18 |   0.29 |  0.47 |  0.58 |  0.58 |  0.58 |
| NGCC          |  84 |       34 |           0.4  |   0.4  |  0.4  |  0.4  |  0.4  |  0.4  |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       31 |           0.19 |   0.27 |  0.32 |  0.43 |  0.57 |  0.63 |

log-rank p = 0.0659

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       43 |           0.27 |   0.34 |  0.39 |  0.49 |  0.59 |  0.7  |
| SIG    | 104 |       50 |           0.34 |   0.38 |  0.44 |  0.52 |  0.65 |  0.65 |

log-rank p = 0.2215

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        3 |            3.7 |                     0.82 |
| KpqC          |           180 |  17 |        5 |            6.9 |                     0.72 |
| KpqC          |           365 |  17 |        8 |           12.1 |                     0.66 |
| NGCC          |            90 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           180 |  84 |      nan |          nan   |                   nan    |
| NGCC          |           365 |  84 |      nan |          nan   |                   nan    |
| NIST-ADDSIG   |            90 |  41 |       14 |            6.9 |                     2.03 |
| NIST-ADDSIG   |           180 |  41 |       14 |           13.5 |                     1.03 |
| NIST-ADDSIG   |           365 |  41 |       16 |           26.4 |                     0.61 |
| NIST-PQC      |            90 |  73 |       14 |           15.1 |                     0.93 |
| NIST-PQC      |           180 |  73 |       20 |           28.7 |                     0.7  |
| NIST-PQC      |           365 |  73 |       23 |           54.4 |                     0.42 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 1.878      6.538                0.806               53.006  0.079
group_code                  0.858      2.359                1.410                3.947  0.001
group_hash                 -0.288      0.750                0.203                2.766  0.665
group_isogeny               0.490      1.632                0.585                4.556  0.350
group_lattice-unstructured  0.648      1.912                0.876                4.174  0.104
group_multivariate          0.824      2.280                1.209                4.302  0.011
group_other                 1.592      4.915                2.249               10.739  0.000
group_symmetric            -0.155      0.857                0.341                2.150  0.742
type_SIG                    0.331      1.392                0.856                2.263  0.182
competition_KpqC            0.374      1.453                0.706                2.993  0.310
competition_NIST-ADDSIG     0.174      1.190                0.654                2.163  0.569
competition_NGCC            0.813      2.254                1.358                3.743  0.002
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     3.648  0.056
competition_NGCC                     0.306  0.580
competition_NIST-ADDSIG              4.111  0.043
group_braid                          2.005  0.157
group_code                           4.790  0.029
group_hash                           0.021  0.885
group_isogeny                        0.038  0.845
group_lattice-unstructured           1.111  0.292
group_multivariate                   5.680  0.017
group_other                          0.409  0.523
group_symmetric                      0.133  0.715
type_SIG                             0.939  0.332
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.143                0.955               69.441  0.055
group_code                      2.348                1.404                3.926  0.001
group_hash                      0.781                0.211                2.900  0.712
group_isogeny                   1.622                0.579                4.546  0.358
group_lattice-unstructured      1.950                0.892                4.263  0.094
group_multivariate              2.443                1.283                4.650  0.007
group_other                     5.190                2.334               11.537  0.000
group_symmetric                 0.960                0.380                2.426  0.931
type_SIG                        1.330                0.807                2.190  0.263
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             3 |    0.18 |                     0.93 |
| NGCC          |  84 |            34 |    0.4  |                     2.73 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.415 |            0.506 |            0.626 |
|                1 |            0.156 |            0.182 |            0.452 |
|                2 |            0.031 |            0.135 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
