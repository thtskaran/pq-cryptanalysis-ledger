# Predicting breaks: temporal validation

Schemes with features: 209 / 211 have n_authors; 208 have assumption_age.

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 78 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts     |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:-----------------|
| family-only baseline             | 125 |       69 | 0.568 |    0.462 |    0.671 |   0.265 |          0.76 |        0.55 | nan                 | nan              |
| logistic, hard features only     | 125 |       69 | 0.702 |    0.618 |    0.792 |   0.334 |          0.88 |        0.55 | fail (3 bins n>=10) | NGCC+NIST-ADDSIG |
| logistic, all features           | 125 |       69 | 0.704 |    0.615 |    0.802 |   0.281 |          0.76 |        0.55 | nan                 | nan              |
| gradient boosting, hard features | 125 |       69 | 0.648 |    0.554 |    0.744 |   0.43  |          0.72 |        0.55 | nan                 | nan              |
| gradient boosting, all features  | 125 |       69 | 0.675 |    0.589 |    0.775 |   0.417 |          0.76 |        0.55 | nan                 | nan              |

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 180 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  41 |       16 | 0.656 |    0.472 |    0.812 |   0.232 |          0.62 |        0.39 | nan                 | nan            |
| logistic, hard features only     |  41 |       16 | 0.81  |    0.657 |    0.953 |   0.15  |          1    |        0.39 | fail (1 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  41 |       16 | 0.795 |    0.582 |    0.938 |   0.157 |          1    |        0.39 | nan                 | nan            |
| gradient boosting, hard features |  41 |       16 | 0.735 |    0.557 |    0.88  |   0.241 |          0.62 |        0.39 | nan                 | nan            |
| gradient boosting, all features  |  41 |       16 | 0.773 |    0.583 |    0.928 |   0.217 |          0.88 |        0.39 | nan                 | nan            |

## train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC), outcome = severe within 365 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  39 |       20 | 0.583 |    0.398 |    0.766 |   0.254 |          0.57 |        0.51 | nan                 | nan            |
| logistic, hard features only     |  39 |       20 | 0.803 |    0.645 |    0.922 |   0.187 |          1    |        0.51 | fail (2 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  39 |       20 | 0.834 |    0.689 |    0.942 |   0.189 |          1    |        0.51 | nan                 | nan            |
| gradient boosting, hard features |  39 |       20 | 0.668 |    0.464 |    0.842 |   0.266 |          0.86 |        0.51 | nan                 | nan            |
| gradient boosting, all features  |  39 |       20 | 0.753 |    0.567 |    0.907 |   0.229 |          1    |        0.51 | nan                 | nan            |

Calibration (logistic, all features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  15 |   0.09 |  0.27 |
| (0.2, 0.4]    |  10 |   0.31 |  0.3  |
| (0.4, 0.6]    |   7 |   0.52 |  0.86 |
| (0.6, 0.8]    |   4 |   0.69 |  1    |
| (0.8, 1.0]    |   3 |   0.88 |  1    |

Calibration (logistic, hard features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |   8 |   0.13 |  0.12 |
| (0.2, 0.4]    |  12 |   0.3  |  0.42 |
| (0.4, 0.6]    |  10 |   0.48 |  0.5  |
| (0.6, 0.8]    |   7 |   0.7  |  1    |
| (0.8, 1.0]    |   2 |   0.88 |  1    |
Standardised logistic coefficients (hard features; + = more likely broken):
```
cat__has_constant_time_impl_claim_yes       -0.73
num__n_institutions                         -0.64
cat__structure_goppa                        -0.47
cat__family_other                           -0.40
cat__structure_module                       -0.36
cat__has_security_proof_yes                 -0.34
cat__structure_unstructured                 -0.33
num__spec_pages                             -0.28
cat__has_security_proof_no                   0.28
cat__has_constant_time_impl_claim_no         0.31
cat__structure_ring                          0.34
cat__structure_rank                          0.39
cat__proof_model_none                        0.41
cat__has_constant_time_impl_claim_unknown    0.42
cat__family_code                             0.45
cat__structure_other                         0.56
```

## train pre-NGCC (NIST17+KpqC+ADDSIG) -> test NGCC, outcome = severe within 78 days
| model                            |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate | calib_gate          | test_cohorts   |
|:---------------------------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|:--------------------|:---------------|
| family-only baseline             |  84 |       54 | 0.601 |    0.478 |    0.718 |   0.27  |          0.94 |        0.64 | nan                 | nan            |
| logistic, hard features only     |  84 |       54 | 0.68  |    0.558 |    0.806 |   0.375 |          0.88 |        0.64 | fail (3 bins n>=10) | NGCC           |
| logistic, all features           |  84 |       54 | 0.678 |    0.565 |    0.796 |   0.333 |          0.88 |        0.64 | nan                 | nan            |
| gradient boosting, hard features |  84 |       54 | 0.598 |    0.476 |    0.707 |   0.505 |          0.69 |        0.64 | nan                 | nan            |
| gradient boosting, all features  |  84 |       54 | 0.619 |    0.497 |    0.744 |   0.479 |          0.69 |        0.64 | nan                 | nan            |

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
| family-only baseline             |  39 |       20 | 0.509 |    0.313 |    0.666 |   0.262 |          0.57 |        0.51 | nan                 | nan            |
| logistic, hard features only     |  39 |       20 | 0.784 |    0.622 |    0.913 |   0.207 |          1    |        0.51 | fail (2 bins n>=10) | NIST-ADDSIG    |
| logistic, all features           |  39 |       20 | 0.811 |    0.642 |    0.942 |   0.203 |          1    |        0.51 | nan                 | nan            |
| gradient boosting, hard features |  39 |       20 | 0.77  |    0.603 |    0.901 |   0.269 |          1    |        0.51 | nan                 | nan            |
| gradient boosting, all features  |  39 |       20 | 0.761 |    0.609 |    0.904 |   0.254 |          1    |        0.51 | nan                 | nan            |

Calibration (logistic, all features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  22 |   0.08 |  0.27 |
| (0.2, 0.4]    |   5 |   0.27 |  0.4  |
| (0.4, 0.6]    |   4 |   0.51 |  1    |
| (0.6, 0.8]    |   4 |   0.7  |  1    |
| (0.8, 1.0]    |   4 |   0.88 |  1    |

Calibration (logistic, hard features):
| bin           |   n |   pred |   obs |
|:--------------|----:|-------:|------:|
| (-0.001, 0.2] |  14 |   0.09 |  0.29 |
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
difference 0.220, 95% CI [0.020, 0.413], share of replicates <= 0: 0.0150

## Permutation null (training labels shuffled 300x), primary 365-day cell, hard features
observed AUC 0.803; null 95th percentile 0.737, 99th 0.789; permutation p <= 0.0100 (floor 1/301)

## Cox with submission-time features: train NIST17+KpqC, test ADDSIG+NGCC concordance = 0.592
```
                                      exp(coef)      p
covariate                                             
has_constant_time_impl_claim_yes          0.591  0.028
has_constant_time_impl_claim_unknown      2.629  0.113
structure_other                           1.634  0.121
proof_model_none                          1.587  0.129
structure_ntru                            0.643  0.280
has_security_proof_yes                    0.764  0.296
structure_hfe                             0.575  0.332
spec_pages                                0.994  0.382
n_institutions                            0.961  0.383
structure_qc-mdpc                         0.541  0.385
structure_module                          0.714  0.387
family_symmetric                          1.897  0.388
```


## Robustness: high/medium-confidence features only (138 schemes)

### train<2023 -> test 2023+, W=365
| model         |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate |
|:--------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|
| family-only   |  31 |       13 | 0.476 |    0.254 |    0.663 |   0.264 |          0.5  |        0.42 |
| logistic hard |  31 |       13 | 0.726 |    0.535 |    0.908 |   0.199 |          0.83 |        0.42 |

### train NIST17 -> test ADDSIG, W=365
| model         |   n |   events |   AUC |   AUC_lo |   AUC_hi |   Brier |   prec@top20% |   base_rate |
|:--------------|----:|---------:|------:|---------:|---------:|--------:|--------------:|------------:|
| family-only   |  31 |       13 | 0.519 |    0.298 |    0.722 |   0.267 |          0.5  |        0.42 |
| logistic hard |  31 |       13 | 0.726 |    0.526 |    0.891 |   0.204 |          0.83 |        0.42 |
