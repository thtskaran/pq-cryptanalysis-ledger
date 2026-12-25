# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_upper95 = 0.1588/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.1588, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0812, "all_upper95": 0.2933, "pooled_all_families": 0.2579, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 2.5, "exposure": 24.637, "mean": 0.1015}, "all_harmonised_point": 0.075, "all_harmonised_upper95": 0.2711, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.653, "mean": 0.0938}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0812, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2579, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.203, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3366, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0812, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2232}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.3523743664519978, 0.43447100696366725, 0.4784403265203929, 0.525584350582438, 0.539668857624692, 0.5634783814342157, 0.6128686253366551, 0.6655366780047078, 0.6655366780047078, 0.6958397083077381, 0.6958397083077381, 0.6958397083077381, 0.7393179691773035, 0.7393179691773035, 0.7393179691773035, 0.8059846358439704, 0.8059846358439704, 0.8059846358439704, 0.9309846358439704, 0.9309846358439704, 0.9309846358439704, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132]}, "zc_scenario_name": "strong_upper95"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.1588/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.489 |                 0.122 |          0.289 |                    0.078 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.63  |                 0.257 |          0.461 |                    0.195 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.794 |                 0.509 |          0.693 |                    0.448 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.969 |                 0.89  |          0.958 |                    0.881 |
| ('global_bank', 2)         |       0.195 |     0.443 |                 0.128 |          0.271 |                    0.087 |
| ('global_bank', 5)         |       0.344 |     0.579 |                 0.266 |          0.436 |                    0.21  |
| ('global_bank', 10)        |       0.579 |     0.754 |                 0.518 |          0.668 |                    0.465 |
| ('global_bank', 25)        |       0.9   |     0.957 |                 0.892 |          0.948 |                    0.884 |
| ('india_fintech_pa', 2)    |       0.195 |     0.441 |                 0.128 |          0.271 |                    0.087 |
| ('india_fintech_pa', 5)    |       0.344 |     0.577 |                 0.267 |          0.435 |                    0.211 |
| ('india_fintech_pa', 10)   |       0.579 |     0.752 |                 0.518 |          0.667 |                    0.465 |
| ('india_fintech_pa', 25)   |       0.9   |     0.956 |                 0.892 |          0.947 |                    0.884 |
| ('india_gov_central', 2)   |       0.195 |     0.349 |                 0.143 |          0.236 |                    0.111 |
| ('india_gov_central', 5)   |       0.344 |     0.484 |                 0.287 |          0.39  |                    0.246 |
| ('india_gov_central', 10)  |       0.579 |     0.681 |                 0.537 |          0.625 |                    0.5   |
| ('india_gov_central', 25)  |       0.9   |     0.935 |                 0.895 |          0.929 |                    0.889 |
| ('india_gov_state', 2)     |       0.195 |     0.274 |                 0.161 |          0.21  |                    0.139 |
| ('india_gov_state', 5)     |       0.344 |     0.413 |                 0.308 |          0.36  |                    0.282 |
| ('india_gov_state', 10)    |       0.579 |     0.63  |                 0.554 |          0.597 |                    0.531 |
| ('india_gov_state', 25)    |       0.9   |     0.918 |                 0.897 |          0.915 |                    0.894 |
| ('india_private_bank', 2)  |       0.195 |     0.432 |                 0.129 |          0.267 |                    0.089 |
| ('india_private_bank', 5)  |       0.344 |     0.568 |                 0.268 |          0.43  |                    0.213 |
| ('india_private_bank', 10) |       0.579 |     0.745 |                 0.52  |          0.662 |                    0.468 |
| ('india_private_bank', 25) |       0.9   |     0.954 |                 0.892 |          0.945 |                    0.884 |
| ('india_psu_bank', 2)      |       0.195 |     0.324 |                 0.148 |          0.227 |                    0.119 |
| ('india_psu_bank', 5)      |       0.344 |     0.46  |                 0.293 |          0.379 |                    0.257 |
| ('india_psu_bank', 10)     |       0.579 |     0.664 |                 0.542 |          0.615 |                    0.51  |
| ('india_psu_bank', 25)     |       0.9   |     0.929 |                 0.895 |          0.924 |                    0.891 |
| ('india_self_hosted', 2)   |       0.195 |     0.282 |                 0.158 |          0.212 |                    0.136 |
| ('india_self_hosted', 5)   |       0.344 |     0.42  |                 0.306 |          0.363 |                    0.278 |
| ('india_self_hosted', 10)  |       0.579 |     0.635 |                 0.552 |          0.6   |                    0.528 |
| ('india_self_hosted', 25)  |       0.9   |     0.92  |                 0.897 |          0.916 |                    0.893 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.688 |                 0.166 |          0.561 |                    0.141 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.794 |                 0.317 |          0.725 |                    0.292 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.891 |                 0.567 |          0.87  |                    0.554 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.613 |                 0.168 |          0.508 |                    0.145 |
| ('global_bank', 5)         |       0.344 |     0.718 |                 0.32  |          0.661 |                    0.298 |
| ('global_bank', 10)        |       0.579 |     0.836 |                 0.568 |          0.818 |                    0.557 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.965 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.61  |                 0.168 |          0.506 |                    0.146 |
| ('india_fintech_pa', 5)    |       0.344 |     0.715 |                 0.32  |          0.659 |                    0.298 |
| ('india_fintech_pa', 10)   |       0.579 |     0.834 |                 0.568 |          0.816 |                    0.557 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.461 |                 0.175 |          0.396 |                    0.157 |
| ('india_gov_central', 5)   |       0.344 |     0.574 |                 0.326 |          0.537 |                    0.31  |
| ('india_gov_central', 10)  |       0.579 |     0.735 |                 0.572 |          0.723 |                    0.564 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.94  |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.339 |                 0.182 |          0.303 |                    0.17  |
| ('india_gov_state', 5)     |       0.344 |     0.464 |                 0.333 |          0.443 |                    0.323 |
| ('india_gov_state', 10)    |       0.579 |     0.661 |                 0.575 |          0.654 |                    0.57  |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.921 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.596 |                 0.169 |          0.495 |                    0.146 |
| ('india_private_bank', 5)  |       0.344 |     0.701 |                 0.32  |          0.646 |                    0.299 |
| ('india_private_bank', 10) |       0.579 |     0.824 |                 0.569 |          0.806 |                    0.558 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.962 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.422 |                 0.177 |          0.366 |                    0.161 |
| ('india_psu_bank', 5)      |       0.344 |     0.537 |                 0.328 |          0.506 |                    0.314 |
| ('india_psu_bank', 10)     |       0.579 |     0.71  |                 0.573 |          0.7   |                    0.566 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.353 |                 0.181 |          0.314 |                    0.168 |
| ('india_self_hosted', 5)   |       0.344 |     0.476 |                 0.332 |          0.453 |                    0.321 |
| ('india_self_hosted', 10)  |       0.579 |     0.669 |                 0.574 |          0.661 |                    0.569 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.841 |                 0.194 |          0.831 |                    0.193 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.867 |                 0.343 |          0.866 |                    0.343 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.739 |                 0.194 |          0.732 |                    0.194 |
| ('global_bank', 5)         |       0.344 |     0.779 |                 0.343 |          0.779 |                    0.343 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.735 |                 0.194 |          0.728 |                    0.194 |
| ('india_fintech_pa', 5)    |       0.344 |     0.776 |                 0.343 |          0.775 |                    0.343 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.538 |                 0.195 |          0.535 |                    0.194 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.343 |          0.612 |                    0.343 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.38  |                 0.195 |          0.379 |                    0.195 |
| ('india_gov_state', 5)     |       0.344 |     0.487 |                 0.344 |          0.486 |                    0.343 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.715 |                 0.194 |          0.709 |                    0.194 |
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
| ('cdn_fronted_web', 2, 'moderate')                |   0.688 |  0.655 |
| ('cdn_fronted_web', 2, 'none')                    |   0.489 |  0.418 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.867 |  0.867 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.794 |  0.774 |
| ('cdn_fronted_web', 5, 'none')                    |   0.63  |  0.575 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.891 |  0.885 |
| ('cdn_fronted_web', 10, 'none')                   |   0.794 |  0.764 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.969 |  0.966 |
| ('global_bank', 2, 'measured_early_life')         |   0.739 |  0.739 |
| ('global_bank', 2, 'moderate')                    |   0.613 |  0.586 |
| ('global_bank', 2, 'none')                        |   0.443 |  0.38  |
| ('global_bank', 5, 'measured_early_life')         |   0.779 |  0.779 |
| ('global_bank', 5, 'moderate')                    |   0.718 |  0.701 |
| ('global_bank', 5, 'none')                        |   0.579 |  0.53  |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.836 |  0.832 |
| ('global_bank', 10, 'none')                       |   0.754 |  0.729 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.957 |  0.955 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.735 |  0.735 |
| ('india_fintech_pa', 2, 'moderate')               |   0.61  |  0.583 |
| ('india_fintech_pa', 2, 'none')                   |   0.441 |  0.378 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.776 |  0.776 |
| ('india_fintech_pa', 5, 'moderate')               |   0.715 |  0.699 |
| ('india_fintech_pa', 5, 'none')                   |   0.577 |  0.528 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.834 |  0.83  |
| ('india_fintech_pa', 10, 'none')                  |   0.752 |  0.727 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.956 |  0.954 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.538 |  0.538 |
| ('india_gov_central', 2, 'moderate')              |   0.461 |  0.446 |
| ('india_gov_central', 2, 'none')                  |   0.349 |  0.307 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.574 |  0.564 |
| ('india_gov_central', 5, 'none')                  |   0.484 |  0.451 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.735 |  0.733 |
| ('india_gov_central', 10, 'none')                 |   0.681 |  0.666 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.935 |  0.933 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.38  |  0.381 |
| ('india_gov_state', 2, 'moderate')                |   0.339 |  0.334 |
| ('india_gov_state', 2, 'none')                    |   0.274 |  0.252 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.464 |  0.461 |
| ('india_gov_state', 5, 'none')                    |   0.413 |  0.396 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.661 |  0.661 |
| ('india_gov_state', 10, 'none')                   |   0.63  |  0.623 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.918 |  0.918 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.715 |  0.715 |
| ('india_private_bank', 2, 'moderate')             |   0.596 |  0.57  |
| ('india_private_bank', 2, 'none')                 |   0.432 |  0.371 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.759 |  0.759 |
| ('india_private_bank', 5, 'moderate')             |   0.701 |  0.685 |
| ('india_private_bank', 5, 'none')                 |   0.568 |  0.52  |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.824 |  0.82  |
| ('india_private_bank', 10, 'none')                |   0.745 |  0.72  |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.954 |  0.952 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.487 |  0.487 |
| ('india_psu_bank', 2, 'moderate')                 |   0.422 |  0.41  |
| ('india_psu_bank', 2, 'none')                     |   0.324 |  0.288 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.537 |  0.53  |
| ('india_psu_bank', 5, 'none')                     |   0.46  |  0.432 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.71  |  0.709 |
| ('india_psu_bank', 10, 'none')                    |   0.664 |  0.651 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.929 |  0.928 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.398 |  0.398 |
| ('india_self_hosted', 2, 'moderate')              |   0.353 |  0.346 |
| ('india_self_hosted', 2, 'none')                  |   0.282 |  0.258 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.476 |  0.472 |
| ('india_self_hosted', 5, 'none')                  |   0.42  |  0.402 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.669 |  0.669 |
| ('india_self_hosted', 10, 'none')                 |   0.635 |  0.627 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.92  |  0.919 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.25  |          0.591 |
| ('cdn_fronted_web', 5)     |                 0.408 |          0.732 |
| ('cdn_fronted_web', 10)    |                 0.641 |          0.873 |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.989 |
| ('global_bank', 2)         |                 0.289 |          0.612 |
| ('global_bank', 5)         |                 0.46  |          0.753 |
| ('global_bank', 10)        |                 0.687 |          0.886 |
| ('global_bank', 25)        |                 0.932 |          0.99  |
| ('india_fintech_pa', 2)    |                 0.291 |          0.613 |
| ('india_fintech_pa', 5)    |                 0.462 |          0.754 |
| ('india_fintech_pa', 10)   |                 0.689 |          0.887 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.991 |
| ('india_gov_central', 2)   |                 0.411 |          0.676 |
| ('india_gov_central', 5)   |                 0.594 |          0.807 |
| ('india_gov_central', 10)  |                 0.788 |          0.917 |
| ('india_gov_central', 25)  |                 0.957 |          0.994 |
| ('india_gov_state', 2)     |                 0.585 |          0.765 |
| ('india_gov_state', 5)     |                 0.746 |          0.871 |
| ('india_gov_state', 10)    |                 0.879 |          0.948 |
| ('india_gov_state', 25)    |                 0.977 |          0.996 |
| ('india_private_bank', 2)  |                 0.299 |          0.618 |
| ('india_private_bank', 5)  |                 0.473 |          0.758 |
| ('india_private_bank', 10) |                 0.698 |          0.889 |
| ('india_private_bank', 25) |                 0.935 |          0.991 |
| ('india_psu_bank', 2)      |                 0.457 |          0.699 |
| ('india_psu_bank', 5)      |                 0.638 |          0.825 |
| ('india_psu_bank', 10)     |                 0.817 |          0.926 |
| ('india_psu_bank', 25)     |                 0.963 |          0.994 |
| ('india_self_hosted', 2)   |                 0.561 |          0.752 |
| ('india_self_hosted', 5)   |                 0.727 |          0.862 |
| ('india_self_hosted', 10)  |                 0.869 |          0.944 |
| ('india_self_hosted', 25)  |                 0.974 |          0.996 |
