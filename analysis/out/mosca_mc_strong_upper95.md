# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_upper95 = 0.1615/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.1615, "zc_scenarios": {"strong_point": 0.029, "strong_upper95": 0.1615, "all_point": 0.0832, "all_upper95": 0.3004, "pooled_all_families": 0.2612, "strong_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "all_jeffreys": {"shape": 2.5, "exposure": 24.052, "mean": 0.1039}, "all_harmonised_point": 0.0767, "all_harmonised_upper95": 0.2771, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.068, "mean": 0.0959}, "strong_harmonised_point": 0.029, "strong_harmonised_upper95": 0.1615, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 34.496, "mean": 0.0435}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0832, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2612, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.2092, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3414, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0832, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2259}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.358996883008289, 0.44194522159299154, 0.4864033892192108, 0.5341107677723835, 0.5481952748146375, 0.5963950425266002, 0.6470360681676262, 0.7011296354190879, 0.7011296354190879, 0.7323796354190879, 0.7323796354190879, 0.7323796354190879, 0.7758578962886533, 0.7758578962886533, 0.7758578962886533, 0.8425245629553202, 0.8425245629553202, 0.8425245629553202, 0.9675245629553202, 0.9675245629553202, 0.9675245629553202, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463, 1.110381705812463]}, "zc_scenario_name": "strong_upper95"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.1615/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.496 |                 0.124 |          0.297 |                    0.081 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.636 |                 0.26  |          0.47  |                    0.198 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.798 |                 0.511 |          0.7   |                    0.453 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.969 |                 0.891 |          0.96  |                    0.882 |
| ('global_bank', 2)         |       0.195 |     0.449 |                 0.13  |          0.279 |                    0.089 |
| ('global_bank', 5)         |       0.344 |     0.585 |                 0.268 |          0.444 |                    0.213 |
| ('global_bank', 10)        |       0.579 |     0.757 |                 0.52  |          0.674 |                    0.469 |
| ('global_bank', 25)        |       0.9   |     0.958 |                 0.892 |          0.949 |                    0.885 |
| ('india_fintech_pa', 2)    |       0.195 |     0.447 |                 0.13  |          0.278 |                    0.089 |
| ('india_fintech_pa', 5)    |       0.344 |     0.582 |                 0.269 |          0.443 |                    0.214 |
| ('india_fintech_pa', 10)   |       0.579 |     0.756 |                 0.52  |          0.673 |                    0.469 |
| ('india_fintech_pa', 25)   |       0.9   |     0.957 |                 0.892 |          0.949 |                    0.885 |
| ('india_gov_central', 2)   |       0.195 |     0.353 |                 0.145 |          0.241 |                    0.113 |
| ('india_gov_central', 5)   |       0.344 |     0.487 |                 0.289 |          0.395 |                    0.249 |
| ('india_gov_central', 10)  |       0.579 |     0.684 |                 0.538 |          0.629 |                    0.503 |
| ('india_gov_central', 25)  |       0.9   |     0.935 |                 0.895 |          0.93  |                    0.89  |
| ('india_gov_state', 2)     |       0.195 |     0.277 |                 0.162 |          0.213 |                    0.141 |
| ('india_gov_state', 5)     |       0.344 |     0.415 |                 0.309 |          0.363 |                    0.284 |
| ('india_gov_state', 10)    |       0.579 |     0.631 |                 0.555 |          0.6   |                    0.533 |
| ('india_gov_state', 25)    |       0.9   |     0.919 |                 0.897 |          0.916 |                    0.894 |
| ('india_private_bank', 2)  |       0.195 |     0.438 |                 0.131 |          0.274 |                    0.091 |
| ('india_private_bank', 5)  |       0.344 |     0.573 |                 0.27  |          0.437 |                    0.217 |
| ('india_private_bank', 10) |       0.579 |     0.748 |                 0.522 |          0.668 |                    0.472 |
| ('india_private_bank', 25) |       0.9   |     0.955 |                 0.893 |          0.947 |                    0.885 |
| ('india_psu_bank', 2)      |       0.195 |     0.328 |                 0.149 |          0.231 |                    0.121 |
| ('india_psu_bank', 5)      |       0.344 |     0.463 |                 0.295 |          0.384 |                    0.259 |
| ('india_psu_bank', 10)     |       0.579 |     0.666 |                 0.543 |          0.619 |                    0.512 |
| ('india_psu_bank', 25)     |       0.9   |     0.93  |                 0.896 |          0.925 |                    0.891 |
| ('india_self_hosted', 2)   |       0.195 |     0.285 |                 0.159 |          0.216 |                    0.137 |
| ('india_self_hosted', 5)   |       0.344 |     0.423 |                 0.307 |          0.366 |                    0.279 |
| ('india_self_hosted', 10)  |       0.579 |     0.637 |                 0.553 |          0.602 |                    0.529 |
| ('india_self_hosted', 25)  |       0.9   |     0.92  |                 0.897 |          0.917 |                    0.894 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.694 |                 0.167 |          0.571 |                    0.144 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.798 |                 0.319 |          0.733 |                    0.295 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.892 |                 0.568 |          0.873 |                    0.556 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.619 |                 0.17  |          0.517 |                    0.148 |
| ('global_bank', 5)         |       0.344 |     0.722 |                 0.321 |          0.668 |                    0.301 |
| ('global_bank', 10)        |       0.579 |     0.838 |                 0.569 |          0.821 |                    0.559 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.616 |                 0.17  |          0.515 |                    0.148 |
| ('india_fintech_pa', 5)    |       0.344 |     0.719 |                 0.321 |          0.665 |                    0.301 |
| ('india_fintech_pa', 10)   |       0.579 |     0.835 |                 0.569 |          0.819 |                    0.559 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.466 |                 0.176 |          0.403 |                    0.159 |
| ('india_gov_central', 5)   |       0.344 |     0.576 |                 0.327 |          0.542 |                    0.312 |
| ('india_gov_central', 10)  |       0.579 |     0.736 |                 0.572 |          0.725 |                    0.565 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.94  |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.342 |                 0.183 |          0.307 |                    0.172 |
| ('india_gov_state', 5)     |       0.344 |     0.466 |                 0.334 |          0.446 |                    0.324 |
| ('india_gov_state', 10)    |       0.579 |     0.661 |                 0.575 |          0.655 |                    0.571 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.602 |                 0.17  |          0.505 |                    0.149 |
| ('india_private_bank', 5)  |       0.344 |     0.704 |                 0.322 |          0.653 |                    0.302 |
| ('india_private_bank', 10) |       0.579 |     0.825 |                 0.57  |          0.809 |                    0.559 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.962 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.425 |                 0.178 |          0.372 |                    0.163 |
| ('india_psu_bank', 5)      |       0.344 |     0.54  |                 0.329 |          0.51  |                    0.316 |
| ('india_psu_bank', 10)     |       0.579 |     0.711 |                 0.573 |          0.702 |                    0.567 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.355 |                 0.182 |          0.318 |                    0.17  |
| ('india_self_hosted', 5)   |       0.344 |     0.478 |                 0.333 |          0.456 |                    0.322 |
| ('india_self_hosted', 10)  |       0.579 |     0.669 |                 0.575 |          0.662 |                    0.57  |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.842 |                 0.195 |          0.833 |                    0.194 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.867 |                 0.343 |          0.867 |                    0.343 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.74  |                 0.195 |          0.734 |                    0.194 |
| ('global_bank', 5)         |       0.344 |     0.78  |                 0.343 |          0.779 |                    0.343 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.736 |                 0.195 |          0.73  |                    0.194 |
| ('india_fintech_pa', 5)    |       0.344 |     0.776 |                 0.343 |          0.775 |                    0.343 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.538 |                 0.195 |          0.536 |                    0.194 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.344 |          0.612 |                    0.343 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.381 |                 0.195 |          0.38  |                    0.195 |
| ('india_gov_state', 5)     |       0.344 |     0.487 |                 0.344 |          0.486 |                    0.343 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.716 |                 0.195 |          0.711 |                    0.194 |
| ('india_private_bank', 5)  |       0.344 |     0.759 |                 0.343 |          0.759 |                    0.343 |
| ('india_private_bank', 10) |       0.579 |     0.841 |                 0.579 |          0.841 |                    0.579 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.487 |                 0.195 |          0.485 |                    0.194 |
| ('india_psu_bank', 5)      |       0.344 |     0.571 |                 0.344 |          0.571 |                    0.343 |
| ('india_psu_bank', 10)     |       0.579 |     0.721 |                 0.579 |          0.721 |                    0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.398 |                 0.195 |          0.397 |                    0.195 |
| ('india_self_hosted', 5)   |       0.344 |     0.5   |                 0.344 |          0.5   |                    0.343 |
| ('india_self_hosted', 10)  |       0.579 |     0.676 |                 0.579 |          0.676 |                    0.579 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.842 |  0.842 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.694 |  0.664 |
| ('cdn_fronted_web', 2, 'none')                    |   0.496 |  0.427 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.867 |  0.867 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.798 |  0.779 |
| ('cdn_fronted_web', 5, 'none')                    |   0.636 |  0.582 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.892 |  0.887 |
| ('cdn_fronted_web', 10, 'none')                   |   0.798 |  0.77  |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.969 |  0.967 |
| ('global_bank', 2, 'measured_early_life')         |   0.74  |  0.74  |
| ('global_bank', 2, 'moderate')                    |   0.619 |  0.594 |
| ('global_bank', 2, 'none')                        |   0.449 |  0.388 |
| ('global_bank', 5, 'measured_early_life')         |   0.78  |  0.78  |
| ('global_bank', 5, 'moderate')                    |   0.722 |  0.706 |
| ('global_bank', 5, 'none')                        |   0.585 |  0.537 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.838 |  0.834 |
| ('global_bank', 10, 'none')                       |   0.757 |  0.733 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.958 |  0.956 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.736 |  0.736 |
| ('india_fintech_pa', 2, 'moderate')               |   0.616 |  0.591 |
| ('india_fintech_pa', 2, 'none')                   |   0.447 |  0.386 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.776 |  0.776 |
| ('india_fintech_pa', 5, 'moderate')               |   0.719 |  0.703 |
| ('india_fintech_pa', 5, 'none')                   |   0.582 |  0.535 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.835 |  0.831 |
| ('india_fintech_pa', 10, 'none')                  |   0.756 |  0.732 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.957 |  0.955 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.538 |  0.539 |
| ('india_gov_central', 2, 'moderate')              |   0.466 |  0.452 |
| ('india_gov_central', 2, 'none')                  |   0.353 |  0.312 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.576 |  0.568 |
| ('india_gov_central', 5, 'none')                  |   0.487 |  0.455 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.736 |  0.735 |
| ('india_gov_central', 10, 'none')                 |   0.684 |  0.669 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.935 |  0.934 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.381 |  0.381 |
| ('india_gov_state', 2, 'moderate')                |   0.342 |  0.337 |
| ('india_gov_state', 2, 'none')                    |   0.277 |  0.256 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.466 |  0.463 |
| ('india_gov_state', 5, 'none')                    |   0.415 |  0.399 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.661 |  0.661 |
| ('india_gov_state', 10, 'none')                   |   0.631 |  0.624 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.919 |  0.918 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.716 |  0.716 |
| ('india_private_bank', 2, 'moderate')             |   0.602 |  0.577 |
| ('india_private_bank', 2, 'none')                 |   0.438 |  0.379 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.759 |  0.759 |
| ('india_private_bank', 5, 'moderate')             |   0.704 |  0.69  |
| ('india_private_bank', 5, 'none')                 |   0.573 |  0.526 |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.825 |  0.821 |
| ('india_private_bank', 10, 'none')                |   0.748 |  0.725 |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.955 |  0.953 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.487 |  0.487 |
| ('india_psu_bank', 2, 'moderate')                 |   0.425 |  0.415 |
| ('india_psu_bank', 2, 'none')                     |   0.328 |  0.293 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.54  |  0.533 |
| ('india_psu_bank', 5, 'none')                     |   0.463 |  0.436 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.711 |  0.71  |
| ('india_psu_bank', 10, 'none')                    |   0.666 |  0.654 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.93  |  0.929 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.398 |  0.398 |
| ('india_self_hosted', 2, 'moderate')              |   0.355 |  0.35  |
| ('india_self_hosted', 2, 'none')                  |   0.285 |  0.262 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.478 |  0.474 |
| ('india_self_hosted', 5, 'none')                  |   0.423 |  0.405 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.669 |  0.669 |
| ('india_self_hosted', 10, 'none')                 |   0.637 |  0.629 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.92  |  0.92  |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.25  |          0.598 |
| ('cdn_fronted_web', 5)     |                 0.408 |          0.739 |
| ('cdn_fronted_web', 10)    |                 0.641 |          0.877 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.99  |
| ('global_bank', 2)         |                 0.289 |          0.62  |
| ('global_bank', 5)         |                 0.459 |          0.759 |
| ('global_bank', 10)        |                 0.686 |          0.89  |
| ('global_bank', 25)        |                 0.932 |          0.991 |
| ('india_fintech_pa', 2)    |                 0.29  |          0.621 |
| ('india_fintech_pa', 5)    |                 0.461 |          0.76  |
| ('india_fintech_pa', 10)   |                 0.688 |          0.891 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.991 |
| ('india_gov_central', 2)   |                 0.41  |          0.682 |
| ('india_gov_central', 5)   |                 0.593 |          0.812 |
| ('india_gov_central', 10)  |                 0.787 |          0.92  |
| ('india_gov_central', 25)  |                 0.957 |          0.994 |
| ('india_gov_state', 2)     |                 0.583 |          0.769 |
| ('india_gov_state', 5)     |                 0.745 |          0.874 |
| ('india_gov_state', 10)    |                 0.879 |          0.95  |
| ('india_gov_state', 25)    |                 0.977 |          0.997 |
| ('india_private_bank', 2)  |                 0.298 |          0.625 |
| ('india_private_bank', 5)  |                 0.472 |          0.764 |
| ('india_private_bank', 10) |                 0.698 |          0.893 |
| ('india_private_bank', 25) |                 0.935 |          0.992 |
| ('india_psu_bank', 2)      |                 0.455 |          0.705 |
| ('india_psu_bank', 5)      |                 0.637 |          0.829 |
| ('india_psu_bank', 10)     |                 0.816 |          0.929 |
| ('india_psu_bank', 25)     |                 0.963 |          0.995 |
| ('india_self_hosted', 2)   |                 0.558 |          0.757 |
| ('india_self_hosted', 5)   |                 0.726 |          0.866 |
| ('india_self_hosted', 10)  |                 0.868 |          0.946 |
| ('india_self_hosted', 25)  |                 0.974 |          0.996 |
