# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point = 0.029/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.029, "zc_scenarios": {"strong_point": 0.029, "strong_upper95": 0.1615, "all_point": 0.0832, "all_upper95": 0.3004, "pooled_all_families": 0.2612, "strong_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "all_jeffreys": {"shape": 2.5, "exposure": 24.052, "mean": 0.1039}, "all_harmonised_point": 0.0767, "all_harmonised_upper95": 0.2771, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.068, "mean": 0.0959}, "strong_harmonised_point": 0.029, "strong_harmonised_upper95": 0.1615, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0832, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2612, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.2092, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3414, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0832, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2259}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.3523743664519978, 0.43447100696366725, 0.4784403265203929, 0.525584350582438, 0.539668857624692, 0.5878686253366547, 0.6385096509776806, 0.6926032182291424, 0.6926032182291424, 0.7238532182291424, 0.7238532182291424, 0.7238532182291424, 0.7673314790987078, 0.7673314790987078, 0.7673314790987078, 0.8339981457653747, 0.8339981457653747, 0.8339981457653747, 0.9589981457653747, 0.9589981457653747, 0.9589981457653747, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175, 1.1018552886225175]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.029/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.153 |                 0.046 |          0.034 |                    0.015 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.232 |                 0.11  |          0.076 |                    0.047 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.361 |                 0.25  |          0.169 |                    0.132 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.624 |                 0.578 |          0.416 |                    0.39  |
| ('global_bank', 2)         |       0.195 |     0.151 |                 0.057 |          0.045 |                    0.028 |
| ('global_bank', 5)         |       0.344 |     0.238 |                 0.133 |          0.101 |                    0.076 |
| ('global_bank', 10)        |       0.579 |     0.385 |                 0.291 |          0.219 |                    0.187 |
| ('global_bank', 25)        |       0.9   |     0.662 |                 0.624 |          0.484 |                    0.462 |
| ('india_fintech_pa', 2)    |       0.195 |     0.151 |                 0.058 |          0.046 |                    0.029 |
| ('india_fintech_pa', 5)    |       0.344 |     0.238 |                 0.134 |          0.103 |                    0.077 |
| ('india_fintech_pa', 10)   |       0.579 |     0.386 |                 0.293 |          0.221 |                    0.189 |
| ('india_fintech_pa', 25)   |       0.9   |     0.664 |                 0.626 |          0.487 |                    0.465 |
| ('india_gov_central', 2)   |       0.195 |     0.152 |                 0.088 |          0.077 |                    0.065 |
| ('india_gov_central', 5)   |       0.344 |     0.258 |                 0.19  |          0.165 |                    0.147 |
| ('india_gov_central', 10)  |       0.579 |     0.44  |                 0.381 |          0.328 |                    0.307 |
| ('india_gov_central', 25)  |       0.9   |     0.742 |                 0.718 |          0.624 |                    0.61  |
| ('india_gov_state', 2)     |       0.195 |     0.16  |                 0.124 |          0.115 |                    0.108 |
| ('india_gov_state', 5)     |       0.344 |     0.285 |                 0.247 |          0.229 |                    0.219 |
| ('india_gov_state', 10)    |       0.579 |     0.493 |                 0.461 |          0.428 |                    0.416 |
| ('india_gov_state', 25)    |       0.9   |     0.808 |                 0.795 |          0.741 |                    0.733 |
| ('india_private_bank', 2)  |       0.195 |     0.15  |                 0.059 |          0.048 |                    0.031 |
| ('india_private_bank', 5)  |       0.344 |     0.239 |                 0.138 |          0.107 |                    0.082 |
| ('india_private_bank', 10) |       0.579 |     0.39  |                 0.3   |          0.23  |                    0.199 |
| ('india_private_bank', 25) |       0.9   |     0.671 |                 0.635 |          0.5   |                    0.479 |
| ('india_psu_bank', 2)      |       0.195 |     0.153 |                 0.098 |          0.088 |                    0.077 |
| ('india_psu_bank', 5)      |       0.344 |     0.265 |                 0.207 |          0.183 |                    0.168 |
| ('india_psu_bank', 10)     |       0.579 |     0.456 |                 0.406 |          0.359 |                    0.341 |
| ('india_psu_bank', 25)     |       0.9   |     0.763 |                 0.742 |          0.661 |                    0.649 |
| ('india_self_hosted', 2)   |       0.195 |     0.159 |                 0.119 |          0.11  |                    0.102 |
| ('india_self_hosted', 5)   |       0.344 |     0.281 |                 0.24  |          0.221 |                    0.21  |
| ('india_self_hosted', 10)  |       0.579 |     0.487 |                 0.451 |          0.416 |                    0.403 |
| ('india_self_hosted', 25)  |       0.9   |     0.801 |                 0.787 |          0.727 |                    0.719 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.288 |                 0.082 |          0.106 |                    0.037 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.399 |                 0.177 |          0.195 |                    0.098 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.56  |                 0.372 |          0.356 |                    0.249 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.832 |                 0.766 |          0.71  |                    0.656 |
| ('global_bank', 2)         |       0.195 |     0.271 |                 0.09  |          0.111 |                    0.049 |
| ('global_bank', 5)         |       0.344 |     0.385 |                 0.195 |          0.207 |                    0.123 |
| ('global_bank', 10)        |       0.579 |     0.558 |                 0.4   |          0.383 |                    0.292 |
| ('global_bank', 25)        |       0.9   |     0.841 |                 0.787 |          0.738 |                    0.693 |
| ('india_fintech_pa', 2)    |       0.195 |     0.27  |                 0.091 |          0.111 |                    0.049 |
| ('india_fintech_pa', 5)    |       0.344 |     0.384 |                 0.196 |          0.208 |                    0.124 |
| ('india_fintech_pa', 10)   |       0.579 |     0.557 |                 0.401 |          0.384 |                    0.294 |
| ('india_fintech_pa', 25)   |       0.9   |     0.842 |                 0.788 |          0.739 |                    0.695 |
| ('india_gov_central', 2)   |       0.195 |     0.238 |                 0.115 |          0.127 |                    0.082 |
| ('india_gov_central', 5)   |       0.344 |     0.361 |                 0.237 |          0.242 |                    0.183 |
| ('india_gov_central', 10)  |       0.579 |     0.558 |                 0.458 |          0.443 |                    0.384 |
| ('india_gov_central', 25)  |       0.9   |     0.861 |                 0.827 |          0.795 |                    0.767 |
| ('india_gov_state', 2)     |       0.195 |     0.214 |                 0.142 |          0.147 |                    0.119 |
| ('india_gov_state', 5)     |       0.344 |     0.347 |                 0.278 |          0.278 |                    0.244 |
| ('india_gov_state', 10)    |       0.579 |     0.563 |                 0.509 |          0.497 |                    0.464 |
| ('india_gov_state', 25)    |       0.9   |     0.878 |                 0.86  |          0.841 |                    0.826 |
| ('india_private_bank', 2)  |       0.195 |     0.267 |                 0.092 |          0.112 |                    0.051 |
| ('india_private_bank', 5)  |       0.344 |     0.381 |                 0.199 |          0.21  |                    0.128 |
| ('india_private_bank', 10) |       0.579 |     0.557 |                 0.406 |          0.389 |                    0.302 |
| ('india_private_bank', 25) |       0.9   |     0.844 |                 0.791 |          0.745 |                    0.702 |
| ('india_psu_bank', 2)      |       0.195 |     0.229 |                 0.122 |          0.132 |                    0.092 |
| ('india_psu_bank', 5)      |       0.344 |     0.356 |                 0.249 |          0.252 |                    0.201 |
| ('india_psu_bank', 10)     |       0.579 |     0.559 |                 0.474 |          0.46  |                    0.409 |
| ('india_psu_bank', 25)     |       0.9   |     0.867 |                 0.838 |          0.81  |                    0.786 |
| ('india_self_hosted', 2)   |       0.195 |     0.216 |                 0.138 |          0.144 |                    0.114 |
| ('india_self_hosted', 5)   |       0.344 |     0.348 |                 0.273 |          0.273 |                    0.236 |
| ('india_self_hosted', 10)  |       0.579 |     0.562 |                 0.503 |          0.491 |                    0.455 |
| ('india_self_hosted', 25)  |       0.9   |     0.876 |                 0.856 |          0.836 |                    0.819 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.6   |                 0.156 |          0.439 |                    0.126 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.72  |                 0.298 |          0.602 |                    0.26  |
| ('cdn_fronted_web', 10)    |       0.579 |     0.849 |                 0.545 |          0.792 |                    0.514 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.975 |                 0.896 |          0.97  |                    0.892 |
| ('global_bank', 2)         |       0.195 |     0.544 |                 0.16  |          0.41  |                    0.132 |
| ('global_bank', 5)         |       0.344 |     0.661 |                 0.304 |          0.565 |                    0.271 |
| ('global_bank', 10)        |       0.579 |     0.804 |                 0.551 |          0.759 |                    0.525 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.897 |          0.959 |                    0.893 |
| ('india_fintech_pa', 2)    |       0.195 |     0.542 |                 0.16  |          0.409 |                    0.132 |
| ('india_fintech_pa', 5)    |       0.344 |     0.659 |                 0.304 |          0.564 |                    0.271 |
| ('india_fintech_pa', 10)   |       0.579 |     0.802 |                 0.551 |          0.757 |                    0.525 |
| ('india_fintech_pa', 25)   |       0.9   |     0.962 |                 0.897 |          0.958 |                    0.894 |
| ('india_gov_central', 2)   |       0.195 |     0.426 |                 0.169 |          0.343 |                    0.148 |
| ('india_gov_central', 5)   |       0.344 |     0.545 |                 0.317 |          0.489 |                    0.295 |
| ('india_gov_central', 10)  |       0.579 |     0.719 |                 0.562 |          0.693 |                    0.546 |
| ('india_gov_central', 25)  |       0.9   |     0.939 |                 0.898 |          0.937 |                    0.896 |
| ('india_gov_state', 2)     |       0.195 |     0.326 |                 0.179 |          0.283 |                    0.166 |
| ('india_gov_state', 5)     |       0.344 |     0.454 |                 0.329 |          0.426 |                    0.316 |
| ('india_gov_state', 10)    |       0.579 |     0.654 |                 0.57  |          0.641 |                    0.562 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.92  |                    0.898 |
| ('india_private_bank', 2)  |       0.195 |     0.532 |                 0.16  |          0.403 |                    0.133 |
| ('india_private_bank', 5)  |       0.344 |     0.647 |                 0.306 |          0.557 |                    0.273 |
| ('india_private_bank', 10) |       0.579 |     0.794 |                 0.552 |          0.751 |                    0.527 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.956 |                    0.894 |
| ('india_psu_bank', 2)      |       0.195 |     0.395 |                 0.172 |          0.325 |                    0.153 |
| ('india_psu_bank', 5)      |       0.344 |     0.516 |                 0.321 |          0.469 |                    0.302 |
| ('india_psu_bank', 10)     |       0.579 |     0.698 |                 0.565 |          0.676 |                    0.551 |
| ('india_psu_bank', 25)     |       0.9   |     0.933 |                 0.898 |          0.931 |                    0.897 |
| ('india_self_hosted', 2)   |       0.195 |     0.338 |                 0.178 |          0.29  |                    0.164 |
| ('india_self_hosted', 5)   |       0.344 |     0.464 |                 0.328 |          0.433 |                    0.314 |
| ('india_self_hosted', 10)  |       0.579 |     0.661 |                 0.57  |          0.647 |                    0.56  |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.899 |          0.922 |                    0.898 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.6   |  0.599 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.288 |  0.274 |
| ('cdn_fronted_web', 2, 'none')                    |   0.153 |  0.133 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.72  |  0.719 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.399 |  0.389 |
| ('cdn_fronted_web', 5, 'none')                    |   0.232 |  0.214 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.849 |  0.849 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.56  |  0.552 |
| ('cdn_fronted_web', 10, 'none')                   |   0.361 |  0.345 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.975 |  0.975 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.832 |  0.828 |
| ('cdn_fronted_web', 25, 'none')                   |   0.624 |  0.614 |
| ('global_bank', 2, 'measured_early_life')         |   0.544 |  0.544 |
| ('global_bank', 2, 'moderate')                    |   0.271 |  0.258 |
| ('global_bank', 2, 'none')                        |   0.151 |  0.133 |
| ('global_bank', 5, 'measured_early_life')         |   0.661 |  0.661 |
| ('global_bank', 5, 'moderate')                    |   0.385 |  0.376 |
| ('global_bank', 5, 'none')                        |   0.238 |  0.222 |
| ('global_bank', 10, 'measured_early_life')        |   0.804 |  0.804 |
| ('global_bank', 10, 'moderate')                   |   0.558 |  0.55  |
| ('global_bank', 10, 'none')                       |   0.385 |  0.371 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.841 |  0.838 |
| ('global_bank', 25, 'none')                       |   0.662 |  0.653 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.542 |  0.542 |
| ('india_fintech_pa', 2, 'moderate')               |   0.27  |  0.257 |
| ('india_fintech_pa', 2, 'none')                   |   0.151 |  0.133 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.659 |  0.658 |
| ('india_fintech_pa', 5, 'moderate')               |   0.384 |  0.375 |
| ('india_fintech_pa', 5, 'none')                   |   0.238 |  0.222 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.802 |  0.802 |
| ('india_fintech_pa', 10, 'moderate')              |   0.557 |  0.55  |
| ('india_fintech_pa', 10, 'none')                  |   0.386 |  0.372 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.962 |  0.962 |
| ('india_fintech_pa', 25, 'moderate')              |   0.842 |  0.839 |
| ('india_fintech_pa', 25, 'none')                  |   0.664 |  0.655 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.426 |  0.426 |
| ('india_gov_central', 2, 'moderate')              |   0.238 |  0.229 |
| ('india_gov_central', 2, 'none')                  |   0.152 |  0.139 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.545 |  0.545 |
| ('india_gov_central', 5, 'moderate')              |   0.361 |  0.355 |
| ('india_gov_central', 5, 'none')                  |   0.258 |  0.247 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.719 |  0.719 |
| ('india_gov_central', 10, 'moderate')             |   0.558 |  0.553 |
| ('india_gov_central', 10, 'none')                 |   0.44  |  0.43  |
| ('india_gov_central', 25, 'measured_early_life')  |   0.939 |  0.939 |
| ('india_gov_central', 25, 'moderate')             |   0.861 |  0.859 |
| ('india_gov_central', 25, 'none')                 |   0.742 |  0.735 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.326 |  0.326 |
| ('india_gov_state', 2, 'moderate')                |   0.214 |  0.209 |
| ('india_gov_state', 2, 'none')                    |   0.16  |  0.153 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.454 |  0.454 |
| ('india_gov_state', 5, 'moderate')                |   0.347 |  0.344 |
| ('india_gov_state', 5, 'none')                    |   0.285 |  0.278 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.654 |  0.654 |
| ('india_gov_state', 10, 'moderate')               |   0.563 |  0.56  |
| ('india_gov_state', 10, 'none')                   |   0.493 |  0.487 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.878 |  0.877 |
| ('india_gov_state', 25, 'none')                   |   0.808 |  0.804 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.532 |  0.531 |
| ('india_private_bank', 2, 'moderate')             |   0.267 |  0.254 |
| ('india_private_bank', 2, 'none')                 |   0.15  |  0.132 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.647 |  0.647 |
| ('india_private_bank', 5, 'moderate')             |   0.381 |  0.373 |
| ('india_private_bank', 5, 'none')                 |   0.239 |  0.223 |
| ('india_private_bank', 10, 'measured_early_life') |   0.794 |  0.794 |
| ('india_private_bank', 10, 'moderate')            |   0.557 |  0.55  |
| ('india_private_bank', 10, 'none')                |   0.39  |  0.376 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.844 |  0.841 |
| ('india_private_bank', 25, 'none')                |   0.671 |  0.662 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.395 |  0.394 |
| ('india_psu_bank', 2, 'moderate')                 |   0.229 |  0.222 |
| ('india_psu_bank', 2, 'none')                     |   0.153 |  0.142 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.516 |  0.516 |
| ('india_psu_bank', 5, 'moderate')                 |   0.356 |  0.35  |
| ('india_psu_bank', 5, 'none')                     |   0.265 |  0.255 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.698 |  0.698 |
| ('india_psu_bank', 10, 'moderate')                |   0.559 |  0.554 |
| ('india_psu_bank', 10, 'none')                    |   0.456 |  0.447 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.933 |
| ('india_psu_bank', 25, 'moderate')                |   0.867 |  0.865 |
| ('india_psu_bank', 25, 'none')                    |   0.763 |  0.757 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.338 |  0.337 |
| ('india_self_hosted', 2, 'moderate')              |   0.216 |  0.211 |
| ('india_self_hosted', 2, 'none')                  |   0.159 |  0.15  |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.464 |  0.464 |
| ('india_self_hosted', 5, 'moderate')              |   0.348 |  0.344 |
| ('india_self_hosted', 5, 'none')                  |   0.281 |  0.274 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.661 |  0.661 |
| ('india_self_hosted', 10, 'moderate')             |   0.562 |  0.559 |
| ('india_self_hosted', 10, 'none')                 |   0.487 |  0.48  |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.876 |  0.875 |
| ('india_self_hosted', 25, 'none')                 |   0.801 |  0.797 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.301 |          0.223 |
| ('cdn_fronted_web', 5)     |                 0.473 |          0.33  |
| ('cdn_fronted_web', 10)    |                 0.692 |          0.469 |
| ('cdn_fronted_web', 25)    |                 0.926 |          0.668 |
| ('global_bank', 2)         |                 0.378 |          0.3   |
| ('global_bank', 5)         |                 0.559 |          0.427 |
| ('global_bank', 10)        |                 0.757 |          0.568 |
| ('global_bank', 25)        |                 0.942 |          0.731 |
| ('india_fintech_pa', 2)    |                 0.381 |          0.303 |
| ('india_fintech_pa', 5)    |                 0.563 |          0.431 |
| ('india_fintech_pa', 10)   |                 0.759 |          0.572 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.734 |
| ('india_gov_central', 2)   |                 0.58  |          0.51  |
| ('india_gov_central', 5)   |                 0.736 |          0.638 |
| ('india_gov_central', 10)  |                 0.866 |          0.746 |
| ('india_gov_central', 25)  |                 0.968 |          0.841 |
| ('india_gov_state', 2)     |                 0.771 |          0.719 |
| ('india_gov_state', 5)     |                 0.866 |          0.805 |
| ('india_gov_state', 10)    |                 0.935 |          0.868 |
| ('india_gov_state', 25)    |                 0.984 |          0.917 |
| ('india_private_bank', 2)  |                 0.396 |          0.316 |
| ('india_private_bank', 5)  |                 0.579 |          0.449 |
| ('india_private_bank', 10) |                 0.771 |          0.589 |
| ('india_private_bank', 25) |                 0.945 |          0.745 |
| ('india_psu_bank', 2)      |                 0.639 |          0.573 |
| ('india_psu_bank', 5)      |                 0.779 |          0.692 |
| ('india_psu_bank', 10)     |                 0.89  |          0.787 |
| ('india_psu_bank', 25)     |                 0.973 |          0.867 |
| ('india_self_hosted', 2)   |                 0.748 |          0.694 |
| ('india_self_hosted', 5)   |                 0.852 |          0.786 |
| ('india_self_hosted', 10)  |                 0.928 |          0.855 |
| ('india_self_hosted', 25)  |                 0.982 |          0.909 |
