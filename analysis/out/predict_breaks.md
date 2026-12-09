# Predicting breaks: temporal validation

Schemes with features: 209 / 211 have n_authors; 208 have assumption_age.

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 78 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts     |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:-----------------|
| family-only baseline             | 125 |       65 | 0.57  |    0.461 |    0.676 |   0.262 |          0.76 |        0.52 | nan                 | nan              |
| logistic, hard features only     | 125 |       65 | 0.725 |    0.638 |    0.812 |   0.308 |          0.88 |        0.52 | fail (3 bins n>=10) | NGCC+NIST-ADDSIG |
| logistic, all features           | 125 |       65 | 0.719 |    0.635 |    0.812 |   0.261 |          0.84 |        0.52 | nan                 | nan              |
| gradient boosting, hard features | 125 |       65 | 0.683 |    0.583 |    0.772 |   0.422 |          0.68 |        0.52 | nan                 | nan              |
| gradient boosting, all features  | 125 |       65 | 0.649 |    0.565 |    0.739 |   0.415 |          0.56 |        0.52 | nan                 | nan              |

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 180 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  41 |       16 | 0.656 |    0.472 |    0.812 |   0.229 |          0.62 |        0.39 | nan                 | nan            |
| logistic, hard features only     |  41 |       16 | 0.818 |    0.667 |    0.955 |   0.145 |          1    |        0.39 | pass (1 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  41 |       16 | 0.81  |    0.615 |    0.946 |   0.154 |          1    |        0.39 | nan                 | nan            |
| gradient boosting, hard features |  41 |       16 | 0.77  |    0.583 |    0.91  |   0.256 |          0.75 |        0.39 | nan                 | nan            |
| gradient boosting, all features  |  41 |       16 | 0.708 |    0.516 |    0.883 |   0.239 |          0.75 |        0.39 | nan                 | nan            |

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 365 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  39 |       19 | 0.629 |    0.443 |    0.807 |   0.241 |          0.57 |        0.49 | nan                 | nan            |
| logistic, hard features only     |  39 |       19 | 0.866 |    0.743 |    0.963 |   0.168 |          1    |        0.49 | pass (1 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  39 |       19 | 0.868 |    0.73  |    0.968 |   0.166 |          1    |        0.49 | nan                 | nan            |
| gradient boosting, hard features |  39 |       19 | 0.595 |    0.383 |    0.778 |   0.272 |          0.86 |        0.49 | nan                 | nan            |
| gradient boosting, all features  |  39 |       19 | 0.713 |    0.505 |    0.881 |   0.23  |          1    |        0.49 | nan                 | nan            |

Calibration (logistic, all features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  16 |   0.1  |  0.25 |
| (0.2, 0.4]    |  10 |   0.31 |  0.2  |
| (0.4, 0.6]    |   5 |   0.53 |  1    |
| (0.6, 0.8]    |   5 |   0.68 |  1    |
| (0.8, 1.0]    |   3 |   0.88 |  1    |

Calibration (logistic, hard features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |   9 |   0.12 |  0.11 |
| (0.2, 0.4]    |  11 |   0.28 |  0.36 |
| (0.4, 0.6]    |   9 |   0.47 |  0.44 |
| (0.6, 0.8]    |   8 |   0.68 |  1    |
| (0.8, 1.0]    |   2 |   0.88 |  1    |
Standardised logistic coefficients (hard features; + = more likely broken):
```
num__n_institutions                         -0.77
cat__has_constant_time_impl_claim_yes       -0.67
cat__structure_goppa                        -0.48
cat__family_other                           -0.41
cat__structure_module                       -0.38
cat__family_lattice                         -0.36
cat__structure_unstructured                 -0.31
num__spec_pages                             -0.28
cat__has_constant_time_impl_claim_no         0.26
cat__has_security_proof_no                   0.29
num__n_authors                               0.32
cat__has_constant_time_impl_claim_unknown    0.41
cat__structure_rank                          0.42
cat__proof_model_none                        0.42
cat__family_code                             0.48
cat__structure_other                         0.58
```

## train pre-NGCC (NIST17+KpqC+ADDSIG) -> test NGCC, outcome = severe within 78 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  84 |       50 | 0.631 |    0.519 |    0.747 |   0.253 |          0.94 |         0.6 | nan                 | nan            |
| logistic, hard features only     |  84 |       50 | 0.74  |    0.63  |    0.846 |   0.333 |          0.88 |         0.6 | fail (3 bins n>=10) | NGCC           |
| logistic, all features           |  84 |       50 | 0.686 |    0.571 |    0.791 |   0.3   |          0.88 |         0.6 | nan                 | nan            |
| gradient boosting, hard features |  84 |       50 | 0.618 |    0.493 |    0.729 |   0.466 |          0.56 |         0.6 | nan                 | nan            |
| gradient boosting, all features  |  84 |       50 | 0.688 |    0.566 |    0.792 |   0.413 |          0.75 |         0.6 | nan                 | nan            |

## train pre-NGCC (NIST17+KpqC+ADDSIG) -> test NGCC, W=180: insufficient data (train 127, test 0)

## train pre-NGCC (NIST17+KpqC+ADDSIG) -> test NGCC, W=365: insufficient data (train 118, test 0)

## train NIST17 -> test ADDSIG 2023 (pre-AI era only), outcome = severe within 78 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  41 |       15 | 0.637 |    0.438 |    0.814 |   0.225 |          0.5  |        0.37 | nan                 | nan            |
| logistic, hard features only     |  41 |       15 | 0.838 |    0.67  |    0.969 |   0.159 |          1    |        0.37 | fail (1 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  41 |       15 | 0.831 |    0.64  |    0.971 |   0.152 |          1    |        0.37 | nan                 | nan            |
| gradient boosting, hard features |  41 |       15 | 0.836 |    0.664 |    0.959 |   0.258 |          0.88 |        0.37 | nan                 | nan            |
| gradient boosting, all features  |  41 |       15 | 0.779 |    0.584 |    0.937 |   0.244 |          0.88 |        0.37 | nan                 | nan            |

## train NIST17 -> test ADDSIG 2023 (pre-AI era only), outcome = severe within 180 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  41 |       16 | 0.689 |    0.513 |    0.852 |   0.229 |          0.62 |        0.39 | nan                 | nan            |
| logistic, hard features only     |  41 |       16 | 0.832 |    0.642 |    0.967 |   0.146 |          1    |        0.39 | pass (1 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  41 |       16 | 0.818 |    0.663 |    0.952 |   0.155 |          1    |        0.39 | nan                 | nan            |
| gradient boosting, hard features |  41 |       16 | 0.82  |    0.652 |    0.954 |   0.223 |          0.88 |        0.39 | nan                 | nan            |
| gradient boosting, all features  |  41 |       16 | 0.795 |    0.64  |    0.929 |   0.206 |          0.88 |        0.39 | nan                 | nan            |

## train NIST17 -> test ADDSIG 2023 (pre-AI era only), outcome = severe within 365 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  39 |       19 | 0.555 |    0.362 |    0.719 |   0.248 |          0.57 |        0.49 | nan                 | nan            |
| logistic, hard features only     |  39 |       19 | 0.811 |    0.666 |    0.934 |   0.187 |          1    |        0.49 | fail (2 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  39 |       19 | 0.832 |    0.655 |    0.957 |   0.182 |          1    |        0.49 | nan                 | nan            |
| gradient boosting, hard features |  39 |       19 | 0.796 |    0.627 |    0.929 |   0.247 |          1    |        0.49 | nan                 | nan            |
| gradient boosting, all features  |  39 |       19 | 0.789 |    0.653 |    0.923 |   0.23  |          1    |        0.49 | nan                 | nan            |

Calibration (logistic, all features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  22 |   0.08 |  0.23 |
| (0.2, 0.4]    |   5 |   0.27 |  0.4  |
| (0.4, 0.6]    |   4 |   0.51 |  1    |
| (0.6, 0.8]    |   4 |   0.7  |  1    |
| (0.8, 1.0]    |   4 |   0.88 |  1    |

Calibration (logistic, hard features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  14 |   0.09 |  0.21 |
| (0.2, 0.4]    |  12 |   0.29 |  0.42 |
| (0.4, 0.6]    |   3 |   0.45 |  0.33 |
| (0.6, 0.8]    |   6 |   0.69 |  1    |
| (0.8, 1.0]    |   4 |   0.87 |  1    |
Standardised logistic coefficients (hard features; + = more likely broken):
```
num__n_institutions                     -0.61
cat__has_constant_time_impl_claim_yes   -0.58
cat__has_security_proof_yes             -0.51
cat__family_lattice                     -0.49
cat__family_other                       -0.38
cat__structure_module                   -0.37
num__assumption_age_years               -0.33
num__n_parameter_sets                   -0.29
cat__structure_rank                      0.23
num__n_authors                           0.25
cat__has_security_proof_no               0.35
cat__has_constant_time_impl_claim_no     0.43
cat__family_code                         0.45
cat__family_infrequent_sklearn           0.46
cat__proof_model_none                    0.50
cat__structure_other                     0.74
```

## Paired bootstrap, AUC(hard) - AUC(family-only), primary 365-day cell
difference 0.237, 95% CI [0.045, 0.425], share of replicates <= 0: 0.0050

## Permutation null (training labels shuffled 300x), primary 365-day cell, hard features
observed AUC 0.866; null 95th percentile 0.724, 99th 0.800; permutation p <= 0.0033 (floor 1/301)

## Cox with submission-time features: train NIST17+KpqC, test ADDSIG+NGCC concordance = 0.586
```
                                      exp(coef)      p
covariate                                             
has_constant_time_impl_claim_yes          0.627  0.052
structure_other                           1.697  0.096
proof_model_none                          1.614  0.116
has_constant_time_impl_claim_unknown      2.567  0.120
structure_module                          0.565  0.157
has_security_proof_yes                    0.727  0.217
family_lattice                            0.736  0.251
n_institutions                            0.951  0.284
family_symmetric                          2.188  0.299
structure_ntru                            0.703  0.394
structure_hfe                             0.627  0.415
structure_qc-mdpc                         0.570  0.426
```


## Robustness: high/medium-confidence features only (138 schemes)

### train<2023 -> test 2023+, W=365
| model         |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate |
|:--------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|
| family-only   |  31 |       12 | 0.537 |    0.328 |    0.746 |   0.247 |          0.5  |        0.39 |
| logistic hard |  31 |       12 | 0.798 |    0.618 |    0.949 |   0.173 |          0.83 |        0.39 |

### train NIST17 -> test ADDSIG, W=365
| model         |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate |
|:--------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|
| family-only   |  31 |       12 | 0.581 |    0.346 |    0.798 |   0.251 |          0.5  |        0.39 |
| logistic hard |  31 |       12 | 0.759 |    0.562 |    0.921 |   0.182 |          0.83 |        0.39 |
