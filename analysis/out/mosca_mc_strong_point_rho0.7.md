# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point_rho0.7 = 0.029/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.029, "zc_scenarios": {"strong_point": 0.029, "strong_upper95": 0.1615, "all_point": 0.0832, "all_upper95": 0.3004, "pooled_all_families": 0.2612, "strong_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "all_jeffreys": {"shape": 2.5, "exposure": 24.052, "mean": 0.1039}, "all_harmonised_point": 0.0767, "all_harmonised_upper95": 0.2771, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.068, "mean": 0.0959}, "strong_harmonised_point": 0.029, "strong_harmonised_upper95": 0.1615, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0832, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2612, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.2092, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3414, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0832, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2259}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.3523743664519978, 0.43447100696366725, 0.4784403265203929, 0.525584350582438, 0.539668857624692, 0.5878686253366547, 0.6385096509776806, 0.6926032182291424, 0.6926032182291424, 0.7238532182291424, 0.7238532182291424, 0.7238532182291424, 0.7673314790987078, 0.7673314790987078, 0.7673314790987078, 0.8339981457653747, 0.8339981457653747, 0.8339981457653747, 0.9589981457653747, 0.9589981457653747, 0.9589981457653747, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.029/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.7

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.153 |                 0.046 |          0.109 |                    0.034 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.232 |                 0.11  |          0.178 |                    0.087 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.361 |                 0.25  |          0.296 |                    0.21  |
| ('cdn_fronted_web', 25)    |       0.9   |     0.624 |                 0.578 |          0.556 |                    0.517 |
| ('global_bank', 2)         |       0.195 |     0.151 |                 0.057 |          0.112 |                    0.046 |
| ('global_bank', 5)         |       0.344 |     0.238 |                 0.133 |          0.19  |                    0.113 |
| ('global_bank', 10)        |       0.579 |     0.385 |                 0.291 |          0.328 |                    0.255 |
| ('global_bank', 25)        |       0.9   |     0.663 |                 0.625 |          0.604 |                    0.571 |
| ('india_fintech_pa', 2)    |       0.195 |     0.151 |                 0.058 |          0.112 |                    0.046 |
| ('india_fintech_pa', 5)    |       0.344 |     0.238 |                 0.134 |          0.19  |                    0.114 |
| ('india_fintech_pa', 10)   |       0.579 |     0.386 |                 0.293 |          0.33  |                    0.257 |
| ('india_fintech_pa', 25)   |       0.9   |     0.665 |                 0.627 |          0.606 |                    0.573 |
| ('india_gov_central', 2)   |       0.195 |     0.153 |                 0.089 |          0.124 |                    0.08  |
| ('india_gov_central', 5)   |       0.344 |     0.259 |                 0.19  |          0.225 |                    0.175 |
| ('india_gov_central', 10)  |       0.579 |     0.441 |                 0.381 |          0.402 |                    0.356 |
| ('india_gov_central', 25)  |       0.9   |     0.743 |                 0.719 |          0.703 |                    0.682 |
| ('india_gov_state', 2)     |       0.195 |     0.162 |                 0.124 |          0.143 |                    0.118 |
| ('india_gov_state', 5)     |       0.344 |     0.287 |                 0.248 |          0.266 |                    0.237 |
| ('india_gov_state', 10)    |       0.579 |     0.495 |                 0.462 |          0.471 |                    0.446 |
| ('india_gov_state', 25)    |       0.9   |     0.81  |                 0.797 |          0.786 |                    0.775 |
| ('india_private_bank', 2)  |       0.195 |     0.15  |                 0.06  |          0.112 |                    0.048 |
| ('india_private_bank', 5)  |       0.344 |     0.239 |                 0.138 |          0.192 |                    0.118 |
| ('india_private_bank', 10) |       0.579 |     0.391 |                 0.301 |          0.336 |                    0.266 |
| ('india_private_bank', 25) |       0.9   |     0.672 |                 0.635 |          0.615 |                    0.583 |
| ('india_psu_bank', 2)      |       0.195 |     0.154 |                 0.098 |          0.129 |                    0.09  |
| ('india_psu_bank', 5)      |       0.344 |     0.267 |                 0.207 |          0.237 |                    0.193 |
| ('india_psu_bank', 10)     |       0.579 |     0.458 |                 0.406 |          0.423 |                    0.383 |
| ('india_psu_bank', 25)     |       0.9   |     0.764 |                 0.744 |          0.729 |                    0.711 |
| ('india_self_hosted', 2)   |       0.195 |     0.16  |                 0.119 |          0.14  |                    0.112 |
| ('india_self_hosted', 5)   |       0.344 |     0.283 |                 0.24  |          0.26  |                    0.229 |
| ('india_self_hosted', 10)  |       0.579 |     0.488 |                 0.452 |          0.463 |                    0.435 |
| ('india_self_hosted', 25)  |       0.9   |     0.802 |                 0.788 |          0.776 |                    0.764 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.288 |                 0.082 |          0.224 |                    0.065 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.4   |                 0.178 |          0.332 |                    0.151 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.561 |                 0.373 |          0.494 |                    0.332 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.833 |                 0.767 |          0.793 |                    0.731 |
| ('global_bank', 2)         |       0.195 |     0.271 |                 0.09  |          0.215 |                    0.075 |
| ('global_bank', 5)         |       0.344 |     0.386 |                 0.195 |          0.327 |                    0.171 |
| ('global_bank', 10)        |       0.579 |     0.559 |                 0.4   |          0.501 |                    0.364 |
| ('global_bank', 25)        |       0.9   |     0.842 |                 0.788 |          0.809 |                    0.757 |
| ('india_fintech_pa', 2)    |       0.195 |     0.271 |                 0.091 |          0.214 |                    0.076 |
| ('india_fintech_pa', 5)    |       0.344 |     0.386 |                 0.196 |          0.327 |                    0.172 |
| ('india_fintech_pa', 10)   |       0.579 |     0.559 |                 0.401 |          0.501 |                    0.365 |
| ('india_fintech_pa', 25)   |       0.9   |     0.843 |                 0.788 |          0.809 |                    0.758 |
| ('india_gov_central', 2)   |       0.195 |     0.239 |                 0.115 |          0.199 |                    0.103 |
| ('india_gov_central', 5)   |       0.344 |     0.363 |                 0.237 |          0.322 |                    0.219 |
| ('india_gov_central', 10)  |       0.579 |     0.559 |                 0.459 |          0.52  |                    0.433 |
| ('india_gov_central', 25)  |       0.9   |     0.862 |                 0.828 |          0.84  |                    0.808 |
| ('india_gov_state', 2)     |       0.195 |     0.216 |                 0.142 |          0.191 |                    0.134 |
| ('india_gov_state', 5)     |       0.344 |     0.349 |                 0.278 |          0.325 |                    0.266 |
| ('india_gov_state', 10)    |       0.579 |     0.565 |                 0.509 |          0.542 |                    0.494 |
| ('india_gov_state', 25)    |       0.9   |     0.879 |                 0.86  |          0.866 |                    0.849 |
| ('india_private_bank', 2)  |       0.195 |     0.268 |                 0.092 |          0.212 |                    0.077 |
| ('india_private_bank', 5)  |       0.344 |     0.383 |                 0.199 |          0.326 |                    0.175 |
| ('india_private_bank', 10) |       0.579 |     0.558 |                 0.406 |          0.502 |                    0.371 |
| ('india_private_bank', 25) |       0.9   |     0.844 |                 0.792 |          0.812 |                    0.763 |
| ('india_psu_bank', 2)      |       0.195 |     0.231 |                 0.123 |          0.196 |                    0.111 |
| ('india_psu_bank', 5)      |       0.344 |     0.358 |                 0.249 |          0.322 |                    0.233 |
| ('india_psu_bank', 10)     |       0.579 |     0.56  |                 0.474 |          0.526 |                    0.452 |
| ('india_psu_bank', 25)     |       0.9   |     0.867 |                 0.838 |          0.848 |                    0.821 |
| ('india_self_hosted', 2)   |       0.195 |     0.218 |                 0.139 |          0.191 |                    0.13  |
| ('india_self_hosted', 5)   |       0.344 |     0.351 |                 0.273 |          0.324 |                    0.26  |
| ('india_self_hosted', 10)  |       0.579 |     0.564 |                 0.504 |          0.539 |                    0.487 |
| ('india_self_hosted', 25)  |       0.9   |     0.877 |                 0.857 |          0.863 |                    0.844 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.601 |                 0.156 |          0.551 |                    0.146 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.72  |                 0.298 |          0.685 |                    0.287 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.85  |                 0.545 |          0.832 |                    0.536 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.975 |                 0.896 |          0.974 |                    0.895 |
| ('global_bank', 2)         |       0.195 |     0.546 |                 0.16  |          0.504 |                    0.151 |
| ('global_bank', 5)         |       0.344 |     0.663 |                 0.304 |          0.633 |                    0.294 |
| ('global_bank', 10)        |       0.579 |     0.805 |                 0.551 |          0.791 |                    0.543 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.897 |          0.961 |                    0.896 |
| ('india_fintech_pa', 2)    |       0.195 |     0.543 |                 0.16  |          0.502 |                    0.151 |
| ('india_fintech_pa', 5)    |       0.344 |     0.66  |                 0.305 |          0.631 |                    0.294 |
| ('india_fintech_pa', 10)   |       0.579 |     0.803 |                 0.551 |          0.789 |                    0.543 |
| ('india_fintech_pa', 25)   |       0.9   |     0.962 |                 0.897 |          0.961 |                    0.896 |
| ('india_gov_central', 2)   |       0.195 |     0.428 |                 0.169 |          0.402 |                    0.163 |
| ('india_gov_central', 5)   |       0.344 |     0.547 |                 0.318 |          0.53  |                    0.311 |
| ('india_gov_central', 10)  |       0.579 |     0.72  |                 0.562 |          0.712 |                    0.557 |
| ('india_gov_central', 25)  |       0.9   |     0.939 |                 0.898 |          0.938 |                    0.897 |
| ('india_gov_state', 2)     |       0.195 |     0.328 |                 0.179 |          0.314 |                    0.175 |
| ('india_gov_state', 5)     |       0.344 |     0.456 |                 0.329 |          0.447 |                    0.325 |
| ('india_gov_state', 10)    |       0.579 |     0.655 |                 0.57  |          0.651 |                    0.568 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.921 |                    0.899 |
| ('india_private_bank', 2)  |       0.195 |     0.533 |                 0.16  |          0.493 |                    0.152 |
| ('india_private_bank', 5)  |       0.344 |     0.649 |                 0.306 |          0.621 |                    0.296 |
| ('india_private_bank', 10) |       0.579 |     0.795 |                 0.552 |          0.781 |                    0.545 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.958 |                    0.896 |
| ('india_psu_bank', 2)      |       0.195 |     0.397 |                 0.172 |          0.375 |                    0.166 |
| ('india_psu_bank', 5)      |       0.344 |     0.517 |                 0.321 |          0.503 |                    0.315 |
| ('india_psu_bank', 10)     |       0.579 |     0.698 |                 0.565 |          0.692 |                    0.561 |
| ('india_psu_bank', 25)     |       0.9   |     0.933 |                 0.898 |          0.932 |                    0.898 |
| ('india_self_hosted', 2)   |       0.195 |     0.339 |                 0.178 |          0.324 |                    0.173 |
| ('india_self_hosted', 5)   |       0.344 |     0.466 |                 0.328 |          0.456 |                    0.324 |
| ('india_self_hosted', 10)  |       0.579 |     0.662 |                 0.57  |          0.658 |                    0.567 |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.899 |          0.922 |                    0.899 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.601 |  0.6   |
| ('cdn_fronted_web', 2, 'moderate')                |   0.288 |  0.274 |
| ('cdn_fronted_web', 2, 'none')                    |   0.153 |  0.133 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.72  |  0.72  |
| ('cdn_fronted_web', 5, 'moderate')                |   0.4   |  0.39  |
| ('cdn_fronted_web', 5, 'none')                    |   0.232 |  0.215 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.85  |  0.85  |
| ('cdn_fronted_web', 10, 'moderate')               |   0.561 |  0.553 |
| ('cdn_fronted_web', 10, 'none')                   |   0.361 |  0.346 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.975 |  0.975 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.833 |  0.829 |
| ('cdn_fronted_web', 25, 'none')                   |   0.624 |  0.614 |
| ('global_bank', 2, 'measured_early_life')         |   0.546 |  0.545 |
| ('global_bank', 2, 'moderate')                    |   0.271 |  0.259 |
| ('global_bank', 2, 'none')                        |   0.151 |  0.133 |
| ('global_bank', 5, 'measured_early_life')         |   0.663 |  0.662 |
| ('global_bank', 5, 'moderate')                    |   0.386 |  0.377 |
| ('global_bank', 5, 'none')                        |   0.238 |  0.222 |
| ('global_bank', 10, 'measured_early_life')        |   0.805 |  0.805 |
| ('global_bank', 10, 'moderate')                   |   0.559 |  0.552 |
| ('global_bank', 10, 'none')                       |   0.385 |  0.371 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.842 |  0.839 |
| ('global_bank', 25, 'none')                       |   0.663 |  0.654 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.543 |  0.543 |
| ('india_fintech_pa', 2, 'moderate')               |   0.271 |  0.258 |
| ('india_fintech_pa', 2, 'none')                   |   0.151 |  0.133 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.66  |  0.66  |
| ('india_fintech_pa', 5, 'moderate')               |   0.386 |  0.377 |
| ('india_fintech_pa', 5, 'none')                   |   0.238 |  0.223 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.803 |  0.803 |
| ('india_fintech_pa', 10, 'moderate')              |   0.559 |  0.551 |
| ('india_fintech_pa', 10, 'none')                  |   0.386 |  0.372 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.962 |  0.962 |
| ('india_fintech_pa', 25, 'moderate')              |   0.843 |  0.84  |
| ('india_fintech_pa', 25, 'none')                  |   0.665 |  0.656 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.428 |  0.428 |
| ('india_gov_central', 2, 'moderate')              |   0.239 |  0.231 |
| ('india_gov_central', 2, 'none')                  |   0.153 |  0.14  |
| ('india_gov_central', 5, 'measured_early_life')   |   0.547 |  0.547 |
| ('india_gov_central', 5, 'moderate')              |   0.363 |  0.356 |
| ('india_gov_central', 5, 'none')                  |   0.259 |  0.248 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.72  |  0.72  |
| ('india_gov_central', 10, 'moderate')             |   0.559 |  0.554 |
| ('india_gov_central', 10, 'none')                 |   0.441 |  0.432 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.939 |  0.939 |
| ('india_gov_central', 25, 'moderate')             |   0.862 |  0.86  |
| ('india_gov_central', 25, 'none')                 |   0.743 |  0.736 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.328 |  0.328 |
| ('india_gov_state', 2, 'moderate')                |   0.216 |  0.211 |
| ('india_gov_state', 2, 'none')                    |   0.162 |  0.154 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.456 |  0.456 |
| ('india_gov_state', 5, 'moderate')                |   0.349 |  0.346 |
| ('india_gov_state', 5, 'none')                    |   0.287 |  0.28  |
| ('india_gov_state', 10, 'measured_early_life')    |   0.655 |  0.655 |
| ('india_gov_state', 10, 'moderate')               |   0.565 |  0.562 |
| ('india_gov_state', 10, 'none')                   |   0.495 |  0.489 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.879 |  0.877 |
| ('india_gov_state', 25, 'none')                   |   0.81  |  0.806 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.533 |  0.532 |
| ('india_private_bank', 2, 'moderate')             |   0.268 |  0.255 |
| ('india_private_bank', 2, 'none')                 |   0.15  |  0.132 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.649 |  0.649 |
| ('india_private_bank', 5, 'moderate')             |   0.383 |  0.374 |
| ('india_private_bank', 5, 'none')                 |   0.239 |  0.224 |
| ('india_private_bank', 10, 'measured_early_life') |   0.795 |  0.795 |
| ('india_private_bank', 10, 'moderate')            |   0.558 |  0.551 |
| ('india_private_bank', 10, 'none')                |   0.391 |  0.377 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.844 |  0.842 |
| ('india_private_bank', 25, 'none')                |   0.672 |  0.663 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.397 |  0.397 |
| ('india_psu_bank', 2, 'moderate')                 |   0.231 |  0.224 |
| ('india_psu_bank', 2, 'none')                     |   0.154 |  0.143 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.517 |  0.517 |
| ('india_psu_bank', 5, 'moderate')                 |   0.358 |  0.352 |
| ('india_psu_bank', 5, 'none')                     |   0.267 |  0.257 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.698 |  0.698 |
| ('india_psu_bank', 10, 'moderate')                |   0.56  |  0.556 |
| ('india_psu_bank', 10, 'none')                    |   0.458 |  0.449 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.933 |
| ('india_psu_bank', 25, 'moderate')                |   0.867 |  0.865 |
| ('india_psu_bank', 25, 'none')                    |   0.764 |  0.758 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.339 |  0.339 |
| ('india_self_hosted', 2, 'moderate')              |   0.218 |  0.213 |
| ('india_self_hosted', 2, 'none')                  |   0.16  |  0.152 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.466 |  0.466 |
| ('india_self_hosted', 5, 'moderate')              |   0.351 |  0.346 |
| ('india_self_hosted', 5, 'none')                  |   0.283 |  0.275 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.662 |  0.662 |
| ('india_self_hosted', 10, 'moderate')             |   0.564 |  0.56  |
| ('india_self_hosted', 10, 'none')                 |   0.488 |  0.482 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.877 |  0.875 |
| ('india_self_hosted', 25, 'none')                 |   0.802 |  0.798 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.3   |          0.713 |
| ('cdn_fronted_web', 5)     |                 0.473 |          0.766 |
| ('cdn_fronted_web', 10)    |                 0.692 |          0.821 |
| ('cdn_fronted_web', 25)    |                 0.926 |          0.891 |
| ('global_bank', 2)         |                 0.379 |          0.739 |
| ('global_bank', 5)         |                 0.559 |          0.798 |
| ('global_bank', 10)        |                 0.756 |          0.853 |
| ('global_bank', 25)        |                 0.942 |          0.911 |
| ('india_fintech_pa', 2)    |                 0.382 |          0.74  |
| ('india_fintech_pa', 5)    |                 0.563 |          0.799 |
| ('india_fintech_pa', 10)   |                 0.759 |          0.854 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.912 |
| ('india_gov_central', 2)   |                 0.58  |          0.812 |
| ('india_gov_central', 5)   |                 0.734 |          0.869 |
| ('india_gov_central', 10)  |                 0.864 |          0.911 |
| ('india_gov_central', 25)  |                 0.968 |          0.946 |
| ('india_gov_state', 2)     |                 0.767 |          0.888 |
| ('india_gov_state', 5)     |                 0.863 |          0.927 |
| ('india_gov_state', 10)    |                 0.933 |          0.952 |
| ('india_gov_state', 25)    |                 0.984 |          0.971 |
| ('india_private_bank', 2)  |                 0.397 |          0.744 |
| ('india_private_bank', 5)  |                 0.578 |          0.805 |
| ('india_private_bank', 10) |                 0.77  |          0.86  |
| ('india_private_bank', 25) |                 0.946 |          0.915 |
| ('india_psu_bank', 2)      |                 0.638 |          0.834 |
| ('india_psu_bank', 5)      |                 0.776 |          0.887 |
| ('india_psu_bank', 10)     |                 0.888 |          0.925 |
| ('india_psu_bank', 25)     |                 0.973 |          0.954 |
| ('india_self_hosted', 2)   |                 0.745 |          0.878 |
| ('india_self_hosted', 5)   |                 0.849 |          0.92  |
| ('india_self_hosted', 10)  |                 0.926 |          0.948 |
| ('india_self_hosted', 25)  |                 0.982 |          0.968 |
