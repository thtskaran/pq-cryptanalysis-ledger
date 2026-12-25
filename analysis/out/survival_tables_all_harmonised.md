# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=123, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       35 |           0.32 |   0.38 |  0.41 |  0.43 |  0.49 |  0.49 |
| multivariate |  28 |       23 |           0.39 |   0.51 |  0.64 |  0.79 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0060

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.45 |   0.54 |  0.64 |  0.8  |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       26 |           0.31 |   0.33 |  0.38 |  0.41 |  0.48 |  0.48 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       23 |           0.39 |   0.51 |  0.64 |  0.79 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0089

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       51 |           0.61 |   0.61 |  0.61 |  0.61 |  0.61 |  0.61 |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.56 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       57 |           0.35 |   0.43 |  0.5  |  0.59 |  0.74 |  0.87 |
| SIG    | 104 |       66 |           0.42 |   0.48 |  0.56 |  0.65 |  0.79 |  0.79 |

log-rank p = 0.1525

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
group_braid                 1.807      6.091                0.764               48.553  0.088
group_code                  0.821      2.272                1.446                3.570  0.000
group_hash                 -0.012      0.988                0.359                2.720  0.982
group_isogeny               0.026      1.026                0.381                2.760  0.959
group_lattice-unstructured  0.411      1.509                0.737                3.089  0.261
group_multivariate          0.836      2.307                1.310                4.062  0.004
group_other                 1.339      3.816                1.805                8.067  0.000
group_symmetric             0.058      1.060                0.486                2.315  0.883
type_SIG                    0.379      1.461                0.941                2.269  0.091
competition_KpqC            0.518      1.678                0.878                3.208  0.117
competition_NIST-ADDSIG     0.098      1.103                0.638                1.907  0.724
competition_NGCC            1.326      3.767                2.363                6.005  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.475  0.006
competition_NGCC                     1.430  0.232
competition_NIST-ADDSIG              4.202  0.040
group_braid                          2.032  0.154
group_code                           5.737  0.017
group_hash                           3.135  0.077
group_isogeny                        0.005  0.945
group_lattice-unstructured           0.555  0.456
group_multivariate                   7.500  0.006
group_other                          0.778  0.378
group_symmetric                      0.348  0.555
type_SIG                             2.087  0.149
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.474                0.892               62.620  0.064
group_code                      2.295                1.460                3.608  0.000
group_hash                      1.011                0.365                2.796  0.984
group_isogeny                   1.015                0.377                2.734  0.977
group_lattice-unstructured      1.557                0.759                3.193  0.227
group_multivariate              2.582                1.450                4.598  0.001
group_other                     4.189                1.947                9.011  0.000
group_symmetric                 1.198                0.543                2.641  0.654
type_SIG                        1.412                0.899                2.218  0.134
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            51 |    0.61 |                     5.37 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.53  |            0.623 |            0.784 |
|                1 |            0.197 |            0.33  |            0.655 |
|                2 |            0.165 |            0.263 |            0.57  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
