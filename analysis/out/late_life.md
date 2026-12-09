# Late-life hazard (age > 2.0 y), per scheme-year

Exact Poisson two-sided 95% CI (upper limit = 97.5% quantile) and Jeffreys Gamma(e + 1/2, T) posterior.

| event set | population | events | scheme-years | rate | exact 95% CI | Jeffreys mean | Jeffreys 95% CrI |
|---|---|---:|---:|---:|---|---:|---|
| strong | all families | 5 | 79.6 | 0.063 | [0.020, 0.147] | 0.069 | [0.024, 0.138] |
| strong | structured lattice | 1 | 35.1 | 0.029 | [0.001, 0.159] | 0.043 | [0.003, 0.133] |
| strong | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

| all | all families | 9 | 55.1 | 0.163 | [0.075, 0.310] | 0.172 | [0.081, 0.298] |
| all | structured lattice | 1 | 32.5 | 0.031 | [0.001, 0.172] | 0.046 | [0.003, 0.144] |
| all | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| all | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all): addsig-hawk (lattice-structured, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| all_harmonised | all families | 9 | 55.1 | 0.163 | [0.075, 0.310] | 0.172 | [0.081, 0.298] |
| all_harmonised | structured lattice | 1 | 32.5 | 0.031 | [0.001, 0.172] | 0.046 | [0.003, 0.144] |
| all_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| all_harmonised | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all_harmonised): addsig-hawk (lattice-structured, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| strong_harmonised | all families | 5 | 79.6 | 0.063 | [0.020, 0.147] | 0.069 | [0.024, 0.138] |
| strong_harmonised | structured lattice | 1 | 35.1 | 0.029 | [0.001, 0.159] | 0.043 | [0.003, 0.133] |
| strong_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong_harmonised | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong_harmonised): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

## Sensitivity: consistent coding of NIST IR 8413 re-estimates (all-severe definition)

| coding | population | events | scheme-years | rate | exact 95% CI |
|---|---|---:|---:|---:|---|
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice | 1 | 32.5 | 0.031 | [0.001, 0.172] |
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families | 9 | 55.1 | 0.163 | [0.075, 0.310] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice | 4 | 22.9 | 0.175 | [0.048, 0.448] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | all families | 12 | 45.5 | 0.264 | [0.136, 0.461] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice | 1 | 32.5 | 0.031 | [0.001, 0.172] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families | 8 | 57.9 | 0.138 | [0.060, 0.272] |

Exported: {"strong_point": 0.0285, "strong_upper95": 0.1588, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "pooled_all_families": 0.1633, "all_point": 0.0308, "all_upper95": 0.1715, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}}