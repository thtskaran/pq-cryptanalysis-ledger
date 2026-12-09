# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point_rho0.7 = 0.0285/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.0285, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.30091624671242556, 0.383012887224095, 0.42698220678082066, 0.47412623084286576, 0.4882107378851197, 0.5120202616946434, 0.5614105055970828, 0.6140785582651356, 0.6140785582651356, 0.6443815885681659, 0.6443815885681659, 0.6443815885681659, 0.6878598494377313, 0.6878598494377313, 0.6878598494377313, 0.7545265161043981, 0.7545265161043981, 0.7545265161043981, 0.8795265161043981, 0.8795265161043981, 0.8795265161043981, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.0285/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.7

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.149 |                 0.045 |          0.106 |                    0.033 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.228 |                 0.108 |          0.174 |                    0.085 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.356 |                 0.247 |          0.291 |                    0.206 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.618 |                 0.573 |          0.55  |                    0.511 |
| ('global_bank', 2)         |       0.195 |     0.148 |                 0.056 |          0.109 |                    0.045 |
| ('global_bank', 5)         |       0.344 |     0.234 |                 0.131 |          0.187 |                    0.111 |
| ('global_bank', 10)        |       0.579 |     0.381 |                 0.288 |          0.324 |                    0.252 |
| ('global_bank', 25)        |       0.9   |     0.658 |                 0.62  |          0.598 |                    0.566 |
| ('india_fintech_pa', 2)    |       0.195 |     0.148 |                 0.057 |          0.109 |                    0.046 |
| ('india_fintech_pa', 5)    |       0.344 |     0.234 |                 0.132 |          0.187 |                    0.112 |
| ('india_fintech_pa', 10)   |       0.579 |     0.382 |                 0.29  |          0.326 |                    0.254 |
| ('india_fintech_pa', 25)   |       0.9   |     0.66  |                 0.622 |          0.6   |                    0.568 |
| ('india_gov_central', 2)   |       0.195 |     0.15  |                 0.088 |          0.122 |                    0.079 |
| ('india_gov_central', 5)   |       0.344 |     0.257 |                 0.189 |          0.223 |                    0.173 |
| ('india_gov_central', 10)  |       0.579 |     0.438 |                 0.379 |          0.399 |                    0.353 |
| ('india_gov_central', 25)  |       0.9   |     0.739 |                 0.716 |          0.699 |                    0.678 |
| ('india_gov_state', 2)     |       0.195 |     0.16  |                 0.123 |          0.142 |                    0.117 |
| ('india_gov_state', 5)     |       0.344 |     0.285 |                 0.247 |          0.264 |                    0.236 |
| ('india_gov_state', 10)    |       0.579 |     0.493 |                 0.46  |          0.469 |                    0.444 |
| ('india_gov_state', 25)    |       0.9   |     0.808 |                 0.795 |          0.784 |                    0.773 |
| ('india_private_bank', 2)  |       0.195 |     0.147 |                 0.059 |          0.109 |                    0.048 |
| ('india_private_bank', 5)  |       0.344 |     0.236 |                 0.137 |          0.189 |                    0.117 |
| ('india_private_bank', 10) |       0.579 |     0.386 |                 0.298 |          0.332 |                    0.263 |
| ('india_private_bank', 25) |       0.9   |     0.667 |                 0.631 |          0.61  |                    0.578 |
| ('india_psu_bank', 2)      |       0.195 |     0.152 |                 0.098 |          0.127 |                    0.09  |
| ('india_psu_bank', 5)      |       0.344 |     0.264 |                 0.206 |          0.234 |                    0.192 |
| ('india_psu_bank', 10)     |       0.579 |     0.455 |                 0.404 |          0.42  |                    0.381 |
| ('india_psu_bank', 25)     |       0.9   |     0.761 |                 0.741 |          0.726 |                    0.708 |
| ('india_self_hosted', 2)   |       0.195 |     0.158 |                 0.118 |          0.139 |                    0.112 |
| ('india_self_hosted', 5)   |       0.344 |     0.281 |                 0.239 |          0.259 |                    0.228 |
| ('india_self_hosted', 10)  |       0.579 |     0.486 |                 0.451 |          0.461 |                    0.433 |
| ('india_self_hosted', 25)  |       0.9   |     0.8   |                 0.786 |          0.774 |                    0.762 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.281 |                 0.08  |          0.217 |                    0.063 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.394 |                 0.175 |          0.325 |                    0.148 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.554 |                 0.369 |          0.486 |                    0.327 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.827 |                 0.762 |          0.787 |                    0.725 |
| ('global_bank', 2)         |       0.195 |     0.265 |                 0.089 |          0.208 |                    0.073 |
| ('global_bank', 5)         |       0.344 |     0.381 |                 0.193 |          0.321 |                    0.168 |
| ('global_bank', 10)        |       0.579 |     0.553 |                 0.396 |          0.494 |                    0.36  |
| ('global_bank', 25)        |       0.9   |     0.838 |                 0.783 |          0.803 |                    0.752 |
| ('india_fintech_pa', 2)    |       0.195 |     0.265 |                 0.089 |          0.208 |                    0.074 |
| ('india_fintech_pa', 5)    |       0.344 |     0.38  |                 0.193 |          0.32  |                    0.169 |
| ('india_fintech_pa', 10)   |       0.579 |     0.553 |                 0.398 |          0.494 |                    0.361 |
| ('india_fintech_pa', 25)   |       0.9   |     0.838 |                 0.784 |          0.804 |                    0.753 |
| ('india_gov_central', 2)   |       0.195 |     0.235 |                 0.114 |          0.194 |                    0.101 |
| ('india_gov_central', 5)   |       0.344 |     0.359 |                 0.235 |          0.317 |                    0.216 |
| ('india_gov_central', 10)  |       0.579 |     0.555 |                 0.456 |          0.515 |                    0.43  |
| ('india_gov_central', 25)  |       0.9   |     0.859 |                 0.825 |          0.836 |                    0.804 |
| ('india_gov_state', 2)     |       0.195 |     0.213 |                 0.141 |          0.188 |                    0.133 |
| ('india_gov_state', 5)     |       0.344 |     0.347 |                 0.277 |          0.322 |                    0.265 |
| ('india_gov_state', 10)    |       0.579 |     0.562 |                 0.508 |          0.539 |                    0.492 |
| ('india_gov_state', 25)    |       0.9   |     0.877 |                 0.859 |          0.864 |                    0.847 |
| ('india_private_bank', 2)  |       0.195 |     0.262 |                 0.091 |          0.206 |                    0.075 |
| ('india_private_bank', 5)  |       0.344 |     0.377 |                 0.197 |          0.319 |                    0.172 |
| ('india_private_bank', 10) |       0.579 |     0.553 |                 0.403 |          0.496 |                    0.367 |
| ('india_private_bank', 25) |       0.9   |     0.84  |                 0.788 |          0.807 |                    0.758 |
| ('india_psu_bank', 2)      |       0.195 |     0.227 |                 0.121 |          0.191 |                    0.11  |
| ('india_psu_bank', 5)      |       0.344 |     0.354 |                 0.248 |          0.318 |                    0.231 |
| ('india_psu_bank', 10)     |       0.579 |     0.557 |                 0.472 |          0.522 |                    0.449 |
| ('india_psu_bank', 25)     |       0.9   |     0.865 |                 0.836 |          0.845 |                    0.818 |
| ('india_self_hosted', 2)   |       0.195 |     0.215 |                 0.138 |          0.188 |                    0.128 |
| ('india_self_hosted', 5)   |       0.344 |     0.348 |                 0.272 |          0.321 |                    0.259 |
| ('india_self_hosted', 10)  |       0.579 |     0.561 |                 0.502 |          0.536 |                    0.484 |
| ('india_self_hosted', 25)  |       0.9   |     0.875 |                 0.855 |          0.861 |                    0.842 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.595 |                 0.155 |          0.544 |                    0.145 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.716 |                 0.297 |          0.679 |                    0.285 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.847 |                 0.544 |          0.829 |                    0.533 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.974 |                 0.895 |          0.973 |                    0.894 |
| ('global_bank', 2)         |       0.195 |     0.541 |                 0.158 |          0.498 |                    0.149 |
| ('global_bank', 5)         |       0.344 |     0.659 |                 0.303 |          0.629 |                    0.292 |
| ('global_bank', 10)        |       0.579 |     0.803 |                 0.55  |          0.788 |                    0.541 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.896 |          0.961 |                    0.895 |
| ('india_fintech_pa', 2)    |       0.195 |     0.539 |                 0.159 |          0.496 |                    0.149 |
| ('india_fintech_pa', 5)    |       0.344 |     0.656 |                 0.303 |          0.627 |                    0.293 |
| ('india_fintech_pa', 10)   |       0.579 |     0.801 |                 0.55  |          0.786 |                    0.541 |
| ('india_fintech_pa', 25)   |       0.9   |     0.961 |                 0.896 |          0.96  |                    0.895 |
| ('india_gov_central', 2)   |       0.195 |     0.425 |                 0.168 |          0.398 |                    0.161 |
| ('india_gov_central', 5)   |       0.344 |     0.545 |                 0.317 |          0.527 |                    0.309 |
| ('india_gov_central', 10)  |       0.579 |     0.718 |                 0.561 |          0.71  |                    0.556 |
| ('india_gov_central', 25)  |       0.9   |     0.938 |                 0.898 |          0.938 |                    0.897 |
| ('india_gov_state', 2)     |       0.195 |     0.326 |                 0.179 |          0.312 |                    0.174 |
| ('india_gov_state', 5)     |       0.344 |     0.454 |                 0.329 |          0.445 |                    0.325 |
| ('india_gov_state', 10)    |       0.579 |     0.654 |                 0.57  |          0.65  |                    0.567 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.92  |                    0.899 |
| ('india_private_bank', 2)  |       0.195 |     0.528 |                 0.159 |          0.487 |                    0.15  |
| ('india_private_bank', 5)  |       0.344 |     0.646 |                 0.304 |          0.617 |                    0.294 |
| ('india_private_bank', 10) |       0.579 |     0.792 |                 0.551 |          0.779 |                    0.543 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.958 |                    0.895 |
| ('india_psu_bank', 2)      |       0.195 |     0.394 |                 0.171 |          0.371 |                    0.165 |
| ('india_psu_bank', 5)      |       0.344 |     0.515 |                 0.32  |          0.5   |                    0.314 |
| ('india_psu_bank', 10)     |       0.579 |     0.697 |                 0.564 |          0.69  |                    0.56  |
| ('india_psu_bank', 25)     |       0.9   |     0.933 |                 0.898 |          0.932 |                    0.898 |
| ('india_self_hosted', 2)   |       0.195 |     0.337 |                 0.177 |          0.322 |                    0.173 |
| ('india_self_hosted', 5)   |       0.344 |     0.464 |                 0.327 |          0.454 |                    0.323 |
| ('india_self_hosted', 10)  |       0.579 |     0.661 |                 0.569 |          0.657 |                    0.566 |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.899 |          0.922 |                    0.898 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.595 |  0.594 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.281 |  0.265 |
| ('cdn_fronted_web', 2, 'none')                    |   0.149 |  0.128 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.716 |  0.716 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.394 |  0.382 |
| ('cdn_fronted_web', 5, 'none')                    |   0.228 |  0.209 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.847 |  0.847 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.554 |  0.545 |
| ('cdn_fronted_web', 10, 'none')                   |   0.356 |  0.339 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.974 |  0.974 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.827 |  0.824 |
| ('cdn_fronted_web', 25, 'none')                   |   0.618 |  0.608 |
| ('global_bank', 2, 'measured_early_life')         |   0.541 |  0.54  |
| ('global_bank', 2, 'moderate')                    |   0.265 |  0.251 |
| ('global_bank', 2, 'none')                        |   0.148 |  0.128 |
| ('global_bank', 5, 'measured_early_life')         |   0.659 |  0.659 |
| ('global_bank', 5, 'moderate')                    |   0.381 |  0.37  |
| ('global_bank', 5, 'none')                        |   0.234 |  0.217 |
| ('global_bank', 10, 'measured_early_life')        |   0.803 |  0.802 |
| ('global_bank', 10, 'moderate')                   |   0.553 |  0.545 |
| ('global_bank', 10, 'none')                       |   0.381 |  0.366 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.838 |  0.834 |
| ('global_bank', 25, 'none')                       |   0.658 |  0.648 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.539 |  0.538 |
| ('india_fintech_pa', 2, 'moderate')               |   0.265 |  0.25  |
| ('india_fintech_pa', 2, 'none')                   |   0.148 |  0.128 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.656 |  0.656 |
| ('india_fintech_pa', 5, 'moderate')               |   0.38  |  0.369 |
| ('india_fintech_pa', 5, 'none')                   |   0.234 |  0.218 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.801 |  0.801 |
| ('india_fintech_pa', 10, 'moderate')              |   0.553 |  0.545 |
| ('india_fintech_pa', 10, 'none')                  |   0.382 |  0.367 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.961 |  0.961 |
| ('india_fintech_pa', 25, 'moderate')              |   0.838 |  0.835 |
| ('india_fintech_pa', 25, 'none')                  |   0.66  |  0.65  |
| ('india_gov_central', 2, 'measured_early_life')   |   0.425 |  0.425 |
| ('india_gov_central', 2, 'moderate')              |   0.235 |  0.225 |
| ('india_gov_central', 2, 'none')                  |   0.15  |  0.136 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.545 |  0.545 |
| ('india_gov_central', 5, 'moderate')              |   0.359 |  0.351 |
| ('india_gov_central', 5, 'none')                  |   0.257 |  0.244 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.718 |  0.718 |
| ('india_gov_central', 10, 'moderate')             |   0.555 |  0.549 |
| ('india_gov_central', 10, 'none')                 |   0.438 |  0.428 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.938 |  0.938 |
| ('india_gov_central', 25, 'moderate')             |   0.859 |  0.857 |
| ('india_gov_central', 25, 'none')                 |   0.739 |  0.732 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.326 |  0.326 |
| ('india_gov_state', 2, 'moderate')                |   0.213 |  0.207 |
| ('india_gov_state', 2, 'none')                    |   0.16  |  0.152 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.454 |  0.454 |
| ('india_gov_state', 5, 'moderate')                |   0.347 |  0.342 |
| ('india_gov_state', 5, 'none')                    |   0.285 |  0.278 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.654 |  0.654 |
| ('india_gov_state', 10, 'moderate')               |   0.562 |  0.559 |
| ('india_gov_state', 10, 'none')                   |   0.493 |  0.486 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.877 |  0.875 |
| ('india_gov_state', 25, 'none')                   |   0.808 |  0.803 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.528 |  0.527 |
| ('india_private_bank', 2, 'moderate')             |   0.262 |  0.248 |
| ('india_private_bank', 2, 'none')                 |   0.147 |  0.128 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.646 |  0.645 |
| ('india_private_bank', 5, 'moderate')             |   0.377 |  0.367 |
| ('india_private_bank', 5, 'none')                 |   0.236 |  0.219 |
| ('india_private_bank', 10, 'measured_early_life') |   0.792 |  0.792 |
| ('india_private_bank', 10, 'moderate')            |   0.553 |  0.544 |
| ('india_private_bank', 10, 'none')                |   0.386 |  0.372 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.84  |  0.837 |
| ('india_private_bank', 25, 'none')                |   0.667 |  0.658 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.394 |  0.394 |
| ('india_psu_bank', 2, 'moderate')                 |   0.227 |  0.219 |
| ('india_psu_bank', 2, 'none')                     |   0.152 |  0.14  |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.515 |  0.515 |
| ('india_psu_bank', 5, 'moderate')                 |   0.354 |  0.347 |
| ('india_psu_bank', 5, 'none')                     |   0.264 |  0.254 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.697 |  0.697 |
| ('india_psu_bank', 10, 'moderate')                |   0.557 |  0.552 |
| ('india_psu_bank', 10, 'none')                    |   0.455 |  0.445 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.932 |
| ('india_psu_bank', 25, 'moderate')                |   0.865 |  0.863 |
| ('india_psu_bank', 25, 'none')                    |   0.761 |  0.755 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.337 |  0.337 |
| ('india_self_hosted', 2, 'moderate')              |   0.215 |  0.209 |
| ('india_self_hosted', 2, 'none')                  |   0.158 |  0.149 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.464 |  0.464 |
| ('india_self_hosted', 5, 'moderate')              |   0.348 |  0.343 |
| ('india_self_hosted', 5, 'none')                  |   0.281 |  0.273 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.661 |  0.661 |
| ('india_self_hosted', 10, 'moderate')             |   0.561 |  0.557 |
| ('india_self_hosted', 10, 'none')                 |   0.486 |  0.479 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.875 |  0.873 |
| ('india_self_hosted', 25, 'none')                 |   0.8   |  0.795 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.3   |          0.711 |
| ('cdn_fronted_web', 5)     |                 0.473 |          0.764 |
| ('cdn_fronted_web', 10)    |                 0.693 |          0.819 |
| ('cdn_fronted_web', 25)    |                 0.927 |          0.889 |
| ('global_bank', 2)         |                 0.38  |          0.737 |
| ('global_bank', 5)         |                 0.561 |          0.796 |
| ('global_bank', 10)        |                 0.757 |          0.852 |
| ('global_bank', 25)        |                 0.942 |          0.909 |
| ('india_fintech_pa', 2)    |                 0.384 |          0.738 |
| ('india_fintech_pa', 5)    |                 0.565 |          0.798 |
| ('india_fintech_pa', 10)   |                 0.76  |          0.853 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.91  |
| ('india_gov_central', 2)   |                 0.584 |          0.812 |
| ('india_gov_central', 5)   |                 0.736 |          0.869 |
| ('india_gov_central', 10)  |                 0.866 |          0.911 |
| ('india_gov_central', 25)  |                 0.968 |          0.945 |
| ('india_gov_state', 2)     |                 0.771 |          0.889 |
| ('india_gov_state', 5)     |                 0.865 |          0.927 |
| ('india_gov_state', 10)    |                 0.934 |          0.952 |
| ('india_gov_state', 25)    |                 0.984 |          0.97  |
| ('india_private_bank', 2)  |                 0.398 |          0.743 |
| ('india_private_bank', 5)  |                 0.58  |          0.803 |
| ('india_private_bank', 10) |                 0.771 |          0.859 |
| ('india_private_bank', 25) |                 0.946 |          0.914 |
| ('india_psu_bank', 2)      |                 0.642 |          0.835 |
| ('india_psu_bank', 5)      |                 0.779 |          0.887 |
| ('india_psu_bank', 10)     |                 0.889 |          0.925 |
| ('india_psu_bank', 25)     |                 0.974 |          0.954 |
| ('india_self_hosted', 2)   |                 0.749 |          0.879 |
| ('india_self_hosted', 5)   |                 0.852 |          0.92  |
| ('india_self_hosted', 10)  |                 0.927 |          0.948 |
| ('india_self_hosted', 25)  |                 0.982 |          0.968 |
