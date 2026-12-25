# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=116, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash         |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       30 |           0.26 |   0.32 |  0.36 |  0.38 |  0.45 |  0.45 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0017

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        4 |           0.25 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       21 |           0.24 |   0.26 |  0.32 |  0.35 |  0.43 |  0.43 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0020

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       44 |           0.52 |   0.52 |  0.52 |  0.52 |  0.52 |  0.52 |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.56 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0002

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       52 |           0.31 |   0.39 |  0.47 |  0.57 |  0.72 |  0.86 |
| SIG    | 104 |       64 |           0.4  |   0.46 |  0.54 |  0.64 |  0.78 |  0.78 |

log-rank p = 0.0932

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
group_braid                 1.854      6.385                0.797               51.176  0.081
group_code                  0.927      2.527                1.580                4.041  0.000
group_hash                  0.159      1.173                0.421                3.266  0.760
group_isogeny               0.165      1.179                0.433                3.208  0.747
group_lattice-unstructured  0.566      1.761                0.848                3.657  0.129
group_multivariate          0.896      2.449                1.368                4.386  0.003
group_other                 1.436      4.206                1.970                8.979  0.000
group_symmetric             0.163      1.178                0.533                2.600  0.686
type_SIG                    0.400      1.492                0.953                2.338  0.080
competition_KpqC            0.549      1.732                0.904                3.318  0.098
competition_NIST-ADDSIG     0.088      1.091                0.629                1.894  0.756
competition_NGCC            1.142      3.132                1.943                5.048  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.212  0.007
competition_NGCC                     0.472  0.492
competition_NIST-ADDSIG              4.108  0.043
group_braid                          1.974  0.160
group_code                           7.088  0.008
group_hash                           3.433  0.064
group_isogeny                        0.004  0.948
group_lattice-unstructured           1.030  0.310
group_multivariate                   7.823  0.005
group_other                          0.512  0.474
group_symmetric                      0.512  0.474
type_SIG                             1.666  0.197
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     8.058                0.955               67.970  0.055
group_code                      2.510                1.571                4.013  0.000
group_hash                      1.228                0.439                3.439  0.696
group_isogeny                   1.164                0.427                3.175  0.766
group_lattice-unstructured      1.806                0.868                3.758  0.114
group_multivariate              2.759                1.523                4.999  0.001
group_other                     4.550                2.096                9.875  0.000
group_symmetric                 1.335                0.599                2.978  0.480
type_SIG                        1.411                0.891                2.232  0.142
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            44 |    0.52 |                     4.29 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.505 |            0.603 |            0.772 |
|                1 |            0.197 |            0.33  |            0.655 |
|                2 |            0.165 |            0.263 |            0.57  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
