# Survival analysis: STRONG breaks only (practical, or cost < 2^128)
(n=215 KEM/SIG candidates, events=91, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash         |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       21 |           0.2  |   0.26 |  0.26 |  0.26 |  0.33 |  0.33 |
| multivariate |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0002

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       31 |           0.38 |   0.46 |  0.56 |  0.71 |  0.71 |  0.8  |
| hash                 |   8 |        2 |           0.25 |   0.25 |  0.25 |  0.25 |  0.25 |  0.25 |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       13 |           0.16 |   0.19 |  0.19 |  0.19 |  0.28 |  0.28 |
| lattice-unstructured |  19 |        8 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       18 |           0.32 |   0.41 |  0.5  |  0.68 |  1    |  1    |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        5 |           0.24 |   0.24 |  0.3  |  0.3  |  0.3  |  0.3  |

log-rank p = 0.0002

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |        8 |           0.12 |   0.24 |  0.41 |  0.53 |  0.53 |  0.53 |
| NGCC          |  84 |       34 |           0.4  |   0.4  |  0.4  |  0.4  |  0.4  |  0.4  |
| NIST-ADDSIG   |  41 |       19 |           0.34 |   0.34 |  0.39 |  0.47 |  0.54 |  0.54 |
| NIST-PQC      |  73 |       30 |           0.19 |   0.27 |  0.32 |  0.4  |  0.55 |  0.61 |

log-rank p = 0.0483

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       43 |           0.27 |   0.34 |  0.39 |  0.49 |  0.59 |  0.7  |
| SIG    | 104 |       48 |           0.33 |   0.37 |  0.43 |  0.49 |  0.63 |  0.63 |

log-rank p = 0.3233

## Early-life hazard by competition cohort
| competition   |   window_days |   n |   events |   scheme_years |   hazard_per_scheme_year |
|:--------------|--------------:|----:|---------:|---------------:|-------------------------:|
| KpqC          |            90 |  17 |        2 |            3.9 |                     0.52 |
| KpqC          |           180 |  17 |        4 |            7.3 |                     0.54 |
| KpqC          |           365 |  17 |        7 |           13   |                     0.54 |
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
group_braid                 2.022      7.551                0.921               61.928  0.060
group_code                  0.929      2.531                1.499                4.273  0.001
group_hash                 -0.192      0.825                0.221                3.081  0.775
group_isogeny               0.586      1.796                0.638                5.053  0.267
group_lattice-unstructured  0.696      2.005                0.913                4.404  0.083
group_multivariate          0.939      2.557                1.343                4.869  0.004
group_other                 1.671      5.316                2.416               11.696  0.000
group_symmetric            -0.051      0.951                0.375                2.410  0.915
type_SIG                    0.249      1.282                0.782                2.102  0.324
competition_KpqC            0.299      1.348                0.635                2.863  0.437
competition_NIST-ADDSIG     0.239      1.269                0.694                2.322  0.439
competition_NGCC            0.851      2.342                1.406                3.903  0.001
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     4.533  0.033
competition_NGCC                     0.489  0.485
competition_NIST-ADDSIG              3.371  0.066
group_braid                          2.397  0.122
group_code                           5.808  0.016
group_hash                           0.087  0.768
group_isogeny                        0.122  0.727
group_lattice-unstructured           1.442  0.230
group_multivariate                   7.528  0.006
group_other                          0.216  0.642
group_symmetric                      0.020  0.887
type_SIG                             1.627  0.202
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     9.239                1.073               79.576  0.043
group_code                      2.530                1.499                4.268  0.001
group_hash                      0.869                0.231                3.267  0.835
group_isogeny                   1.814                0.642                5.121  0.261
group_lattice-unstructured      2.046                0.930                4.499  0.075
group_multivariate              2.770                1.441                5.323  0.002
group_other                     5.595                2.500               12.523  0.000
group_symmetric                 1.057                0.414                2.700  0.907
type_SIG                        1.216                0.732                2.021  0.450
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            34 |    0.4  |                     2.73 |
| NIST-ADDSIG   |  41 |            14 |    0.34 |                     2.33 |
| NIST-PQC      |  73 |            14 |    0.19 |                     1.06 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.41  |            0.488 |            0.612 |
|                1 |            0.132 |            0.158 |            0.436 |
|                2 |            0.03  |            0.134 |            0.351 |
|                5 |            0.143 |            0.143 |            0.143 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
