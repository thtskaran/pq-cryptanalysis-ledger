# Survival analysis: all severe events
(n=215 KEM/SIG candidates, events=119, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice      |  87 |       33 |           0.3  |   0.35 |  0.39 |  0.41 |  0.48 |  0.48 |
| multivariate |  28 |       23 |           0.39 |   0.51 |  0.64 |  0.79 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0031

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       38 |           0.43 |   0.53 |  0.62 |  0.79 |  0.92 |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        4 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       24 |           0.28 |   0.3  |  0.35 |  0.38 |  0.46 |  0.46 |
| lattice-unstructured |  19 |        9 |           0.37 |   0.51 |  0.51 |  0.51 |  0.51 |  0.51 |
| multivariate         |  28 |       23 |           0.39 |   0.51 |  0.64 |  0.79 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.62 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        8 |           0.35 |   0.35 |  0.48 |  0.48 |  0.48 |  0.48 |

log-rank p = 0.0043

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       12 |           0.12 |   0.29 |  0.59 |  0.76 |  0.76 |  0.76 |
| NGCC          |  84 |       47 |           0.56 |   0.56 |  0.56 |  0.56 |  0.56 |  0.56 |
| NIST-ADDSIG   |  41 |       23 |           0.37 |   0.39 |  0.46 |  0.56 |  0.69 |  0.69 |
| NIST-PQC      |  73 |       37 |           0.21 |   0.3  |  0.36 |  0.47 |  0.7  |  0.77 |

log-rank p = 0.0000

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       54 |           0.32 |   0.41 |  0.48 |  0.58 |  0.73 |  0.86 |
| SIG    | 104 |       65 |           0.41 |   0.47 |  0.55 |  0.64 |  0.78 |  0.78 |

log-rank p = 0.1086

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
group_braid                 1.751      5.760                0.725               45.790  0.098
group_code                  0.850      2.339                1.475                3.709  0.000
group_hash                 -0.213      0.808                0.264                2.476  0.709
group_isogeny               0.076      1.079                0.399                2.916  0.881
group_lattice-unstructured  0.477      1.610                0.782                3.319  0.196
group_multivariate          0.863      2.371                1.341                4.191  0.003
group_other                 1.364      3.912                1.845                8.298  0.000
group_symmetric             0.086      1.089                0.497                2.387  0.830
type_SIG                    0.418      1.520                0.974                2.371  0.065
competition_KpqC            0.519      1.680                0.878                3.214  0.117
competition_NIST-ADDSIG     0.078      1.081                0.624                1.870  0.782
competition_NGCC            1.232      3.429                2.138                5.499  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     7.225  0.007
competition_NGCC                     0.738  0.390
competition_NIST-ADDSIG              4.349  0.037
group_braid                          2.017  0.156
group_code                           6.380  0.012
group_hash                           2.244  0.134
group_isogeny                        0.000  0.997
group_lattice-unstructured           0.807  0.369
group_multivariate                   7.723  0.005
group_other                          0.646  0.422
group_symmetric                      0.439  0.508
type_SIG                             1.741  0.187
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     7.458                0.889               62.533  0.064
group_code                      2.328                1.468                3.692  0.000
group_hash                      0.836                0.271                2.575  0.755
group_isogeny                   1.068                0.394                2.890  0.897
group_lattice-unstructured      1.653                0.801                3.413  0.174
group_multivariate              2.659                1.486                4.756  0.001
group_other                     4.235                1.964                9.134  0.000
group_symmetric                 1.229                0.555                2.718  0.611
type_SIG                        1.453                0.921                2.292  0.108
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            47 |    0.56 |                     4.91 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.516 |            0.611 |            0.777 |
|                1 |            0.197 |            0.33  |            0.655 |
|                2 |            0.165 |            0.263 |            0.57  |
|                5 |            0.25  |            0.25  |            0.25  |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
