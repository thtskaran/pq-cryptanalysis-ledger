# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: pooled_all_families = 0.2579/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.2579, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0812, "all_upper95": 0.2933, "pooled_all_families": 0.2579, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 2.5, "exposure": 24.637, "mean": 0.1015}, "all_harmonised_point": 0.075, "all_harmonised_upper95": 0.2711, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.653, "mean": 0.0938}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0812, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2579, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.203, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3366, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0812, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2232}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.5092784410785001, 0.6264324220368964, 0.747107227670134, 0.7877448890171781, 0.8251186263909158, 0.852145653417943, 0.9682096547760617, 1.032792988109395, 1.032792988109395, 1.1112545265709333, 1.1588735741899807, 1.2176971036017452, 1.5785487519533943, 1.5785487519533943, 1.5785487519533943, 1.5785487519533943, 1.5785487519533943, 1.5785487519533943, 1.846405894810537, 1.846405894810537, 1.846405894810537, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706, 2.1797392281438706]}, "zc_scenario_name": "pooled_all_families"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.2579/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.646 |                 0.159 |          0.497 |                    0.13  |
| ('cdn_fronted_web', 5)     |       0.344 |     0.77  |                 0.31  |          0.683 |                    0.28  |
| ('cdn_fronted_web', 10)    |       0.579 |     0.88  |                 0.561 |          0.848 |                    0.542 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.899 |          0.978 |                    0.899 |
| ('global_bank', 2)         |       0.195 |     0.579 |                 0.162 |          0.455 |                    0.135 |
| ('global_bank', 5)         |       0.344 |     0.699 |                 0.314 |          0.628 |                    0.288 |
| ('global_bank', 10)        |       0.579 |     0.828 |                 0.563 |          0.801 |                    0.547 |
| ('global_bank', 25)        |       0.9   |     0.965 |                 0.899 |          0.965 |                    0.899 |
| ('india_fintech_pa', 2)    |       0.195 |     0.576 |                 0.162 |          0.453 |                    0.135 |
| ('india_fintech_pa', 5)    |       0.344 |     0.696 |                 0.314 |          0.625 |                    0.288 |
| ('india_fintech_pa', 10)   |       0.579 |     0.825 |                 0.563 |          0.8   |                    0.548 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.899 |          0.964 |                    0.899 |
| ('india_gov_central', 2)   |       0.195 |     0.441 |                 0.17  |          0.364 |                    0.15  |
| ('india_gov_central', 5)   |       0.344 |     0.564 |                 0.323 |          0.519 |                    0.304 |
| ('india_gov_central', 10)  |       0.579 |     0.73  |                 0.569 |          0.714 |                    0.558 |
| ('india_gov_central', 25)  |       0.9   |     0.94  |                 0.9   |          0.94  |                    0.899 |
| ('india_gov_state', 2)     |       0.195 |     0.329 |                 0.179 |          0.287 |                    0.166 |
| ('india_gov_state', 5)     |       0.344 |     0.46  |                 0.331 |          0.436 |                    0.319 |
| ('india_gov_state', 10)    |       0.579 |     0.658 |                 0.573 |          0.649 |                    0.567 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.9   |          0.921 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.563 |                 0.163 |          0.445 |                    0.136 |
| ('india_private_bank', 5)  |       0.344 |     0.683 |                 0.315 |          0.615 |                    0.289 |
| ('india_private_bank', 10) |       0.579 |     0.816 |                 0.564 |          0.791 |                    0.549 |
| ('india_private_bank', 25) |       0.9   |     0.962 |                 0.899 |          0.962 |                    0.899 |
| ('india_psu_bank', 2)      |       0.195 |     0.405 |                 0.173 |          0.339 |                    0.154 |
| ('india_psu_bank', 5)      |       0.344 |     0.53  |                 0.325 |          0.492 |                    0.309 |
| ('india_psu_bank', 10)     |       0.579 |     0.706 |                 0.57  |          0.692 |                    0.561 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.899 |
| ('india_self_hosted', 2)   |       0.195 |     0.342 |                 0.178 |          0.296 |                    0.163 |
| ('india_self_hosted', 5)   |       0.344 |     0.471 |                 0.33  |          0.445 |                    0.317 |
| ('india_self_hosted', 10)  |       0.579 |     0.666 |                 0.573 |          0.656 |                    0.566 |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.9   |          0.923 |                    0.899 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.795 |                 0.188 |          0.744 |                    0.181 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.856 |                 0.34  |          0.843 |                    0.336 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.91  |                 0.579 |          0.908 |                    0.578 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.703 |                 0.189 |          0.665 |                    0.182 |
| ('global_bank', 5)         |       0.344 |     0.771 |                 0.34  |          0.761 |                    0.337 |
| ('global_bank', 10)        |       0.579 |     0.853 |                 0.579 |          0.851 |                    0.578 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.7   |                 0.189 |          0.661 |                    0.182 |
| ('india_fintech_pa', 5)    |       0.344 |     0.767 |                 0.34  |          0.757 |                    0.337 |
| ('india_fintech_pa', 10)   |       0.579 |     0.85  |                 0.579 |          0.849 |                    0.578 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.519 |                 0.19  |          0.498 |                    0.186 |
| ('india_gov_central', 5)   |       0.344 |     0.608 |                 0.342 |          0.602 |                    0.339 |
| ('india_gov_central', 10)  |       0.579 |     0.746 |                 0.579 |          0.745 |                    0.578 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.372 |                 0.192 |          0.362 |                    0.19  |
| ('india_gov_state', 5)     |       0.344 |     0.484 |                 0.342 |          0.481 |                    0.341 |
| ('india_gov_state', 10)    |       0.579 |     0.667 |                 0.579 |          0.667 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.682 |                 0.189 |          0.646 |                    0.182 |
| ('india_private_bank', 5)  |       0.344 |     0.751 |                 0.341 |          0.742 |                    0.337 |
| ('india_private_bank', 10) |       0.579 |     0.84  |                 0.579 |          0.838 |                    0.578 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.471 |                 0.191 |          0.455 |                    0.187 |
| ('india_psu_bank', 5)      |       0.344 |     0.567 |                 0.342 |          0.563 |                    0.34  |
| ('india_psu_bank', 10)     |       0.579 |     0.72  |                 0.579 |          0.719 |                    0.578 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.388 |                 0.192 |          0.377 |                    0.189 |
| ('india_self_hosted', 5)   |       0.344 |     0.497 |                 0.342 |          0.494 |                    0.341 |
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
| ('cdn_fronted_web', 2, 'moderate')                |   0.795 |  0.79  |
| ('cdn_fronted_web', 2, 'none')                    |   0.646 |  0.614 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.868 |  0.868 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.856 |  0.854 |
| ('cdn_fronted_web', 5, 'none')                    |   0.77  |  0.75  |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.91  |  0.91  |
| ('cdn_fronted_web', 10, 'none')                   |   0.88  |  0.873 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.979 |  0.978 |
| ('global_bank', 2, 'measured_early_life')         |   0.745 |  0.745 |
| ('global_bank', 2, 'moderate')                    |   0.703 |  0.701 |
| ('global_bank', 2, 'none')                        |   0.579 |  0.552 |
| ('global_bank', 5, 'measured_early_life')         |   0.78  |  0.78  |
| ('global_bank', 5, 'moderate')                    |   0.771 |  0.769 |
| ('global_bank', 5, 'none')                        |   0.699 |  0.682 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.853 |  0.853 |
| ('global_bank', 10, 'none')                       |   0.828 |  0.822 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.965 |  0.965 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.741 |  0.741 |
| ('india_fintech_pa', 2, 'moderate')               |   0.7   |  0.697 |
| ('india_fintech_pa', 2, 'none')                   |   0.576 |  0.549 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.777 |  0.777 |
| ('india_fintech_pa', 5, 'moderate')               |   0.767 |  0.766 |
| ('india_fintech_pa', 5, 'none')                   |   0.696 |  0.68  |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.85  |  0.85  |
| ('india_fintech_pa', 10, 'none')                  |   0.825 |  0.82  |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.965 |  0.965 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.541 |  0.541 |
| ('india_gov_central', 2, 'moderate')              |   0.519 |  0.52  |
| ('india_gov_central', 2, 'none')                  |   0.441 |  0.426 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.608 |  0.607 |
| ('india_gov_central', 5, 'none')                  |   0.564 |  0.554 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.746 |  0.746 |
| ('india_gov_central', 10, 'none')                 |   0.73  |  0.727 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.94  |  0.94  |
| ('india_gov_state', 2, 'measured_early_life')     |   0.382 |  0.382 |
| ('india_gov_state', 2, 'moderate')                |   0.372 |  0.373 |
| ('india_gov_state', 2, 'none')                    |   0.329 |  0.324 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.484 |  0.484 |
| ('india_gov_state', 5, 'none')                    |   0.46  |  0.456 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.667 |  0.668 |
| ('india_gov_state', 10, 'none')                   |   0.658 |  0.657 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.921 |  0.921 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.721 |  0.721 |
| ('india_private_bank', 2, 'moderate')             |   0.682 |  0.68  |
| ('india_private_bank', 2, 'none')                 |   0.563 |  0.538 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.76  |  0.76  |
| ('india_private_bank', 5, 'moderate')             |   0.751 |  0.75  |
| ('india_private_bank', 5, 'none')                 |   0.683 |  0.667 |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.84  |  0.84  |
| ('india_private_bank', 10, 'none')                |   0.816 |  0.81  |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.962 |  0.962 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.489 |  0.489 |
| ('india_psu_bank', 2, 'moderate')                 |   0.471 |  0.472 |
| ('india_psu_bank', 2, 'none')                     |   0.405 |  0.394 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.567 |  0.567 |
| ('india_psu_bank', 5, 'none')                     |   0.53  |  0.521 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.72  |  0.72  |
| ('india_psu_bank', 10, 'none')                    |   0.706 |  0.704 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.934 |  0.934 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.399 |  0.399 |
| ('india_self_hosted', 2, 'moderate')              |   0.388 |  0.39  |
| ('india_self_hosted', 2, 'none')                  |   0.342 |  0.335 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.497 |  0.498 |
| ('india_self_hosted', 5, 'none')                  |   0.471 |  0.466 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'none')                 |   0.666 |  0.665 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.923 |  0.923 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.246 |          0.77  |
| ('cdn_fronted_web', 5)     |                 0.403 |          0.888 |
| ('cdn_fronted_web', 10)    |                 0.637 |          0.965 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.999 |
| ('global_bank', 2)         |                 0.28  |          0.786 |
| ('global_bank', 5)         |                 0.449 |          0.898 |
| ('global_bank', 10)        |                 0.681 |          0.968 |
| ('global_bank', 25)        |                 0.932 |          0.999 |
| ('india_fintech_pa', 2)    |                 0.281 |          0.786 |
| ('india_fintech_pa', 5)    |                 0.451 |          0.898 |
| ('india_fintech_pa', 10)   |                 0.683 |          0.969 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.999 |
| ('india_gov_central', 2)   |                 0.385 |          0.824 |
| ('india_gov_central', 5)   |                 0.573 |          0.921 |
| ('india_gov_central', 10)  |                 0.779 |          0.977 |
| ('india_gov_central', 25)  |                 0.957 |          1     |
| ('india_gov_state', 2)     |                 0.543 |          0.872 |
| ('india_gov_state', 5)     |                 0.72  |          0.947 |
| ('india_gov_state', 10)    |                 0.87  |          0.986 |
| ('india_gov_state', 25)    |                 0.976 |          1     |
| ('india_private_bank', 2)  |                 0.289 |          0.79  |
| ('india_private_bank', 5)  |                 0.461 |          0.9   |
| ('india_private_bank', 10) |                 0.691 |          0.969 |
| ('india_private_bank', 25) |                 0.935 |          0.999 |
| ('india_psu_bank', 2)      |                 0.426 |          0.837 |
| ('india_psu_bank', 5)      |                 0.614 |          0.929 |
| ('india_psu_bank', 10)     |                 0.807 |          0.98  |
| ('india_psu_bank', 25)     |                 0.963 |          1     |
| ('india_self_hosted', 2)   |                 0.52  |          0.865 |
| ('india_self_hosted', 5)   |                 0.7   |          0.944 |
| ('india_self_hosted', 10)  |                 0.86  |          0.985 |
| ('india_self_hosted', 25)  |                 0.974 |          1     |
