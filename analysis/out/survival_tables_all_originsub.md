# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=122, time origin = submission deadline, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       39 |           0.25 |   0.54 |  0.63 |  0.79 |  0.92 |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       34 |           0.24 |   0.35 |  0.39 |  0.41 |  0.48 |  0.48 |
| multivariate |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.29 |   0.35 |  0.42 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0001

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       39 |           0.25 |   0.54 |  0.63 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       25 |           0.22 |   0.32 |  0.37 |  0.4  |  0.47 |  0.47 |
| lattice-unstructured |  19 |        9 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.29 |   0.35 |  0.42 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0001

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       50 |           0.36 |   0.6  |  0.6  |  0.6  |  0.6  |  0.6  |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.51 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.29 |  0.34 |  0.47 |  0.72 |  0.79 |

log-rank p = 0.0017

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       56 |           0.23 |   0.4  |  0.49 |  0.58 |  0.78 |  0.89 |
| SIG    | 104 |       66 |           0.35 |   0.47 |  0.54 |  0.62 |  0.78 |  0.78 |

log-rank p = 0.1772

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
group_braid                 2.982     19.737                2.275              171.237  0.007
group_code                  0.817      2.265                1.439                3.563  0.000
group_hash                 -0.200      0.818                0.267                2.506  0.726
group_isogeny               0.026      1.026                0.381                2.762  0.959
group_lattice-unstructured  0.472      1.604                0.780                3.297  0.199
group_multivariate          0.982      2.670                1.515                4.704  0.001
group_other                 1.366      3.919                1.845                8.327  0.000
group_symmetric             0.122      1.129                0.516                2.474  0.761
type_SIG                    0.292      1.339                0.860                2.084  0.196
competition_KpqC            0.581      1.787                0.931                3.431  0.081
competition_NIST-ADDSIG     0.093      1.097                0.635                1.896  0.740
competition_NGCC            1.031      2.804                1.773                4.435  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.256  0.007
competition_NGCC                    15.053  0.000
competition_NIST-ADDSIG              2.199  0.138
group_braid                          0.632  0.427
group_code                           4.371  0.037
group_hash                           1.745  0.187
group_isogeny                        0.140  0.708
group_lattice-unstructured           0.265  0.607
group_multivariate                   3.376  0.066
group_other                          0.868  0.351
group_symmetric                      0.046  0.830
type_SIG                             0.051  0.821
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.905                0.940               66.454  0.057
group_code                      2.282                1.450                3.590  0.000
group_hash                      0.813                0.265                2.497  0.718
group_isogeny                   1.033                0.383                2.789  0.949
group_lattice-unstructured      1.728                0.838                3.563  0.138
group_multivariate              3.048                1.709                5.434  0.000
group_other                     4.163                1.938                8.943  0.000
group_symmetric                 1.280                0.579                2.831  0.542
type_SIG                        1.380                0.882                2.159  0.158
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
|                0 |            0.512 |            0.601 |            0.798 |
|                1 |            0.182 |            0.34  |            0.689 |
|                2 |            0.193 |            0.288 |            0.62  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
