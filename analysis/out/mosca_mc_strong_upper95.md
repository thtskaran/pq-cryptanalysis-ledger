# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_upper95 = 0.1588/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.1588, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.30091624671242556, 0.383012887224095, 0.42698220678082066, 0.47412623084286576, 0.4882107378851197, 0.5120202616946434, 0.5614105055970828, 0.6140785582651356, 0.6140785582651356, 0.6443815885681659, 0.6443815885681659, 0.6443815885681659, 0.6878598494377313, 0.6878598494377313, 0.6878598494377313, 0.7545265161043981, 0.7545265161043981, 0.7545265161043981, 0.8795265161043981, 0.8795265161043981, 0.8795265161043981, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541, 1.022383658961541]}, "zc_scenario_name": "strong_upper95"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.1588/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.485 |                 0.121 |          0.284 |                    0.076 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.627 |                 0.256 |          0.456 |                    0.192 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.791 |                 0.507 |          0.689 |                    0.446 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.968 |                 0.89  |          0.958 |                    0.88  |
| ('global_bank', 2)         |       0.195 |     0.439 |                 0.126 |          0.266 |                    0.085 |
| ('global_bank', 5)         |       0.344 |     0.576 |                 0.265 |          0.431 |                    0.208 |
| ('global_bank', 10)        |       0.579 |     0.752 |                 0.516 |          0.665 |                    0.462 |
| ('global_bank', 25)        |       0.9   |     0.957 |                 0.892 |          0.947 |                    0.883 |
| ('india_fintech_pa', 2)    |       0.195 |     0.437 |                 0.127 |          0.266 |                    0.086 |
| ('india_fintech_pa', 5)    |       0.344 |     0.574 |                 0.265 |          0.43  |                    0.208 |
| ('india_fintech_pa', 10)   |       0.579 |     0.75  |                 0.517 |          0.664 |                    0.463 |
| ('india_fintech_pa', 25)   |       0.9   |     0.956 |                 0.892 |          0.947 |                    0.883 |
| ('india_gov_central', 2)   |       0.195 |     0.345 |                 0.142 |          0.232 |                    0.11  |
| ('india_gov_central', 5)   |       0.344 |     0.481 |                 0.286 |          0.386 |                    0.244 |
| ('india_gov_central', 10)  |       0.579 |     0.68  |                 0.536 |          0.622 |                    0.498 |
| ('india_gov_central', 25)  |       0.9   |     0.935 |                 0.894 |          0.929 |                    0.889 |
| ('india_gov_state', 2)     |       0.195 |     0.272 |                 0.16  |          0.207 |                    0.138 |
| ('india_gov_state', 5)     |       0.344 |     0.411 |                 0.307 |          0.357 |                    0.281 |
| ('india_gov_state', 10)    |       0.579 |     0.629 |                 0.553 |          0.595 |                    0.53  |
| ('india_gov_state', 25)    |       0.9   |     0.918 |                 0.897 |          0.915 |                    0.894 |
| ('india_private_bank', 2)  |       0.195 |     0.428 |                 0.128 |          0.262 |                    0.087 |
| ('india_private_bank', 5)  |       0.344 |     0.564 |                 0.267 |          0.425 |                    0.211 |
| ('india_private_bank', 10) |       0.579 |     0.743 |                 0.518 |          0.659 |                    0.466 |
| ('india_private_bank', 25) |       0.9   |     0.954 |                 0.892 |          0.945 |                    0.884 |
| ('india_psu_bank', 2)      |       0.195 |     0.321 |                 0.147 |          0.223 |                    0.118 |
| ('india_psu_bank', 5)      |       0.344 |     0.457 |                 0.292 |          0.376 |                    0.255 |
| ('india_psu_bank', 10)     |       0.579 |     0.662 |                 0.541 |          0.612 |                    0.508 |
| ('india_psu_bank', 25)     |       0.9   |     0.929 |                 0.895 |          0.924 |                    0.89  |
| ('india_self_hosted', 2)   |       0.195 |     0.28  |                 0.157 |          0.209 |                    0.134 |
| ('india_self_hosted', 5)   |       0.344 |     0.418 |                 0.304 |          0.36  |                    0.276 |
| ('india_self_hosted', 10)  |       0.579 |     0.634 |                 0.551 |          0.598 |                    0.526 |
| ('india_self_hosted', 25)  |       0.9   |     0.92  |                 0.897 |          0.916 |                    0.893 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.681 |                 0.164 |          0.551 |                    0.138 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.79  |                 0.315 |          0.719 |                    0.289 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.889 |                 0.566 |          0.867 |                    0.552 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.607 |                 0.166 |          0.498 |                    0.142 |
| ('global_bank', 5)         |       0.344 |     0.715 |                 0.318 |          0.655 |                    0.295 |
| ('global_bank', 10)        |       0.579 |     0.835 |                 0.568 |          0.816 |                    0.555 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.965 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.604 |                 0.166 |          0.496 |                    0.143 |
| ('india_fintech_pa', 5)    |       0.344 |     0.711 |                 0.318 |          0.652 |                    0.295 |
| ('india_fintech_pa', 10)   |       0.579 |     0.833 |                 0.568 |          0.814 |                    0.556 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.457 |                 0.173 |          0.389 |                    0.155 |
| ('india_gov_central', 5)   |       0.344 |     0.571 |                 0.325 |          0.532 |                    0.308 |
| ('india_gov_central', 10)  |       0.579 |     0.734 |                 0.571 |          0.721 |                    0.562 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.94  |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.336 |                 0.181 |          0.298 |                    0.168 |
| ('india_gov_state', 5)     |       0.344 |     0.462 |                 0.332 |          0.44  |                    0.321 |
| ('india_gov_state', 10)    |       0.579 |     0.66  |                 0.574 |          0.653 |                    0.569 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.921 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.59  |                 0.167 |          0.486 |                    0.143 |
| ('india_private_bank', 5)  |       0.344 |     0.697 |                 0.319 |          0.64  |                    0.296 |
| ('india_private_bank', 10) |       0.579 |     0.823 |                 0.568 |          0.804 |                    0.556 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.962 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.418 |                 0.175 |          0.359 |                    0.158 |
| ('india_psu_bank', 5)      |       0.344 |     0.535 |                 0.327 |          0.501 |                    0.312 |
| ('india_psu_bank', 10)     |       0.579 |     0.71  |                 0.572 |          0.698 |                    0.564 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.35  |                 0.18  |          0.308 |                    0.167 |
| ('india_self_hosted', 5)   |       0.344 |     0.474 |                 0.331 |          0.45  |                    0.319 |
| ('india_self_hosted', 10)  |       0.579 |     0.668 |                 0.574 |          0.66  |                    0.568 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.84  |                 0.194 |          0.829 |                    0.193 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.867 |                 0.343 |          0.866 |                    0.343 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.738 |                 0.194 |          0.73  |                    0.193 |
| ('global_bank', 5)         |       0.344 |     0.779 |                 0.343 |          0.778 |                    0.343 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.734 |                 0.194 |          0.726 |                    0.193 |
| ('india_fintech_pa', 5)    |       0.344 |     0.776 |                 0.343 |          0.775 |                    0.343 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.537 |                 0.195 |          0.533 |                    0.194 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.343 |          0.612 |                    0.343 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.38  |                 0.195 |          0.378 |                    0.194 |
| ('india_gov_state', 5)     |       0.344 |     0.486 |                 0.344 |          0.486 |                    0.343 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.714 |                 0.194 |          0.707 |                    0.193 |
| ('india_private_bank', 5)  |       0.344 |     0.759 |                 0.343 |          0.758 |                    0.343 |
| ('india_private_bank', 10) |       0.579 |     0.841 |                 0.579 |          0.841 |                    0.579 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.486 |                 0.195 |          0.483 |                    0.194 |
| ('india_psu_bank', 5)      |       0.344 |     0.571 |                 0.343 |          0.57  |                    0.343 |
| ('india_psu_bank', 10)     |       0.579 |     0.721 |                 0.579 |          0.721 |                    0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.397 |                 0.195 |          0.395 |                    0.194 |
| ('india_self_hosted', 5)   |       0.344 |     0.5   |                 0.343 |          0.5   |                    0.343 |
| ('india_self_hosted', 10)  |       0.579 |     0.676 |                 0.579 |          0.676 |                    0.579 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.84  |  0.839 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.681 |  0.645 |
| ('cdn_fronted_web', 2, 'none')                    |   0.485 |  0.409 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.867 |  0.867 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.79  |  0.768 |
| ('cdn_fronted_web', 5, 'none')                    |   0.627 |  0.568 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.889 |  0.883 |
| ('cdn_fronted_web', 10, 'none')                   |   0.791 |  0.761 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.968 |  0.966 |
| ('global_bank', 2, 'measured_early_life')         |   0.738 |  0.738 |
| ('global_bank', 2, 'moderate')                    |   0.607 |  0.577 |
| ('global_bank', 2, 'none')                        |   0.439 |  0.372 |
| ('global_bank', 5, 'measured_early_life')         |   0.779 |  0.779 |
| ('global_bank', 5, 'moderate')                    |   0.715 |  0.696 |
| ('global_bank', 5, 'none')                        |   0.576 |  0.524 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.835 |  0.83  |
| ('global_bank', 10, 'none')                       |   0.752 |  0.725 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.957 |  0.954 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.734 |  0.734 |
| ('india_fintech_pa', 2, 'moderate')               |   0.604 |  0.574 |
| ('india_fintech_pa', 2, 'none')                   |   0.437 |  0.371 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.776 |  0.776 |
| ('india_fintech_pa', 5, 'moderate')               |   0.711 |  0.693 |
| ('india_fintech_pa', 5, 'none')                   |   0.574 |  0.523 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.833 |  0.828 |
| ('india_fintech_pa', 10, 'none')                  |   0.75  |  0.724 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.956 |  0.954 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.537 |  0.538 |
| ('india_gov_central', 2, 'moderate')              |   0.457 |  0.44  |
| ('india_gov_central', 2, 'none')                  |   0.345 |  0.301 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.571 |  0.561 |
| ('india_gov_central', 5, 'none')                  |   0.481 |  0.446 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.734 |  0.732 |
| ('india_gov_central', 10, 'none')                 |   0.68  |  0.663 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.935 |  0.933 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.38  |  0.381 |
| ('india_gov_state', 2, 'moderate')                |   0.336 |  0.33  |
| ('india_gov_state', 2, 'none')                    |   0.272 |  0.249 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.486 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.462 |  0.459 |
| ('india_gov_state', 5, 'none')                    |   0.411 |  0.393 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.66  |  0.66  |
| ('india_gov_state', 10, 'none')                   |   0.629 |  0.621 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.918 |  0.917 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.714 |  0.714 |
| ('india_private_bank', 2, 'moderate')             |   0.59  |  0.561 |
| ('india_private_bank', 2, 'none')                 |   0.428 |  0.363 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.759 |  0.759 |
| ('india_private_bank', 5, 'moderate')             |   0.697 |  0.679 |
| ('india_private_bank', 5, 'none')                 |   0.564 |  0.514 |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.823 |  0.818 |
| ('india_private_bank', 10, 'none')                |   0.743 |  0.717 |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.954 |  0.952 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.486 |  0.487 |
| ('india_psu_bank', 2, 'moderate')                 |   0.418 |  0.405 |
| ('india_psu_bank', 2, 'none')                     |   0.321 |  0.283 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.535 |  0.527 |
| ('india_psu_bank', 5, 'none')                     |   0.457 |  0.428 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.71  |  0.708 |
| ('india_psu_bank', 10, 'none')                    |   0.662 |  0.649 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.929 |  0.928 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.397 |  0.398 |
| ('india_self_hosted', 2, 'moderate')              |   0.35  |  0.342 |
| ('india_self_hosted', 2, 'none')                  |   0.28  |  0.254 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.474 |  0.47  |
| ('india_self_hosted', 5, 'none')                  |   0.418 |  0.399 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.668 |  0.668 |
| ('india_self_hosted', 10, 'none')                 |   0.634 |  0.625 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.92  |  0.919 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.249 |          0.585 |
| ('cdn_fronted_web', 5)     |                 0.408 |          0.728 |
| ('cdn_fronted_web', 10)    |                 0.641 |          0.871 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.989 |
| ('global_bank', 2)         |                 0.288 |          0.607 |
| ('global_bank', 5)         |                 0.459 |          0.749 |
| ('global_bank', 10)        |                 0.687 |          0.884 |
| ('global_bank', 25)        |                 0.932 |          0.99  |
| ('india_fintech_pa', 2)    |                 0.29  |          0.608 |
| ('india_fintech_pa', 5)    |                 0.462 |          0.75  |
| ('india_fintech_pa', 10)   |                 0.689 |          0.885 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.99  |
| ('india_gov_central', 2)   |                 0.411 |          0.671 |
| ('india_gov_central', 5)   |                 0.595 |          0.804 |
| ('india_gov_central', 10)  |                 0.788 |          0.915 |
| ('india_gov_central', 25)  |                 0.957 |          0.994 |
| ('india_gov_state', 2)     |                 0.587 |          0.761 |
| ('india_gov_state', 5)     |                 0.747 |          0.869 |
| ('india_gov_state', 10)    |                 0.879 |          0.947 |
| ('india_gov_state', 25)    |                 0.977 |          0.996 |
| ('india_private_bank', 2)  |                 0.298 |          0.613 |
| ('india_private_bank', 5)  |                 0.472 |          0.754 |
| ('india_private_bank', 10) |                 0.698 |          0.887 |
| ('india_private_bank', 25) |                 0.935 |          0.991 |
| ('india_psu_bank', 2)      |                 0.458 |          0.695 |
| ('india_psu_bank', 5)      |                 0.639 |          0.822 |
| ('india_psu_bank', 10)     |                 0.817 |          0.925 |
| ('india_psu_bank', 25)     |                 0.963 |          0.994 |
| ('india_self_hosted', 2)   |                 0.562 |          0.748 |
| ('india_self_hosted', 5)   |                 0.728 |          0.86  |
| ('india_self_hosted', 10)  |                 0.869 |          0.943 |
| ('india_self_hosted', 25)  |                 0.974 |          0.996 |
