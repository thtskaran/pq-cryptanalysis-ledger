# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: pooled_all_families = 0.2612/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.2612, "zc_scenarios": {"strong_point": 0.029, "strong_upper95": 0.1615, "all_point": 0.0832, "all_upper95": 0.3004, "pooled_all_families": 0.2612, "strong_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "all_jeffreys": {"shape": 2.5, "exposure": 24.052, "mean": 0.1039}, "all_harmonised_point": 0.0767, "all_harmonised_upper95": 0.2771, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.068, "mean": 0.0959}, "strong_harmonised_point": 0.029, "strong_harmonised_upper95": 0.1615, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0832, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2612, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.2092, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3414, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0832, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2259}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.5092784410785001, 0.6264324220368964, 0.747107227670134, 0.7877448890171781, 0.8251186263909158, 0.8799234311957207, 0.9994596547760617, 1.0662004779128806, 1.0662004779128806, 1.1478671445795472, 1.1954861921985946, 1.2543097216103591, 1.6151613699620082, 1.6151613699620082, 1.6151613699620082, 1.6151613699620082, 1.6151613699620082, 1.6151613699620082, 1.883018512819151, 1.883018512819151, 1.883018512819151, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845, 2.2163518461524845]}, "zc_scenario_name": "pooled_all_families"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.2612/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.65  |                 0.16  |          0.504 |                    0.132 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.772 |                 0.311 |          0.688 |                    0.282 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.881 |                 0.562 |          0.851 |                    0.544 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.899 |          0.978 |                    0.899 |
| ('global_bank', 2)         |       0.195 |     0.583 |                 0.163 |          0.461 |                    0.137 |
| ('global_bank', 5)         |       0.344 |     0.702 |                 0.315 |          0.632 |                    0.289 |
| ('global_bank', 10)        |       0.579 |     0.829 |                 0.564 |          0.804 |                    0.549 |
| ('global_bank', 25)        |       0.9   |     0.965 |                 0.899 |          0.965 |                    0.899 |
| ('india_fintech_pa', 2)    |       0.195 |     0.58  |                 0.163 |          0.459 |                    0.137 |
| ('india_fintech_pa', 5)    |       0.344 |     0.699 |                 0.315 |          0.63  |                    0.29  |
| ('india_fintech_pa', 10)   |       0.579 |     0.827 |                 0.564 |          0.802 |                    0.549 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.899 |          0.964 |                    0.899 |
| ('india_gov_central', 2)   |       0.195 |     0.444 |                 0.171 |          0.368 |                    0.151 |
| ('india_gov_central', 5)   |       0.344 |     0.565 |                 0.324 |          0.522 |                    0.305 |
| ('india_gov_central', 10)  |       0.579 |     0.731 |                 0.569 |          0.715 |                    0.559 |
| ('india_gov_central', 25)  |       0.9   |     0.94  |                 0.9   |          0.94  |                    0.899 |
| ('india_gov_state', 2)     |       0.195 |     0.331 |                 0.18  |          0.29  |                    0.166 |
| ('india_gov_state', 5)     |       0.344 |     0.461 |                 0.331 |          0.437 |                    0.32  |
| ('india_gov_state', 10)    |       0.579 |     0.659 |                 0.573 |          0.65  |                    0.567 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.9   |          0.921 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.567 |                 0.163 |          0.451 |                    0.138 |
| ('india_private_bank', 5)  |       0.344 |     0.686 |                 0.316 |          0.619 |                    0.291 |
| ('india_private_bank', 10) |       0.579 |     0.817 |                 0.565 |          0.793 |                    0.55  |
| ('india_private_bank', 25) |       0.9   |     0.962 |                 0.899 |          0.962 |                    0.899 |
| ('india_psu_bank', 2)      |       0.195 |     0.407 |                 0.173 |          0.343 |                    0.155 |
| ('india_psu_bank', 5)      |       0.344 |     0.531 |                 0.326 |          0.494 |                    0.31  |
| ('india_psu_bank', 10)     |       0.579 |     0.707 |                 0.57  |          0.693 |                    0.561 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.899 |
| ('india_self_hosted', 2)   |       0.195 |     0.344 |                 0.178 |          0.299 |                    0.164 |
| ('india_self_hosted', 5)   |       0.344 |     0.472 |                 0.331 |          0.447 |                    0.318 |
| ('india_self_hosted', 10)  |       0.579 |     0.667 |                 0.573 |          0.657 |                    0.566 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.923 |                    0.9   |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.797 |                 0.188 |          0.748 |                    0.182 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.856 |                 0.34  |          0.844 |                    0.336 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.91  |                 0.579 |          0.908 |                    0.578 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.705 |                 0.189 |          0.668 |                    0.183 |
| ('global_bank', 5)         |       0.344 |     0.771 |                 0.341 |          0.762 |                    0.337 |
| ('global_bank', 10)        |       0.579 |     0.853 |                 0.579 |          0.852 |                    0.578 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.702 |                 0.189 |          0.665 |                    0.183 |
| ('india_fintech_pa', 5)    |       0.344 |     0.768 |                 0.341 |          0.758 |                    0.337 |
| ('india_fintech_pa', 10)   |       0.579 |     0.851 |                 0.579 |          0.849 |                    0.578 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.52  |                 0.191 |          0.501 |                    0.186 |
| ('india_gov_central', 5)   |       0.344 |     0.608 |                 0.342 |          0.603 |                    0.339 |
| ('india_gov_central', 10)  |       0.579 |     0.746 |                 0.579 |          0.746 |                    0.578 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.372 |                 0.193 |          0.363 |                    0.19  |
| ('india_gov_state', 5)     |       0.344 |     0.484 |                 0.343 |          0.482 |                    0.341 |
| ('india_gov_state', 10)    |       0.579 |     0.667 |                 0.579 |          0.667 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.684 |                 0.189 |          0.649 |                    0.183 |
| ('india_private_bank', 5)  |       0.344 |     0.751 |                 0.341 |          0.743 |                    0.338 |
| ('india_private_bank', 10) |       0.579 |     0.84  |                 0.579 |          0.838 |                    0.578 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.472 |                 0.191 |          0.457 |                    0.187 |
| ('india_psu_bank', 5)      |       0.344 |     0.567 |                 0.342 |          0.563 |                    0.34  |
| ('india_psu_bank', 10)     |       0.579 |     0.72  |                 0.579 |          0.719 |                    0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.389 |                 0.192 |          0.379 |                    0.189 |
| ('india_self_hosted', 5)   |       0.344 |     0.498 |                 0.342 |          0.495 |                    0.341 |
| ('india_self_hosted', 10)  |       0.579 |     0.676 |                 0.579 |          0.675 |                    0.579 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.85  |                 0.195 |          0.849 |                    0.195 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.868 |                 0.344 |          0.868 |                    0.344 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.745 |                 0.195 |          0.745 |                    0.195 |
| ('global_bank', 5)         |       0.344 |     0.78  |                 0.344 |          0.78  |                    0.344 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.741 |                 0.195 |          0.74  |                    0.195 |
| ('india_fintech_pa', 5)    |       0.344 |     0.777 |                 0.344 |          0.777 |                    0.344 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.541 |                 0.195 |          0.541 |                    0.195 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.344 |          0.613 |                    0.344 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.382 |                 0.195 |          0.382 |                    0.195 |
| ('india_gov_state', 5)     |       0.344 |     0.487 |                 0.344 |          0.487 |                    0.344 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.721 |                 0.195 |          0.721 |                    0.195 |
| ('india_private_bank', 5)  |       0.344 |     0.76  |                 0.344 |          0.76  |                    0.344 |
| ('india_private_bank', 10) |       0.579 |     0.841 |                 0.579 |          0.841 |                    0.579 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.489 |                 0.195 |          0.489 |                    0.195 |
| ('india_psu_bank', 5)      |       0.344 |     0.571 |                 0.344 |          0.571 |                    0.344 |
| ('india_psu_bank', 10)     |       0.579 |     0.721 |                 0.579 |          0.721 |                    0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.399 |                 0.195 |          0.399 |                    0.195 |
| ('india_self_hosted', 5)   |       0.344 |     0.5   |                 0.344 |          0.5   |                    0.344 |
| ('india_self_hosted', 10)  |       0.579 |     0.676 |                 0.579 |          0.676 |                    0.579 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.85  |  0.85  |
| ('cdn_fronted_web', 2, 'moderate')                |   0.797 |  0.793 |
| ('cdn_fronted_web', 2, 'none')                    |   0.65  |  0.619 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.868 |  0.868 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.856 |  0.855 |
| ('cdn_fronted_web', 5, 'none')                    |   0.772 |  0.754 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.91  |  0.91  |
| ('cdn_fronted_web', 10, 'none')                   |   0.881 |  0.874 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.979 |  0.978 |
| ('global_bank', 2, 'measured_early_life')         |   0.745 |  0.745 |
| ('global_bank', 2, 'moderate')                    |   0.705 |  0.703 |
| ('global_bank', 2, 'none')                        |   0.583 |  0.557 |
| ('global_bank', 5, 'measured_early_life')         |   0.78  |  0.78  |
| ('global_bank', 5, 'moderate')                    |   0.771 |  0.77  |
| ('global_bank', 5, 'none')                        |   0.702 |  0.686 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.853 |  0.853 |
| ('global_bank', 10, 'none')                       |   0.829 |  0.823 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.965 |  0.965 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.741 |  0.741 |
| ('india_fintech_pa', 2, 'moderate')               |   0.702 |  0.699 |
| ('india_fintech_pa', 2, 'none')                   |   0.58  |  0.554 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.777 |  0.777 |
| ('india_fintech_pa', 5, 'moderate')               |   0.768 |  0.766 |
| ('india_fintech_pa', 5, 'none')                   |   0.699 |  0.683 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.851 |  0.85  |
| ('india_fintech_pa', 10, 'none')                  |   0.827 |  0.821 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.965 |  0.965 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.541 |  0.541 |
| ('india_gov_central', 2, 'moderate')              |   0.52  |  0.521 |
| ('india_gov_central', 2, 'none')                  |   0.444 |  0.43  |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.608 |  0.608 |
| ('india_gov_central', 5, 'none')                  |   0.565 |  0.556 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.746 |  0.747 |
| ('india_gov_central', 10, 'none')                 |   0.731 |  0.728 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.94  |  0.94  |
| ('india_gov_state', 2, 'measured_early_life')     |   0.382 |  0.382 |
| ('india_gov_state', 2, 'moderate')                |   0.372 |  0.374 |
| ('india_gov_state', 2, 'none')                    |   0.331 |  0.326 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.484 |  0.484 |
| ('india_gov_state', 5, 'none')                    |   0.461 |  0.457 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.667 |  0.668 |
| ('india_gov_state', 10, 'none')                   |   0.659 |  0.658 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.921 |  0.921 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.721 |  0.721 |
| ('india_private_bank', 2, 'moderate')             |   0.684 |  0.682 |
| ('india_private_bank', 2, 'none')                 |   0.567 |  0.542 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.76  |  0.76  |
| ('india_private_bank', 5, 'moderate')             |   0.751 |  0.75  |
| ('india_private_bank', 5, 'none')                 |   0.686 |  0.67  |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.84  |  0.84  |
| ('india_private_bank', 10, 'none')                |   0.817 |  0.811 |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.962 |  0.962 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.489 |  0.489 |
| ('india_psu_bank', 2, 'moderate')                 |   0.472 |  0.473 |
| ('india_psu_bank', 2, 'none')                     |   0.407 |  0.396 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.567 |  0.567 |
| ('india_psu_bank', 5, 'none')                     |   0.531 |  0.523 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.72  |  0.72  |
| ('india_psu_bank', 10, 'none')                    |   0.707 |  0.705 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.934 |  0.934 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.399 |  0.399 |
| ('india_self_hosted', 2, 'moderate')              |   0.389 |  0.39  |
| ('india_self_hosted', 2, 'none')                  |   0.344 |  0.337 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.498 |  0.498 |
| ('india_self_hosted', 5, 'none')                  |   0.472 |  0.468 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'none')                 |   0.667 |  0.665 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.924 |  0.924 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.246 |          0.775 |
| ('cdn_fronted_web', 5)     |                 0.403 |          0.891 |
| ('cdn_fronted_web', 10)    |                 0.637 |          0.966 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.999 |
| ('global_bank', 2)         |                 0.279 |          0.791 |
| ('global_bank', 5)         |                 0.449 |          0.901 |
| ('global_bank', 10)        |                 0.681 |          0.97  |
| ('global_bank', 25)        |                 0.932 |          0.999 |
| ('india_fintech_pa', 2)    |                 0.281 |          0.791 |
| ('india_fintech_pa', 5)    |                 0.451 |          0.901 |
| ('india_fintech_pa', 10)   |                 0.682 |          0.97  |
| ('india_fintech_pa', 25)   |                 0.932 |          0.999 |
| ('india_gov_central', 2)   |                 0.385 |          0.829 |
| ('india_gov_central', 5)   |                 0.572 |          0.924 |
| ('india_gov_central', 10)  |                 0.778 |          0.978 |
| ('india_gov_central', 25)  |                 0.957 |          1     |
| ('india_gov_state', 2)     |                 0.542 |          0.876 |
| ('india_gov_state', 5)     |                 0.719 |          0.949 |
| ('india_gov_state', 10)    |                 0.87  |          0.986 |
| ('india_gov_state', 25)    |                 0.976 |          1     |
| ('india_private_bank', 2)  |                 0.288 |          0.795 |
| ('india_private_bank', 5)  |                 0.461 |          0.903 |
| ('india_private_bank', 10) |                 0.691 |          0.971 |
| ('india_private_bank', 25) |                 0.935 |          0.999 |
| ('india_psu_bank', 2)      |                 0.425 |          0.842 |
| ('india_psu_bank', 5)      |                 0.614 |          0.931 |
| ('india_psu_bank', 10)     |                 0.807 |          0.981 |
| ('india_psu_bank', 25)     |                 0.963 |          1     |
| ('india_self_hosted', 2)   |                 0.519 |          0.869 |
| ('india_self_hosted', 5)   |                 0.7   |          0.946 |
| ('india_self_hosted', 10)  |                 0.86  |          0.985 |
| ('india_self_hosted', 25)  |                 0.974 |          1     |
