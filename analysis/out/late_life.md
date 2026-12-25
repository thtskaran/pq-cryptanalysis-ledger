# Late-life hazard (age > 2.0 y), per scheme-year

Exact Poisson two-sided 95% CI (upper limit = 97.5% quantile) and Jeffreys Gamma(e + 1/2, T) posterior.

| event set | population | events | scheme-years | rate | exact 95% CI | Jeffreys mean | Jeffreys 95% CrI |
|---|---|---:|---:|---:|---|---:|---|
| strong | all families | 5 | 79.0 | 0.063 | [0.021, 0.148] | 0.070 | [0.024, 0.139] |
| strong | structured lattice | 1 | 34.5 | 0.029 | [0.001, 0.162] | 0.043 | [0.003, 0.136] |
| strong | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

| all | all families | 12 | 45.9 | 0.261 | [0.135, 0.456] | 0.272 | [0.143, 0.442] |
| all | structured lattice | 2 | 24.1 | 0.083 | [0.010, 0.300] | 0.104 | [0.017, 0.267] |
| all | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 1 | 11.2 | 0.089 | [0.002, 0.497] | 0.134 | [0.010, 0.417] |
| all | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all): addsig-sqisign (isogeny, 3.01 y); addsig-hawk (lattice-structured, 3.03 y); addsig-mqom (symmetric, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-dilithium (lattice-structured, 3.13 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| all_harmonised | all families | 12 | 48.0 | 0.250 | [0.129, 0.437] | 0.261 | [0.137, 0.424] |
| all_harmonised | structured lattice | 2 | 26.1 | 0.077 | [0.009, 0.277] | 0.096 | [0.016, 0.246] |
| all_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 1 | 13.2 | 0.076 | [0.002, 0.421] | 0.113 | [0.008, 0.353] |
| all_harmonised | structured-lattice KEMs | 0 | 14.8 | 0.000 | [0.000, 0.249] | 0.034 | [0.000, 0.170] |

Late events (all_harmonised): addsig-sqisign (isogeny, 3.01 y); addsig-hawk (lattice-structured, 3.03 y); addsig-mqom (symmetric, 3.03 y); addsig-uov (multivariate, 2.59 y); nist1-sike (isogeny, 4.54 y); nist1-bike (code, 5.38 y); nist1-classic-mceliece (code, 4.54 y); nist1-hqc (code, 2.37 y); nist1-dilithium (lattice-structured, 3.13 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 2.9 y); nist1-sphincsplus (hash, 3.14 y)

| strong_harmonised | all families | 5 | 79.0 | 0.063 | [0.021, 0.148] | 0.070 | [0.024, 0.139] |
| strong_harmonised | structured lattice | 1 | 34.5 | 0.029 | [0.001, 0.162] | 0.043 | [0.003, 0.136] |
| strong_harmonised | module LWE/SIS/LWR (ML-KEM/ML-DSA-like) | 0 | 19.1 | 0.000 | [0.000, 0.194] | 0.026 | [0.000, 0.132] |
| strong_harmonised | structured-lattice KEMs | 0 | 17.4 | 0.000 | [0.000, 0.212] | 0.029 | [0.000, 0.144] |

Late events (strong_harmonised): addsig-hawk (lattice-structured, 3.03 y); nist1-sike (isogeny, 4.61 y); nist1-bike (code, 5.38 y); nist1-rainbow (multivariate, 2.47 y); nist1-gemss (multivariate, 4.0 y)

## Sensitivity: consistent coding of NIST IR 8413 re-estimates (all-severe definition)

| coding | population | events | scheme-years | rate | exact 95% CI |
|---|---|---:|---:|---:|---|
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice | 2 | 24.1 | 0.083 | [0.010, 0.300] |
| as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families | 12 | 45.9 | 0.261 | [0.135, 0.456] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice | 4 | 19.1 | 0.209 | [0.057, 0.536] |
| all re-estimates severe (lattice MATZOV rows -> category-drop) | all families | 14 | 41.0 | 0.341 | [0.187, 0.573] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice | 2 | 24.1 | 0.083 | [0.010, 0.300] |
| all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families | 11 | 48.7 | 0.226 | [0.113, 0.404] |

Exported: {"strong_point": 0.029, "strong_upper95": 0.1615, "strong_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "pooled_all_families": 0.2612, "all_point": 0.0832, "all_upper95": 0.3004, "all_jeffreys": {"shape": 2.5, "exposure": 24.052, "mean": 0.1039}, "all_harmonised_point": 0.0767, "all_harmonised_upper95": 0.2771, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.068, "mean": 0.0959}, "strong_harmonised_point": 0.029, "strong_harmonised_upper95": 0.1615, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}}