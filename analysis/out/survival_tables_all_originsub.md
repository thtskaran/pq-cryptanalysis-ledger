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
| lattice      |  87 |       40 |           0.24 |   0.37 |  0.43 |  0.51 |  0.64 |  0.64 |
| multivariate |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other        |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric    |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0009

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       40 |           0.25 |   0.55 |  0.64 |  0.8  |  0.93 |  1    |
| hash                 |   8 |        4 |           0.12 |   0.44 |  0.44 |  0.44 |  1    |  1    |
| isogeny              |   8 |        5 |           0.38 |   0.38 |  0.38 |  0.38 |  1    |  1    |
| lattice-structured   |  68 |       31 |           0.22 |   0.35 |  0.42 |  0.52 |  0.66 |  0.66 |
| lattice-unstructured |  19 |        9 |           0.32 |   0.47 |  0.47 |  0.47 |  0.47 |  0.47 |
| multivariate         |  28 |       24 |           0.39 |   0.5  |  0.65 |  0.75 |  0.95 |  0.95 |
| other                |  13 |        9 |           0.54 |   0.62 |  0.69 |  0.69 |  0.69 |  0.69 |
| symmetric            |  17 |        9 |           0.29 |   0.35 |  0.42 |  0.48 |  0.74 |  0.74 |

log-rank p = 0.0016

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       54 |           0.36 |   0.64 |  0.64 |  0.64 |  0.64 |  0.64 |
| NIST-ADDSIG   |  41 |       26 |           0.37 |   0.39 |  0.49 |  0.53 |  0.85 |  0.85 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.29 |  0.34 |  0.5  |  0.78 |  0.86 |

log-rank p = 0.0001

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       59 |           0.23 |   0.43 |  0.51 |  0.6  |  0.79 |  0.9  |
| SIG    | 104 |       73 |           0.35 |   0.48 |  0.56 |  0.67 |  0.91 |  0.91 |

log-rank p = 0.0657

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
| NIST-ADDSIG   |           365 |  41 |       20 |           26.5 |                     0.76 |
| NIST-PQC      |            90 |  73 |       15 |           15.8 |                     0.95 |
| NIST-PQC      |           180 |  73 |       21 |           29.4 |                     0.71 |
| NIST-PQC      |           365 |  73 |       25 |           54.4 |                     0.46 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 2.906     18.277                2.125              157.204  0.008
group_code                  0.693      2.000                1.296                3.087  0.002
group_hash                 -0.204      0.815                0.301                2.209  0.688
group_isogeny               0.024      1.025                0.417                2.516  0.957
group_lattice-unstructured  0.332      1.393                0.687                2.825  0.358
group_multivariate          0.755      2.128                1.229                3.683  0.007
group_other                 1.243      3.466                1.650                7.280  0.001
group_symmetric            -0.015      0.985                0.469                2.069  0.968
type_SIG                    0.401      1.493                0.975                2.287  0.065
competition_KpqC            0.661      1.937                1.025                3.662  0.042
competition_NIST-ADDSIG     0.118      1.126                0.664                1.908  0.660
competition_NGCC            1.142      3.133                1.990                4.934  0.000
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     8.246  0.004
competition_NGCC                    16.636  0.000
competition_NIST-ADDSIG              1.702  0.192
group_braid                          0.399  0.528
group_code                           1.945  0.163
group_hash                           0.920  0.338
group_isogeny                        0.236  0.627
group_lattice-unstructured           0.001  0.979
group_multivariate                   0.592  0.442
group_other                          1.623  0.203
group_symmetric                      0.017  0.896
type_SIG                             0.950  0.330
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     6.575                0.794               54.481  0.081
group_code                      2.059                1.331                3.187  0.001
group_hash                      0.817                0.300                2.223  0.692
group_isogeny                   1.068                0.433                2.634  0.886
group_lattice-unstructured      1.506                0.740                3.066  0.258
group_multivariate              2.399                1.369                4.204  0.002
group_other                     3.685                1.734                7.830  0.001
group_symmetric                 1.094                0.515                2.323  0.816
type_SIG                        1.543                1.001                2.380  0.050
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
|                0 |            0.533 |            0.639 |            0.871 |
|                1 |            0.227 |            0.385 |            0.815 |
|                2 |            0.205 |            0.453 |            0.761 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
