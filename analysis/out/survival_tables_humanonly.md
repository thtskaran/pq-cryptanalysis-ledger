# Survival analysis: HUMAN-FOUND severe events only (AI-found events removed)
(n=215 KEM/SIG candidates, events=92, time origin = public release of specs, cutoff 2026-12-07; hash functions excluded: n=35)

## Kaplan-Meier: cumulative probability of a severe event

### by family
| family       |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| braid        |   1 |        1 |           1    |   1    |  1    |  1    |  1    |  1    |
| code         |  53 |       29 |           0.26 |   0.39 |  0.51 |  0.73 |  0.9  |  1    |
| hash         |   8 |        3 |           0.12 |   0.34 |  0.34 |  0.34 |  1    |  1    |
| isogeny      |   8 |        3 |           0.12 |   0.12 |  0.12 |  0.12 |  1    |  1    |
| lattice      |  87 |       19 |           0.11 |   0.18 |  0.26 |  0.32 |  0.42 |  0.42 |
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
| lattice-structured   |  68 |       13 |           0.09 |   0.12 |  0.22 |  0.3  |  0.42 |  0.42 |
| lattice-unstructured |  19 |        6 |           0.21 |   0.39 |  0.39 |  0.39 |  0.39 |  0.39 |
| multivariate         |  28 |       22 |           0.36 |   0.49 |  0.61 |  0.78 |  0.94 |  0.94 |
| other                |  13 |        8 |           0.54 |   0.54 |  0.63 |  0.63 |  0.63 |  0.63 |
| symmetric            |  17 |        7 |           0.24 |   0.24 |  0.39 |  0.39 |  0.69 |  0.69 |

log-rank p = 0.0000

### by competition
| competition   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:--------------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KpqC          |  17 |       13 |           0.12 |   0.29 |  0.59 |  0.88 |  0.88 |  0.88 |
| NGCC          |  84 |       16 |           0.19 |   0.19 |  0.19 |  0.19 |  0.19 |  0.19 |
| NIST-ADDSIG   |  41 |       25 |           0.37 |   0.39 |  0.49 |  0.58 |  0.77 |  0.77 |
| NIST-PQC      |  73 |       38 |           0.21 |   0.3  |  0.36 |  0.47 |  0.74 |  0.82 |

log-rank p = 0.0744

### by type
| type   |   n |   events |   P(break)@3mo |   @6mo |   @1y |   @2y |   @5y |   @8y |
|:-------|----:|---------:|---------------:|-------:|------:|------:|------:|------:|
| KEM    | 111 |       39 |           0.19 |   0.29 |  0.38 |  0.49 |  0.67 |  0.84 |
| SIG    | 104 |       53 |           0.26 |   0.33 |  0.45 |  0.58 |  0.86 |  0.86 |

log-rank p = 0.0604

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
group_braid                 2.231      9.306                1.121               77.229  0.039
group_code                  0.915      2.497                1.464                4.259  0.001
group_hash                  0.371      1.449                0.448                4.687  0.536
group_isogeny               0.138      1.148                0.369                3.578  0.811
group_lattice-unstructured  0.479      1.614                0.681                3.826  0.277
group_multivariate          1.142      3.132                1.683                5.826  0.000
group_other                 1.505      4.505                1.987               10.219  0.000
group_symmetric             0.172      1.188                0.506                2.791  0.693
type_SIG                    0.215      1.240                0.743                2.070  0.411
competition_KpqC            0.851      2.343                1.230                4.464  0.010
competition_NIST-ADDSIG     0.272      1.312                0.747                2.304  0.345
competition_NGCC            0.129      1.137                0.635                2.038  0.666
```

Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate
```
                            test_statistic      p
competition_KpqC                     5.842  0.016
competition_NGCC                     0.356  0.551
competition_NIST-ADDSIG              4.253  0.039
group_braid                          0.711  0.399
group_code                           2.450  0.117
group_hash                           0.639  0.424
group_isogeny                        0.892  0.345
group_lattice-unstructured           0.016  0.899
group_multivariate                   2.350  0.125
group_other                          1.186  0.276
group_symmetric                      0.314  0.575
type_SIG                             0.004  0.947
```

## Cox stratified by competition cohort
```
                            exp(coef)  exp(coef) lower 95%  exp(coef) upper 95%      p
covariate                                                                             
group_braid                     9.770                1.133               84.214  0.038
group_code                      2.474                1.448                4.229  0.001
group_hash                      1.586                0.486                5.179  0.445
group_isogeny                   1.161                0.372                3.628  0.797
group_lattice-unstructured      1.660                0.697                3.953  0.252
group_multivariate              3.556                1.886                6.703  0.000
group_other                     4.984                2.153               11.538  0.000
group_symmetric                 1.354                0.568                3.227  0.494
type_SIG                        1.143                0.677                1.931  0.617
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
|                0 |            0.413 |            0.542 |            0.79  |
|                1 |            0.22  |            0.355 |            0.761 |
|                2 |            0.173 |            0.387 |            0.694 |
|                5 |            0.333 |            0.333 |            0.333 |
|                8 |            0     |            0     |            0     |


MC hazard table exported from group: lattice-structured
