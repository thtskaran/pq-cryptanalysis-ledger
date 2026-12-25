# Survival analysis: HUMAN-FOUND severe events only (AI-found events removed)
(n=215 KEM/SIG candidates, events=93, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        3 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice      |  87 |       20 |           0.11 |   0.18 |  0.26 |  0.38 |  0.46 |  0.46 |
| multivariate |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other        |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric    |  17 |        7 |           0.24 |   0.24 |  0.39 |  0.39 |  0.69 |  0.69 |

log-rank p = 0.0000

### by group
| group                |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:---------------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid                |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code                 |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash                 |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny              |   8 |        3 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice-structured   |  68 |       14 |           0.09 |   0.12 |  0.22 |  0.36 |  0.47 |  0.47 |
| lattice-unstructured |  19 |        6 |           0.21 |   0.39 |  0.39 |  0.39 |  0.39 |  0.39 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric            |  17 |        7 |           0.24 |   0.24 |  0.39 |  0.39 |  0.69 |  0.69 |

log-rank p = 0.0001

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       16 |           0.19 |   0.19 |  0.19 |  0.19 |  0.19 |  0.19 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       39 |           0.21 |   0.3  |  0.36 |  0.5  |  0.75 |  0.84 |

log-rank p = 0.0941

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       39 |           0.19 |   0.29 |  0.38 |  0.49 |  0.67 |  0.84 |
| SIG    | 104 |       54 |           0.26 |   0.33 |  0.45 |  0.61 |  0.87 |  0.87 |

log-rank p = 0.0472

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
| NIST-ADDSIG   |           365 |  41 |       20 |           23.9 |                     0.84 |
| NIST-PQC      |            90 |  73 |       15 |           14.9 |                     1    |
| NIST-PQC      |           180 |  73 |       22 |           28.2 |                     0.78 |
| NIST-PQC      |           365 |  73 |       26 |           52.6 |                     0.49 |

## Cox proportional hazards

```
                             coef  exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                                    
group_braid                 2.153      8.607                1.043               71.029  0.046
group_code                  0.876      2.402                1.415                4.080  0.001
group_hash                  0.307      1.360                0.423                4.374  0.606
group_isogeny               0.094      1.098                0.354                3.407  0.871
group_lattice-unstructured  0.449      1.567                0.663                3.702  0.306
group_multivariate          1.072      2.922                1.578                5.413  0.001
group_other                 1.468      4.340                1.920                9.811  0.000
group_symmetric             0.119      1.127                0.482                2.636  0.783
type_SIG                    0.263      1.301                0.782                2.164  0.311
competition_KpqC            0.813      2.256                1.186                4.292  0.013
competition_NIST-ADDSIG     0.227      1.254                0.717                2.196  0.428
competition_NGCC            0.109      1.115                0.623                1.996  0.714
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     5.104  0.024
competition_NGCC                     0.287  0.592
competition_NIST-ADDSIG              4.830  0.028
group_braid                          0.580  0.446
group_code                           2.100  0.147
group_hash                           0.447  0.504
group_isogeny                        0.800  0.371
group_lattice-unstructured           0.040  0.842
group_multivariate                   1.668  0.197
group_other                          1.361  0.243
group_symmetric                      0.190  0.663
type_SIG                             0.021  0.885
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     9.102                1.061               78.062  0.044
group_code                      2.388                1.403                4.064  0.001
group_hash                      1.477                0.455                4.796  0.516
group_isogeny                   1.112                0.357                3.459  0.855
group_lattice-unstructured      1.610                0.679                3.818  0.280
group_multivariate              3.298                1.757                6.191  0.000
group_other                     4.790                2.076               11.051  0.000
group_symmetric                 1.289                0.543                3.059  0.564
type_SIG                        1.203                0.714                2.025  0.488
```

## Same-window comparison: first 78 days after release (NGCC follow-up length)
| competition   |   n |   severe<=78d |   share |   hazard_per_scheme_year |
|:--------------|----:|--------------:|--------:|-------------------------:|
| KpqC          |  17 |             2 |    0.12 |                     0.59 |
| NGCC          |  84 |            16 |    0.19 |                     1.03 |
| NIST-ADDSIG   |  41 |            15 |    0.37 |                     2.58 |
| NIST-PQC      |  73 |            15 |    0.21 |                     1.15 |

## Conditional survival (Lindy check)

P(severe event in the next k years | survived s years), pooled KM:

|   survived_years |   P(break in 1y) |   P(break in 2y) |   P(break in 5y) |
|-----------------:|-----------------:|-----------------:|-----------------:|
|                0 |            0.413 |            0.557 |            0.797 |
|                1 |            0.246 |            0.378 |            0.77  |
|                2 |            0.175 |            0.389 |            0.695 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
