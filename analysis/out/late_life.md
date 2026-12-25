# Late-life hazard (age > 2.0 y), per scheme-year

Exact Poisson two-sided 95% CI (upper limit = 97.5% quantile) and Jeffreys Gamma(e + 1/2, T) posterior.

| event set | population | events | scheme-years | rate | exact 95% CI | Jeffreys mean | Jeffreys 95% CrI |
|---|---|---:|---:|---:|---|---:|---|
| strong | all families | 5 | 79.6 | 0.063 | [0.020, 0.147] | 0.069 | [0.024, 0.138] |
| strong | structured lattice | 1 | 35.1 | 0.029 | [0.001, 0.159] | 0.043 | [0.003, 0.133] |
| strong | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

| all | all families | 12 | 46.5 | 0.258 | [0.133, 0.451] | 0.269 | [0.141, 0.437] |
| all | structured lattice | 2 | 24.6 | 0.081 | [0.010, 0.293] | 0.101 | [0.017, 0.260] |
| all | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 1 | 11.2 | 0.089 | [0.002, 0.497] | 0.134 | [0.010, 0.417] |
| all | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all): addsig-sqisign (isogeny, 3.01 y); addsig-hawk (lattice-structured, 3.03 y); addsig-mqom (symmetric, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-dilithium (lattice-structured, 3.13 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| all_harmonised | all families | 12 | 48.5 | 0.247 | [0.128, 0.432] | 0.258 | [0.135, 0.419] |
| all_harmonised | structured lattice | 2 | 26.7 | 0.075 | [0.009, 0.271] | 0.094 | [0.016, 0.241] |
| all_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 1 | 13.2 | 0.076 | [0.002, 0.421] | 0.113 | [0.008, 0.353] |
| all_harmonised | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all_harmonised): addsig-sqisign (isogeny, 3.01 y); addsig-hawk (lattice-structured, 3.03 y); addsig-mqom (symmetric, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-dilithium (lattice-structured, 3.13 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| strong_harmonised | all families | 5 | 79.6 | 0.063 | [0.020, 0.147] | 0.069 | [0.024, 0.138] |
| strong_harmonised | structured lattice | 1 | 35.1 | 0.029 | [0.001, 0.159] | 0.043 | [0.003, 0.133] |
| strong_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong_harmonised | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong_harmonised): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

## Sensitivity: consistent coding of NIST IR 8413 re-estimates (all-severe definition)

| coding | population | events | scheme-years | rate | exact 95% CI |
|---|---|---:|---:|---:|---|
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice | 2 | 24.6 | 0.081 | [0.010, 0.293] |
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families | 12 | 46.5 | 0.258 | [0.133, 0.451] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice | 4 | 19.7 | 0.203 | [0.055, 0.520] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | all families | 14 | 41.6 | 0.337 | [0.184, 0.565] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice | 2 | 24.6 | 0.081 | [0.010, 0.293] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families | 11 | 49.3 | 0.223 | [0.111, 0.399] |

Exported: {"strong_point": 0.0285, "strong_upper95": 0.1588, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "pooled_all_families": 0.2579, "all_point": 0.0812, "all_upper95": 0.2933, "all_jeffreys": {"shape": 2.5, "exposure": 24.637, "mean": 0.1015}, "all_harmonised_point": 0.075, "all_harmonised_upper95": 0.2711, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.653, "mean": 0.0938}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}}