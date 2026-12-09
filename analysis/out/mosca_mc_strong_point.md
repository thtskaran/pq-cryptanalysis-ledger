# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point = 0.0285/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.0285, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.30091624671242556, 0.383012887224095, 0.42698220678082066, 0.47412623084286576, 0.4882107378851197, 0.5120202616946434, 0.5614105055970828, 0.6140785582651356, 0.6140785582651356, 0.6443815885681659, 0.6443815885681659, 0.6443815885681659, 0.6878598494377313, 0.6878598494377313, 0.6878598494377313, 0.7545265161043981, 0.7545265161043981, 0.7545265161043981, 0.8795265161043981, 0.8795265161043981, 0.8795265161043981, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.0285/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.149 |                 0.045 |          0.033 |                    0.015 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.227 |                 0.108 |          0.074 |                    0.046 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.356 |                 0.247 |          0.166 |                    0.13  |
| ('cdn_fronted_web', 25)    |       0.9   |     0.618 |                 0.572 |          0.41  |                    0.384 |
| ('global_bank', 2)         |       0.195 |     0.148 |                 0.056 |          0.044 |                    0.028 |
| ('global_bank', 5)         |       0.344 |     0.234 |                 0.131 |          0.099 |                    0.075 |
| ('global_bank', 10)        |       0.579 |     0.38  |                 0.288 |          0.215 |                    0.185 |
| ('global_bank', 25)        |       0.9   |     0.657 |                 0.619 |          0.478 |                    0.457 |
| ('india_fintech_pa', 2)    |       0.195 |     0.147 |                 0.056 |          0.044 |                    0.029 |
| ('india_fintech_pa', 5)    |       0.344 |     0.234 |                 0.132 |          0.101 |                    0.076 |
| ('india_fintech_pa', 10)   |       0.579 |     0.381 |                 0.29  |          0.217 |                    0.187 |
| ('india_fintech_pa', 25)   |       0.9   |     0.659 |                 0.621 |          0.481 |                    0.46  |
| ('india_gov_central', 2)   |       0.195 |     0.149 |                 0.087 |          0.076 |                    0.065 |
| ('india_gov_central', 5)   |       0.344 |     0.255 |                 0.189 |          0.163 |                    0.146 |
| ('india_gov_central', 10)  |       0.579 |     0.437 |                 0.379 |          0.326 |                    0.306 |
| ('india_gov_central', 25)  |       0.9   |     0.738 |                 0.715 |          0.62  |                    0.606 |
| ('india_gov_state', 2)     |       0.195 |     0.159 |                 0.123 |          0.115 |                    0.108 |
| ('india_gov_state', 5)     |       0.344 |     0.283 |                 0.246 |          0.228 |                    0.218 |
| ('india_gov_state', 10)    |       0.579 |     0.491 |                 0.46  |          0.426 |                    0.415 |
| ('india_gov_state', 25)    |       0.9   |     0.806 |                 0.793 |          0.738 |                    0.731 |
| ('india_private_bank', 2)  |       0.195 |     0.147 |                 0.058 |          0.046 |                    0.031 |
| ('india_private_bank', 5)  |       0.344 |     0.235 |                 0.136 |          0.105 |                    0.081 |
| ('india_private_bank', 10) |       0.579 |     0.385 |                 0.298 |          0.227 |                    0.197 |
| ('india_private_bank', 25) |       0.9   |     0.666 |                 0.63  |          0.494 |                    0.474 |
| ('india_psu_bank', 2)      |       0.195 |     0.151 |                 0.097 |          0.087 |                    0.077 |
| ('india_psu_bank', 5)      |       0.344 |     0.263 |                 0.205 |          0.182 |                    0.167 |
| ('india_psu_bank', 10)     |       0.579 |     0.453 |                 0.404 |          0.356 |                    0.339 |
| ('india_psu_bank', 25)     |       0.9   |     0.76  |                 0.74  |          0.657 |                    0.646 |
| ('india_self_hosted', 2)   |       0.195 |     0.157 |                 0.118 |          0.109 |                    0.102 |
| ('india_self_hosted', 5)   |       0.344 |     0.279 |                 0.239 |          0.22  |                    0.209 |
| ('india_self_hosted', 10)  |       0.579 |     0.484 |                 0.45  |          0.414 |                    0.402 |
| ('india_self_hosted', 25)  |       0.9   |     0.798 |                 0.784 |          0.725 |                    0.717 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.281 |                 0.08  |          0.102 |                    0.035 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.393 |                 0.175 |          0.189 |                    0.095 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.553 |                 0.368 |          0.348 |                    0.244 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.827 |                 0.762 |          0.701 |                    0.649 |
| ('global_bank', 2)         |       0.195 |     0.265 |                 0.089 |          0.107 |                    0.047 |
| ('global_bank', 5)         |       0.344 |     0.379 |                 0.192 |          0.202 |                    0.12  |
| ('global_bank', 10)        |       0.579 |     0.552 |                 0.396 |          0.376 |                    0.287 |
| ('global_bank', 25)        |       0.9   |     0.837 |                 0.783 |          0.731 |                    0.687 |
| ('india_fintech_pa', 2)    |       0.195 |     0.264 |                 0.089 |          0.107 |                    0.048 |
| ('india_fintech_pa', 5)    |       0.344 |     0.379 |                 0.193 |          0.203 |                    0.121 |
| ('india_fintech_pa', 10)   |       0.579 |     0.552 |                 0.397 |          0.377 |                    0.289 |
| ('india_fintech_pa', 25)   |       0.9   |     0.837 |                 0.784 |          0.732 |                    0.688 |
| ('india_gov_central', 2)   |       0.195 |     0.233 |                 0.113 |          0.123 |                    0.08  |
| ('india_gov_central', 5)   |       0.344 |     0.357 |                 0.235 |          0.238 |                    0.181 |
| ('india_gov_central', 10)  |       0.579 |     0.554 |                 0.456 |          0.438 |                    0.381 |
| ('india_gov_central', 25)  |       0.9   |     0.858 |                 0.825 |          0.79  |                    0.762 |
| ('india_gov_state', 2)     |       0.195 |     0.211 |                 0.141 |          0.145 |                    0.119 |
| ('india_gov_state', 5)     |       0.344 |     0.345 |                 0.277 |          0.275 |                    0.242 |
| ('india_gov_state', 10)    |       0.579 |     0.56  |                 0.507 |          0.494 |                    0.462 |
| ('india_gov_state', 25)    |       0.9   |     0.876 |                 0.858 |          0.838 |                    0.823 |
| ('india_private_bank', 2)  |       0.195 |     0.261 |                 0.09  |          0.107 |                    0.05  |
| ('india_private_bank', 5)  |       0.344 |     0.376 |                 0.196 |          0.205 |                    0.126 |
| ('india_private_bank', 10) |       0.579 |     0.551 |                 0.403 |          0.382 |                    0.297 |
| ('india_private_bank', 25) |       0.9   |     0.839 |                 0.788 |          0.738 |                    0.696 |
| ('india_psu_bank', 2)      |       0.195 |     0.225 |                 0.121 |          0.129 |                    0.091 |
| ('india_psu_bank', 5)      |       0.344 |     0.352 |                 0.247 |          0.248 |                    0.199 |
| ('india_psu_bank', 10)     |       0.579 |     0.555 |                 0.472 |          0.455 |                    0.406 |
| ('india_psu_bank', 25)     |       0.9   |     0.864 |                 0.835 |          0.806 |                    0.782 |
| ('india_self_hosted', 2)   |       0.195 |     0.213 |                 0.137 |          0.142 |                    0.113 |
| ('india_self_hosted', 5)   |       0.344 |     0.346 |                 0.271 |          0.27  |                    0.235 |
| ('india_self_hosted', 10)  |       0.579 |     0.559 |                 0.501 |          0.488 |                    0.453 |
| ('india_self_hosted', 25)  |       0.9   |     0.874 |                 0.854 |          0.833 |                    0.816 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.594 |                 0.155 |          0.431 |                    0.124 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.715 |                 0.297 |          0.595 |                    0.257 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.846 |                 0.544 |          0.787 |                    0.511 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.974 |                 0.896 |          0.969 |                    0.891 |
| ('global_bank', 2)         |       0.195 |     0.539 |                 0.158 |          0.403 |                    0.13  |
| ('global_bank', 5)         |       0.344 |     0.657 |                 0.303 |          0.559 |                    0.269 |
| ('global_bank', 10)        |       0.579 |     0.802 |                 0.55  |          0.754 |                    0.522 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.896 |          0.958 |                    0.893 |
| ('india_fintech_pa', 2)    |       0.195 |     0.537 |                 0.159 |          0.402 |                    0.13  |
| ('india_fintech_pa', 5)    |       0.344 |     0.655 |                 0.303 |          0.558 |                    0.269 |
| ('india_fintech_pa', 10)   |       0.579 |     0.8   |                 0.55  |          0.753 |                    0.523 |
| ('india_fintech_pa', 25)   |       0.9   |     0.961 |                 0.896 |          0.958 |                    0.893 |
| ('india_gov_central', 2)   |       0.195 |     0.423 |                 0.168 |          0.338 |                    0.147 |
| ('india_gov_central', 5)   |       0.344 |     0.543 |                 0.316 |          0.485 |                    0.293 |
| ('india_gov_central', 10)  |       0.579 |     0.718 |                 0.561 |          0.69  |                    0.544 |
| ('india_gov_central', 25)  |       0.9   |     0.938 |                 0.898 |          0.936 |                    0.896 |
| ('india_gov_state', 2)     |       0.195 |     0.324 |                 0.179 |          0.28  |                    0.165 |
| ('india_gov_state', 5)     |       0.344 |     0.453 |                 0.328 |          0.424 |                    0.315 |
| ('india_gov_state', 10)    |       0.579 |     0.653 |                 0.57  |          0.64  |                    0.561 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.92  |                    0.898 |
| ('india_private_bank', 2)  |       0.195 |     0.527 |                 0.159 |          0.396 |                    0.131 |
| ('india_private_bank', 5)  |       0.344 |     0.644 |                 0.304 |          0.551 |                    0.271 |
| ('india_private_bank', 10) |       0.579 |     0.792 |                 0.551 |          0.747 |                    0.525 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.955 |                    0.893 |
| ('india_psu_bank', 2)      |       0.195 |     0.392 |                 0.171 |          0.32  |                    0.152 |
| ('india_psu_bank', 5)      |       0.344 |     0.514 |                 0.32  |          0.466 |                    0.3   |
| ('india_psu_bank', 10)     |       0.579 |     0.696 |                 0.564 |          0.674 |                    0.55  |
| ('india_psu_bank', 25)     |       0.9   |     0.933 |                 0.898 |          0.931 |                    0.897 |
| ('india_self_hosted', 2)   |       0.195 |     0.336 |                 0.177 |          0.287 |                    0.163 |
| ('india_self_hosted', 5)   |       0.344 |     0.463 |                 0.327 |          0.431 |                    0.313 |
| ('india_self_hosted', 10)  |       0.579 |     0.66  |                 0.569 |          0.646 |                    0.559 |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.899 |          0.921 |                    0.898 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.594 |  0.593 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.281 |  0.265 |
| ('cdn_fronted_web', 2, 'none')                    |   0.149 |  0.128 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.715 |  0.715 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.393 |  0.381 |
| ('cdn_fronted_web', 5, 'none')                    |   0.227 |  0.209 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.846 |  0.846 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.553 |  0.544 |
| ('cdn_fronted_web', 10, 'none')                   |   0.356 |  0.339 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.974 |  0.974 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.827 |  0.823 |
| ('cdn_fronted_web', 25, 'none')                   |   0.618 |  0.607 |
| ('global_bank', 2, 'measured_early_life')         |   0.539 |  0.539 |
| ('global_bank', 2, 'moderate')                    |   0.265 |  0.25  |
| ('global_bank', 2, 'none')                        |   0.148 |  0.128 |
| ('global_bank', 5, 'measured_early_life')         |   0.657 |  0.657 |
| ('global_bank', 5, 'moderate')                    |   0.379 |  0.368 |
| ('global_bank', 5, 'none')                        |   0.234 |  0.217 |
| ('global_bank', 10, 'measured_early_life')        |   0.802 |  0.802 |
| ('global_bank', 10, 'moderate')                   |   0.552 |  0.544 |
| ('global_bank', 10, 'none')                       |   0.38  |  0.365 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.837 |  0.834 |
| ('global_bank', 25, 'none')                       |   0.657 |  0.648 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.537 |  0.536 |
| ('india_fintech_pa', 2, 'moderate')               |   0.264 |  0.249 |
| ('india_fintech_pa', 2, 'none')                   |   0.147 |  0.128 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.655 |  0.655 |
| ('india_fintech_pa', 5, 'moderate')               |   0.379 |  0.368 |
| ('india_fintech_pa', 5, 'none')                   |   0.234 |  0.217 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.8   |  0.8   |
| ('india_fintech_pa', 10, 'moderate')              |   0.552 |  0.544 |
| ('india_fintech_pa', 10, 'none')                  |   0.381 |  0.366 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.961 |  0.961 |
| ('india_fintech_pa', 25, 'moderate')              |   0.837 |  0.834 |
| ('india_fintech_pa', 25, 'none')                  |   0.659 |  0.649 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.423 |  0.423 |
| ('india_gov_central', 2, 'moderate')              |   0.233 |  0.223 |
| ('india_gov_central', 2, 'none')                  |   0.149 |  0.135 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.543 |  0.543 |
| ('india_gov_central', 5, 'moderate')              |   0.357 |  0.349 |
| ('india_gov_central', 5, 'none')                  |   0.255 |  0.243 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.718 |  0.717 |
| ('india_gov_central', 10, 'moderate')             |   0.554 |  0.548 |
| ('india_gov_central', 10, 'none')                 |   0.437 |  0.426 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.938 |  0.938 |
| ('india_gov_central', 25, 'moderate')             |   0.858 |  0.856 |
| ('india_gov_central', 25, 'none')                 |   0.738 |  0.731 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.324 |  0.324 |
| ('india_gov_state', 2, 'moderate')                |   0.211 |  0.205 |
| ('india_gov_state', 2, 'none')                    |   0.159 |  0.15  |
| ('india_gov_state', 5, 'measured_early_life')     |   0.453 |  0.453 |
| ('india_gov_state', 5, 'moderate')                |   0.345 |  0.34  |
| ('india_gov_state', 5, 'none')                    |   0.283 |  0.276 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.653 |  0.653 |
| ('india_gov_state', 10, 'moderate')               |   0.56  |  0.557 |
| ('india_gov_state', 10, 'none')                   |   0.491 |  0.485 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.876 |  0.875 |
| ('india_gov_state', 25, 'none')                   |   0.806 |  0.802 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.527 |  0.526 |
| ('india_private_bank', 2, 'moderate')             |   0.261 |  0.247 |
| ('india_private_bank', 2, 'none')                 |   0.147 |  0.128 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.644 |  0.644 |
| ('india_private_bank', 5, 'moderate')             |   0.376 |  0.366 |
| ('india_private_bank', 5, 'none')                 |   0.235 |  0.219 |
| ('india_private_bank', 10, 'measured_early_life') |   0.792 |  0.792 |
| ('india_private_bank', 10, 'moderate')            |   0.551 |  0.543 |
| ('india_private_bank', 10, 'none')                |   0.385 |  0.371 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.839 |  0.836 |
| ('india_private_bank', 25, 'none')                |   0.666 |  0.657 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.392 |  0.391 |
| ('india_psu_bank', 2, 'moderate')                 |   0.225 |  0.217 |
| ('india_psu_bank', 2, 'none')                     |   0.151 |  0.139 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.514 |  0.514 |
| ('india_psu_bank', 5, 'moderate')                 |   0.352 |  0.346 |
| ('india_psu_bank', 5, 'none')                     |   0.263 |  0.252 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.696 |  0.696 |
| ('india_psu_bank', 10, 'moderate')                |   0.555 |  0.55  |
| ('india_psu_bank', 10, 'none')                    |   0.453 |  0.444 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.933 |
| ('india_psu_bank', 25, 'moderate')                |   0.864 |  0.862 |
| ('india_psu_bank', 25, 'none')                    |   0.76  |  0.754 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.336 |  0.335 |
| ('india_self_hosted', 2, 'moderate')              |   0.213 |  0.207 |
| ('india_self_hosted', 2, 'none')                  |   0.157 |  0.148 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.463 |  0.463 |
| ('india_self_hosted', 5, 'moderate')              |   0.346 |  0.341 |
| ('india_self_hosted', 5, 'none')                  |   0.279 |  0.271 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.66  |  0.66  |
| ('india_self_hosted', 10, 'moderate')             |   0.559 |  0.556 |
| ('india_self_hosted', 10, 'none')                 |   0.484 |  0.477 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.874 |  0.873 |
| ('india_self_hosted', 25, 'none')                 |   0.798 |  0.794 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.3   |          0.219 |
| ('cdn_fronted_web', 5)     |                 0.474 |          0.326 |
| ('cdn_fronted_web', 10)    |                 0.693 |          0.466 |
| ('cdn_fronted_web', 25)    |                 0.927 |          0.663 |
| ('global_bank', 2)         |                 0.379 |          0.298 |
| ('global_bank', 5)         |                 0.561 |          0.426 |
| ('global_bank', 10)        |                 0.758 |          0.567 |
| ('global_bank', 25)        |                 0.942 |          0.728 |
| ('india_fintech_pa', 2)    |                 0.383 |          0.301 |
| ('india_fintech_pa', 5)    |                 0.565 |          0.43  |
| ('india_fintech_pa', 10)   |                 0.761 |          0.571 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.73  |
| ('india_gov_central', 2)   |                 0.584 |          0.512 |
| ('india_gov_central', 5)   |                 0.738 |          0.639 |
| ('india_gov_central', 10)  |                 0.867 |          0.746 |
| ('india_gov_central', 25)  |                 0.968 |          0.84  |
| ('india_gov_state', 2)     |                 0.775 |          0.723 |
| ('india_gov_state', 5)     |                 0.869 |          0.807 |
| ('india_gov_state', 10)    |                 0.936 |          0.868 |
| ('india_gov_state', 25)    |                 0.984 |          0.916 |
| ('india_private_bank', 2)  |                 0.397 |          0.315 |
| ('india_private_bank', 5)  |                 0.581 |          0.447 |
| ('india_private_bank', 10) |                 0.772 |          0.588 |
| ('india_private_bank', 25) |                 0.946 |          0.742 |
| ('india_psu_bank', 2)      |                 0.643 |          0.576 |
| ('india_psu_bank', 5)      |                 0.782 |          0.693 |
| ('india_psu_bank', 10)     |                 0.891 |          0.787 |
| ('india_psu_bank', 25)     |                 0.974 |          0.865 |
| ('india_self_hosted', 2)   |                 0.752 |          0.697 |
| ('india_self_hosted', 5)   |                 0.855 |          0.788 |
| ('india_self_hosted', 10)  |                 0.929 |          0.855 |
| ('india_self_hosted', 25)  |                 0.983 |          0.908 |
