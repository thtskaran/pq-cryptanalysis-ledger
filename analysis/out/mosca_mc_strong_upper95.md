# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_upper95 = 0.1588/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.1588, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.36566354967495585, 0.4477601901866253, 0.49172950974335095, 0.538873533805396, 0.55295804084765, 0.5767675646571737, 0.6261578085596131, 0.6788258612276659, 0.6788258612276659, 0.7091288915306961, 0.7091288915306961, 0.7091288915306961, 0.7526071524002615, 0.7526071524002615, 0.7526071524002615, 0.8192738190669284, 0.8192738190669284, 0.8192738190669284, 0.9442738190669284, 0.9442738190669284, 0.9442738190669284, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712]}, "zc_scenario_name": "strong_upper95"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.1588/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.491 |                 0.123 |          0.29  |                    0.079 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.631 |                 0.258 |          0.463 |                    0.195 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.794 |                 0.509 |          0.693 |                    0.449 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.969 |                 0.89  |          0.958 |                    0.881 |
| ('global_bank', 2)         |       0.195 |     0.444 |                 0.128 |          0.273 |                    0.088 |
| ('global_bank', 5)         |       0.344 |     0.58  |                 0.267 |          0.437 |                    0.211 |
| ('global_bank', 10)        |       0.579 |     0.754 |                 0.518 |          0.669 |                    0.465 |
| ('global_bank', 25)        |       0.9   |     0.957 |                 0.892 |          0.948 |                    0.884 |
| ('india_fintech_pa', 2)    |       0.195 |     0.442 |                 0.129 |          0.272 |                    0.088 |
| ('india_fintech_pa', 5)    |       0.344 |     0.578 |                 0.267 |          0.436 |                    0.211 |
| ('india_fintech_pa', 10)   |       0.579 |     0.753 |                 0.518 |          0.668 |                    0.466 |
| ('india_fintech_pa', 25)   |       0.9   |     0.956 |                 0.892 |          0.947 |                    0.884 |
| ('india_gov_central', 2)   |       0.195 |     0.35  |                 0.144 |          0.237 |                    0.112 |
| ('india_gov_central', 5)   |       0.344 |     0.484 |                 0.288 |          0.391 |                    0.247 |
| ('india_gov_central', 10)  |       0.579 |     0.682 |                 0.537 |          0.626 |                    0.5   |
| ('india_gov_central', 25)  |       0.9   |     0.935 |                 0.895 |          0.929 |                    0.889 |
| ('india_gov_state', 2)     |       0.195 |     0.275 |                 0.161 |          0.211 |                    0.14  |
| ('india_gov_state', 5)     |       0.344 |     0.414 |                 0.308 |          0.36  |                    0.283 |
| ('india_gov_state', 10)    |       0.579 |     0.63  |                 0.554 |          0.598 |                    0.532 |
| ('india_gov_state', 25)    |       0.9   |     0.918 |                 0.897 |          0.915 |                    0.894 |
| ('india_private_bank', 2)  |       0.195 |     0.433 |                 0.129 |          0.268 |                    0.089 |
| ('india_private_bank', 5)  |       0.344 |     0.568 |                 0.269 |          0.431 |                    0.214 |
| ('india_private_bank', 10) |       0.579 |     0.745 |                 0.52  |          0.663 |                    0.469 |
| ('india_private_bank', 25) |       0.9   |     0.954 |                 0.892 |          0.946 |                    0.884 |
| ('india_psu_bank', 2)      |       0.195 |     0.325 |                 0.148 |          0.228 |                    0.12  |
| ('india_psu_bank', 5)      |       0.344 |     0.46  |                 0.294 |          0.38  |                    0.257 |
| ('india_psu_bank', 10)     |       0.579 |     0.664 |                 0.542 |          0.616 |                    0.51  |
| ('india_psu_bank', 25)     |       0.9   |     0.929 |                 0.895 |          0.924 |                    0.891 |
| ('india_self_hosted', 2)   |       0.195 |     0.283 |                 0.159 |          0.213 |                    0.136 |
| ('india_self_hosted', 5)   |       0.344 |     0.421 |                 0.306 |          0.363 |                    0.278 |
| ('india_self_hosted', 10)  |       0.579 |     0.635 |                 0.552 |          0.6   |                    0.528 |
| ('india_self_hosted', 25)  |       0.9   |     0.92  |                 0.897 |          0.917 |                    0.893 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.689 |                 0.166 |          0.563 |                    0.142 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.795 |                 0.317 |          0.727 |                    0.293 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.891 |                 0.567 |          0.87  |                    0.555 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.615 |                 0.169 |          0.51  |                    0.146 |
| ('global_bank', 5)         |       0.344 |     0.719 |                 0.32  |          0.663 |                    0.299 |
| ('global_bank', 10)        |       0.579 |     0.837 |                 0.569 |          0.819 |                    0.557 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.965 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.612 |                 0.169 |          0.508 |                    0.146 |
| ('india_fintech_pa', 5)    |       0.344 |     0.716 |                 0.32  |          0.66  |                    0.299 |
| ('india_fintech_pa', 10)   |       0.579 |     0.834 |                 0.569 |          0.817 |                    0.558 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.463 |                 0.175 |          0.398 |                    0.158 |
| ('india_gov_central', 5)   |       0.344 |     0.574 |                 0.327 |          0.538 |                    0.311 |
| ('india_gov_central', 10)  |       0.579 |     0.736 |                 0.572 |          0.724 |                    0.564 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.94  |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.34  |                 0.182 |          0.305 |                    0.171 |
| ('india_gov_state', 5)     |       0.344 |     0.465 |                 0.333 |          0.444 |                    0.323 |
| ('india_gov_state', 10)    |       0.579 |     0.661 |                 0.575 |          0.654 |                    0.57  |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.921 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.597 |                 0.169 |          0.498 |                    0.147 |
| ('india_private_bank', 5)  |       0.344 |     0.702 |                 0.321 |          0.648 |                    0.3   |
| ('india_private_bank', 10) |       0.579 |     0.824 |                 0.569 |          0.807 |                    0.558 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.962 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.423 |                 0.177 |          0.368 |                    0.161 |
| ('india_psu_bank', 5)      |       0.344 |     0.538 |                 0.329 |          0.507 |                    0.314 |
| ('india_psu_bank', 10)     |       0.579 |     0.711 |                 0.573 |          0.7   |                    0.566 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.354 |                 0.181 |          0.315 |                    0.169 |
| ('india_self_hosted', 5)   |       0.344 |     0.476 |                 0.332 |          0.454 |                    0.321 |
| ('india_self_hosted', 10)  |       0.579 |     0.669 |                 0.575 |          0.661 |                    0.569 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.841 |                 0.194 |          0.832 |                    0.193 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.867 |                 0.343 |          0.866 |                    0.343 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.739 |                 0.195 |          0.733 |                    0.194 |
| ('global_bank', 5)         |       0.344 |     0.779 |                 0.343 |          0.779 |                    0.343 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.735 |                 0.195 |          0.729 |                    0.194 |
| ('india_fintech_pa', 5)    |       0.344 |     0.776 |                 0.343 |          0.775 |                    0.343 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.538 |                 0.195 |          0.535 |                    0.194 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.343 |          0.612 |                    0.343 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.381 |                 0.195 |          0.379 |                    0.195 |
| ('india_gov_state', 5)     |       0.344 |     0.487 |                 0.344 |          0.486 |                    0.343 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.716 |                 0.195 |          0.71  |                    0.194 |
| ('india_private_bank', 5)  |       0.344 |     0.759 |                 0.343 |          0.759 |                    0.343 |
| ('india_private_bank', 10) |       0.579 |     0.841 |                 0.579 |          0.841 |                    0.579 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.487 |                 0.195 |          0.484 |                    0.194 |
| ('india_psu_bank', 5)      |       0.344 |     0.571 |                 0.344 |          0.571 |                    0.343 |
| ('india_psu_bank', 10)     |       0.579 |     0.721 |                 0.579 |          0.721 |                    0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.398 |                 0.195 |          0.396 |                    0.195 |
| ('india_self_hosted', 5)   |       0.344 |     0.5   |                 0.344 |          0.5   |                    0.343 |
| ('india_self_hosted', 10)  |       0.579 |     0.676 |                 0.579 |          0.676 |                    0.579 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.841 |  0.841 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.689 |  0.657 |
| ('cdn_fronted_web', 2, 'none')                    |   0.491 |  0.42  |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.867 |  0.867 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.795 |  0.775 |
| ('cdn_fronted_web', 5, 'none')                    |   0.631 |  0.576 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.891 |  0.886 |
| ('cdn_fronted_web', 10, 'none')                   |   0.794 |  0.765 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.969 |  0.966 |
| ('global_bank', 2, 'measured_early_life')         |   0.739 |  0.739 |
| ('global_bank', 2, 'moderate')                    |   0.615 |  0.588 |
| ('global_bank', 2, 'none')                        |   0.444 |  0.382 |
| ('global_bank', 5, 'measured_early_life')         |   0.779 |  0.779 |
| ('global_bank', 5, 'moderate')                    |   0.719 |  0.703 |
| ('global_bank', 5, 'none')                        |   0.58  |  0.532 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.837 |  0.832 |
| ('global_bank', 10, 'none')                       |   0.754 |  0.729 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.957 |  0.955 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.735 |  0.735 |
| ('india_fintech_pa', 2, 'moderate')               |   0.612 |  0.585 |
| ('india_fintech_pa', 2, 'none')                   |   0.442 |  0.38  |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.776 |  0.776 |
| ('india_fintech_pa', 5, 'moderate')               |   0.716 |  0.7   |
| ('india_fintech_pa', 5, 'none')                   |   0.578 |  0.53  |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.834 |  0.83  |
| ('india_fintech_pa', 10, 'none')                  |   0.753 |  0.728 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.956 |  0.954 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.538 |  0.539 |
| ('india_gov_central', 2, 'moderate')              |   0.463 |  0.448 |
| ('india_gov_central', 2, 'none')                  |   0.35  |  0.308 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.574 |  0.565 |
| ('india_gov_central', 5, 'none')                  |   0.484 |  0.452 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.736 |  0.734 |
| ('india_gov_central', 10, 'none')                 |   0.682 |  0.666 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.935 |  0.933 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.381 |  0.381 |
| ('india_gov_state', 2, 'moderate')                |   0.34  |  0.335 |
| ('india_gov_state', 2, 'none')                    |   0.275 |  0.253 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.465 |  0.462 |
| ('india_gov_state', 5, 'none')                    |   0.414 |  0.397 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.661 |  0.661 |
| ('india_gov_state', 10, 'none')                   |   0.63  |  0.623 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.918 |  0.918 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.716 |  0.716 |
| ('india_private_bank', 2, 'moderate')             |   0.597 |  0.572 |
| ('india_private_bank', 2, 'none')                 |   0.433 |  0.373 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.759 |  0.759 |
| ('india_private_bank', 5, 'moderate')             |   0.702 |  0.686 |
| ('india_private_bank', 5, 'none')                 |   0.568 |  0.521 |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.824 |  0.82  |
| ('india_private_bank', 10, 'none')                |   0.745 |  0.721 |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.954 |  0.952 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.487 |  0.487 |
| ('india_psu_bank', 2, 'moderate')                 |   0.423 |  0.411 |
| ('india_psu_bank', 2, 'none')                     |   0.325 |  0.29  |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.538 |  0.531 |
| ('india_psu_bank', 5, 'none')                     |   0.46  |  0.433 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.711 |  0.71  |
| ('india_psu_bank', 10, 'none')                    |   0.664 |  0.651 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.929 |  0.928 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.398 |  0.398 |
| ('india_self_hosted', 2, 'moderate')              |   0.354 |  0.347 |
| ('india_self_hosted', 2, 'none')                  |   0.283 |  0.259 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.476 |  0.473 |
| ('india_self_hosted', 5, 'none')                  |   0.421 |  0.402 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.669 |  0.669 |
| ('india_self_hosted', 10, 'none')                 |   0.635 |  0.627 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.92  |  0.919 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.25  |          0.592 |
| ('cdn_fronted_web', 5)     |                 0.409 |          0.733 |
| ('cdn_fronted_web', 10)    |                 0.641 |          0.873 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.989 |
| ('global_bank', 2)         |                 0.289 |          0.614 |
| ('global_bank', 5)         |                 0.46  |          0.753 |
| ('global_bank', 10)        |                 0.687 |          0.887 |
| ('global_bank', 25)        |                 0.932 |          0.991 |
| ('india_fintech_pa', 2)    |                 0.291 |          0.615 |
| ('india_fintech_pa', 5)    |                 0.462 |          0.754 |
| ('india_fintech_pa', 10)   |                 0.689 |          0.887 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.991 |
| ('india_gov_central', 2)   |                 0.411 |          0.677 |
| ('india_gov_central', 5)   |                 0.594 |          0.808 |
| ('india_gov_central', 10)  |                 0.788 |          0.918 |
| ('india_gov_central', 25)  |                 0.957 |          0.994 |
| ('india_gov_state', 2)     |                 0.585 |          0.766 |
| ('india_gov_state', 5)     |                 0.746 |          0.872 |
| ('india_gov_state', 10)    |                 0.879 |          0.949 |
| ('india_gov_state', 25)    |                 0.977 |          0.996 |
| ('india_private_bank', 2)  |                 0.299 |          0.619 |
| ('india_private_bank', 5)  |                 0.473 |          0.759 |
| ('india_private_bank', 10) |                 0.698 |          0.89  |
| ('india_private_bank', 25) |                 0.935 |          0.991 |
| ('india_psu_bank', 2)      |                 0.457 |          0.7   |
| ('india_psu_bank', 5)      |                 0.638 |          0.826 |
| ('india_psu_bank', 10)     |                 0.816 |          0.927 |
| ('india_psu_bank', 25)     |                 0.963 |          0.995 |
| ('india_self_hosted', 2)   |                 0.56  |          0.753 |
| ('india_self_hosted', 5)   |                 0.726 |          0.863 |
| ('india_self_hosted', 10)  |                 0.869 |          0.945 |
| ('india_self_hosted', 25)  |                 0.974 |          0.996 |
