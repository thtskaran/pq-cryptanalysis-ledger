# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point = 0.0285/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.0285, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0812, "all_upper95": 0.2933, "pooled_all_families": 0.2579, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 2.5, "exposure": 24.637, "mean": 0.1015}, "all_harmonised_point": 0.075, "all_harmonised_upper95": 0.2711, "all_harmonised_jeffreys": {"shape": 2.5, "exposure": 26.653, "mean": 0.0938}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0812, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.2579, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.203, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.3366, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0812, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.2232}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.3523743664519978, 0.43447100696366725, 0.4784403265203929, 0.525584350582438, 0.539668857624692, 0.5634783814342157, 0.6128686253366551, 0.6655366780047078, 0.6655366780047078, 0.6958397083077381, 0.6958397083077381, 0.6958397083077381, 0.7393179691773035, 0.7393179691773035, 0.7393179691773035, 0.8059846358439704, 0.8059846358439704, 0.8059846358439704, 0.9309846358439704, 0.9309846358439704, 0.9309846358439704, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132, 1.0738417787011132]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.0285/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.151 |                 0.045 |          0.033 |                    0.015 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.228 |                 0.108 |          0.075 |                    0.046 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.356 |                 0.247 |          0.166 |                    0.13  |
| ('cdn_fronted_web', 25)    |       0.9   |     0.618 |                 0.573 |          0.41  |                    0.384 |
| ('global_bank', 2)         |       0.195 |     0.149 |                 0.056 |          0.044 |                    0.028 |
| ('global_bank', 5)         |       0.344 |     0.235 |                 0.132 |          0.1   |                    0.075 |
| ('global_bank', 10)        |       0.579 |     0.381 |                 0.289 |          0.216 |                    0.185 |
| ('global_bank', 25)        |       0.9   |     0.658 |                 0.62  |          0.479 |                    0.457 |
| ('india_fintech_pa', 2)    |       0.195 |     0.148 |                 0.057 |          0.045 |                    0.029 |
| ('india_fintech_pa', 5)    |       0.344 |     0.235 |                 0.133 |          0.101 |                    0.076 |
| ('india_fintech_pa', 10)   |       0.579 |     0.382 |                 0.29  |          0.218 |                    0.187 |
| ('india_fintech_pa', 25)   |       0.9   |     0.659 |                 0.622 |          0.482 |                    0.46  |
| ('india_gov_central', 2)   |       0.195 |     0.15  |                 0.087 |          0.077 |                    0.065 |
| ('india_gov_central', 5)   |       0.344 |     0.256 |                 0.189 |          0.163 |                    0.146 |
| ('india_gov_central', 10)  |       0.579 |     0.437 |                 0.379 |          0.326 |                    0.306 |
| ('india_gov_central', 25)  |       0.9   |     0.739 |                 0.715 |          0.62  |                    0.607 |
| ('india_gov_state', 2)     |       0.195 |     0.159 |                 0.123 |          0.115 |                    0.108 |
| ('india_gov_state', 5)     |       0.344 |     0.284 |                 0.246 |          0.229 |                    0.219 |
| ('india_gov_state', 10)    |       0.579 |     0.491 |                 0.46  |          0.427 |                    0.415 |
| ('india_gov_state', 25)    |       0.9   |     0.806 |                 0.794 |          0.739 |                    0.731 |
| ('india_private_bank', 2)  |       0.195 |     0.148 |                 0.059 |          0.047 |                    0.031 |
| ('india_private_bank', 5)  |       0.344 |     0.236 |                 0.137 |          0.106 |                    0.082 |
| ('india_private_bank', 10) |       0.579 |     0.386 |                 0.298 |          0.227 |                    0.197 |
| ('india_private_bank', 25) |       0.9   |     0.667 |                 0.63  |          0.495 |                    0.474 |
| ('india_psu_bank', 2)      |       0.195 |     0.152 |                 0.097 |          0.087 |                    0.077 |
| ('india_psu_bank', 5)      |       0.344 |     0.263 |                 0.206 |          0.182 |                    0.168 |
| ('india_psu_bank', 10)     |       0.579 |     0.454 |                 0.404 |          0.357 |                    0.339 |
| ('india_psu_bank', 25)     |       0.9   |     0.76  |                 0.74  |          0.658 |                    0.646 |
| ('india_self_hosted', 2)   |       0.195 |     0.157 |                 0.118 |          0.11  |                    0.102 |
| ('india_self_hosted', 5)   |       0.344 |     0.28  |                 0.239 |          0.22  |                    0.209 |
| ('india_self_hosted', 10)  |       0.579 |     0.485 |                 0.45  |          0.415 |                    0.402 |
| ('india_self_hosted', 25)  |       0.9   |     0.799 |                 0.785 |          0.725 |                    0.717 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.283 |                 0.08  |          0.103 |                    0.036 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.394 |                 0.175 |          0.19  |                    0.096 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.554 |                 0.369 |          0.349 |                    0.245 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.827 |                 0.762 |          0.702 |                    0.649 |
| ('global_bank', 2)         |       0.195 |     0.266 |                 0.089 |          0.108 |                    0.048 |
| ('global_bank', 5)         |       0.344 |     0.38  |                 0.193 |          0.203 |                    0.121 |
| ('global_bank', 10)        |       0.579 |     0.553 |                 0.397 |          0.377 |                    0.288 |
| ('global_bank', 25)        |       0.9   |     0.837 |                 0.783 |          0.732 |                    0.687 |
| ('india_fintech_pa', 2)    |       0.195 |     0.266 |                 0.09  |          0.108 |                    0.048 |
| ('india_fintech_pa', 5)    |       0.344 |     0.38  |                 0.194 |          0.204 |                    0.122 |
| ('india_fintech_pa', 10)   |       0.579 |     0.553 |                 0.398 |          0.378 |                    0.29  |
| ('india_fintech_pa', 25)   |       0.9   |     0.838 |                 0.784 |          0.733 |                    0.689 |
| ('india_gov_central', 2)   |       0.195 |     0.235 |                 0.114 |          0.124 |                    0.081 |
| ('india_gov_central', 5)   |       0.344 |     0.358 |                 0.235 |          0.238 |                    0.182 |
| ('india_gov_central', 10)  |       0.579 |     0.554 |                 0.456 |          0.439 |                    0.381 |
| ('india_gov_central', 25)  |       0.9   |     0.859 |                 0.825 |          0.791 |                    0.763 |
| ('india_gov_state', 2)     |       0.195 |     0.212 |                 0.141 |          0.146 |                    0.119 |
| ('india_gov_state', 5)     |       0.344 |     0.345 |                 0.277 |          0.276 |                    0.243 |
| ('india_gov_state', 10)    |       0.579 |     0.561 |                 0.507 |          0.495 |                    0.463 |
| ('india_gov_state', 25)    |       0.9   |     0.876 |                 0.858 |          0.838 |                    0.823 |
| ('india_private_bank', 2)  |       0.195 |     0.262 |                 0.091 |          0.109 |                    0.05  |
| ('india_private_bank', 5)  |       0.344 |     0.377 |                 0.197 |          0.206 |                    0.127 |
| ('india_private_bank', 10) |       0.579 |     0.552 |                 0.403 |          0.383 |                    0.298 |
| ('india_private_bank', 25) |       0.9   |     0.84  |                 0.788 |          0.738 |                    0.696 |
| ('india_psu_bank', 2)      |       0.195 |     0.227 |                 0.122 |          0.13  |                    0.091 |
| ('india_psu_bank', 5)      |       0.344 |     0.353 |                 0.248 |          0.249 |                    0.2   |
| ('india_psu_bank', 10)     |       0.579 |     0.556 |                 0.472 |          0.456 |                    0.407 |
| ('india_psu_bank', 25)     |       0.9   |     0.864 |                 0.836 |          0.806 |                    0.782 |
| ('india_self_hosted', 2)   |       0.195 |     0.214 |                 0.138 |          0.143 |                    0.114 |
| ('india_self_hosted', 5)   |       0.344 |     0.346 |                 0.272 |          0.271 |                    0.235 |
| ('india_self_hosted', 10)  |       0.579 |     0.56  |                 0.501 |          0.488 |                    0.453 |
| ('india_self_hosted', 25)  |       0.9   |     0.874 |                 0.854 |          0.833 |                    0.817 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.595 |                 0.155 |          0.432 |                    0.124 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.715 |                 0.297 |          0.595 |                    0.258 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.847 |                 0.544 |          0.787 |                    0.511 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.974 |                 0.896 |          0.969 |                    0.891 |
| ('global_bank', 2)         |       0.195 |     0.54  |                 0.159 |          0.404 |                    0.13  |
| ('global_bank', 5)         |       0.344 |     0.657 |                 0.303 |          0.559 |                    0.269 |
| ('global_bank', 10)        |       0.579 |     0.802 |                 0.55  |          0.754 |                    0.522 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.896 |          0.958 |                    0.893 |
| ('india_fintech_pa', 2)    |       0.195 |     0.538 |                 0.159 |          0.402 |                    0.13  |
| ('india_fintech_pa', 5)    |       0.344 |     0.655 |                 0.303 |          0.558 |                    0.269 |
| ('india_fintech_pa', 10)   |       0.579 |     0.8   |                 0.55  |          0.753 |                    0.523 |
| ('india_fintech_pa', 25)   |       0.9   |     0.961 |                 0.896 |          0.958 |                    0.893 |
| ('india_gov_central', 2)   |       0.195 |     0.423 |                 0.168 |          0.339 |                    0.147 |
| ('india_gov_central', 5)   |       0.344 |     0.543 |                 0.317 |          0.485 |                    0.293 |
| ('india_gov_central', 10)  |       0.579 |     0.718 |                 0.561 |          0.69  |                    0.544 |
| ('india_gov_central', 25)  |       0.9   |     0.938 |                 0.898 |          0.936 |                    0.896 |
| ('india_gov_state', 2)     |       0.195 |     0.324 |                 0.179 |          0.28  |                    0.165 |
| ('india_gov_state', 5)     |       0.344 |     0.453 |                 0.328 |          0.424 |                    0.315 |
| ('india_gov_state', 10)    |       0.579 |     0.653 |                 0.57  |          0.64  |                    0.561 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.92  |                    0.898 |
| ('india_private_bank', 2)  |       0.195 |     0.527 |                 0.159 |          0.397 |                    0.132 |
| ('india_private_bank', 5)  |       0.344 |     0.644 |                 0.304 |          0.551 |                    0.271 |
| ('india_private_bank', 10) |       0.579 |     0.792 |                 0.551 |          0.747 |                    0.525 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.955 |                    0.893 |
| ('india_psu_bank', 2)      |       0.195 |     0.392 |                 0.171 |          0.321 |                    0.152 |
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
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.595 |  0.594 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.283 |  0.268 |
| ('cdn_fronted_web', 2, 'none')                    |   0.151 |  0.13  |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.715 |  0.715 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.394 |  0.384 |
| ('cdn_fronted_web', 5, 'none')                    |   0.228 |  0.211 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.847 |  0.846 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.554 |  0.546 |
| ('cdn_fronted_web', 10, 'none')                   |   0.356 |  0.341 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.974 |  0.974 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.827 |  0.824 |
| ('cdn_fronted_web', 25, 'none')                   |   0.618 |  0.608 |
| ('global_bank', 2, 'measured_early_life')         |   0.54  |  0.539 |
| ('global_bank', 2, 'moderate')                    |   0.266 |  0.253 |
| ('global_bank', 2, 'none')                        |   0.149 |  0.13  |
| ('global_bank', 5, 'measured_early_life')         |   0.657 |  0.657 |
| ('global_bank', 5, 'moderate')                    |   0.38  |  0.371 |
| ('global_bank', 5, 'none')                        |   0.235 |  0.218 |
| ('global_bank', 10, 'measured_early_life')        |   0.802 |  0.802 |
| ('global_bank', 10, 'moderate')                   |   0.553 |  0.545 |
| ('global_bank', 10, 'none')                       |   0.381 |  0.366 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.837 |  0.834 |
| ('global_bank', 25, 'none')                       |   0.658 |  0.649 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.538 |  0.537 |
| ('india_fintech_pa', 2, 'moderate')               |   0.266 |  0.253 |
| ('india_fintech_pa', 2, 'none')                   |   0.148 |  0.13  |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.655 |  0.655 |
| ('india_fintech_pa', 5, 'moderate')               |   0.38  |  0.37  |
| ('india_fintech_pa', 5, 'none')                   |   0.235 |  0.219 |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.8   |  0.8   |
| ('india_fintech_pa', 10, 'moderate')              |   0.553 |  0.545 |
| ('india_fintech_pa', 10, 'none')                  |   0.382 |  0.368 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.961 |  0.961 |
| ('india_fintech_pa', 25, 'moderate')              |   0.838 |  0.835 |
| ('india_fintech_pa', 25, 'none')                  |   0.659 |  0.65  |
| ('india_gov_central', 2, 'measured_early_life')   |   0.423 |  0.423 |
| ('india_gov_central', 2, 'moderate')              |   0.235 |  0.226 |
| ('india_gov_central', 2, 'none')                  |   0.15  |  0.137 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.543 |  0.543 |
| ('india_gov_central', 5, 'moderate')              |   0.358 |  0.351 |
| ('india_gov_central', 5, 'none')                  |   0.256 |  0.244 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.718 |  0.718 |
| ('india_gov_central', 10, 'moderate')             |   0.554 |  0.549 |
| ('india_gov_central', 10, 'none')                 |   0.437 |  0.427 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.938 |  0.938 |
| ('india_gov_central', 25, 'moderate')             |   0.859 |  0.856 |
| ('india_gov_central', 25, 'none')                 |   0.739 |  0.732 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.324 |  0.324 |
| ('india_gov_state', 2, 'moderate')                |   0.212 |  0.207 |
| ('india_gov_state', 2, 'none')                    |   0.159 |  0.151 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.453 |  0.453 |
| ('india_gov_state', 5, 'moderate')                |   0.345 |  0.342 |
| ('india_gov_state', 5, 'none')                    |   0.284 |  0.277 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.653 |  0.653 |
| ('india_gov_state', 10, 'moderate')               |   0.561 |  0.558 |
| ('india_gov_state', 10, 'none')                   |   0.491 |  0.486 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.876 |  0.875 |
| ('india_gov_state', 25, 'none')                   |   0.806 |  0.803 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.527 |  0.527 |
| ('india_private_bank', 2, 'moderate')             |   0.262 |  0.25  |
| ('india_private_bank', 2, 'none')                 |   0.148 |  0.13  |
| ('india_private_bank', 5, 'measured_early_life')  |   0.644 |  0.644 |
| ('india_private_bank', 5, 'moderate')             |   0.377 |  0.368 |
| ('india_private_bank', 5, 'none')                 |   0.236 |  0.22  |
| ('india_private_bank', 10, 'measured_early_life') |   0.792 |  0.792 |
| ('india_private_bank', 10, 'moderate')            |   0.552 |  0.545 |
| ('india_private_bank', 10, 'none')                |   0.386 |  0.372 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.84  |  0.837 |
| ('india_private_bank', 25, 'none')                |   0.667 |  0.658 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.392 |  0.392 |
| ('india_psu_bank', 2, 'moderate')                 |   0.227 |  0.219 |
| ('india_psu_bank', 2, 'none')                     |   0.152 |  0.14  |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.514 |  0.514 |
| ('india_psu_bank', 5, 'moderate')                 |   0.353 |  0.347 |
| ('india_psu_bank', 5, 'none')                     |   0.263 |  0.253 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.696 |  0.696 |
| ('india_psu_bank', 10, 'moderate')                |   0.556 |  0.551 |
| ('india_psu_bank', 10, 'none')                    |   0.454 |  0.445 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.933 |
| ('india_psu_bank', 25, 'moderate')                |   0.864 |  0.862 |
| ('india_psu_bank', 25, 'none')                    |   0.76  |  0.754 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.336 |  0.336 |
| ('india_self_hosted', 2, 'moderate')              |   0.214 |  0.209 |
| ('india_self_hosted', 2, 'none')                  |   0.157 |  0.149 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.463 |  0.463 |
| ('india_self_hosted', 5, 'moderate')              |   0.346 |  0.342 |
| ('india_self_hosted', 5, 'none')                  |   0.28  |  0.272 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.66  |  0.66  |
| ('india_self_hosted', 10, 'moderate')             |   0.56  |  0.556 |
| ('india_self_hosted', 10, 'none')                 |   0.485 |  0.478 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.874 |  0.873 |
| ('india_self_hosted', 25, 'none')                 |   0.799 |  0.794 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.301 |          0.221 |
| ('cdn_fronted_web', 5)     |                 0.474 |          0.327 |
| ('cdn_fronted_web', 10)    |                 0.693 |          0.466 |
| ('cdn_fronted_web', 25)    |                 0.927 |          0.663 |
| ('global_bank', 2)         |                 0.38  |          0.299 |
| ('global_bank', 5)         |                 0.561 |          0.426 |
| ('global_bank', 10)        |                 0.758 |          0.567 |
| ('global_bank', 25)        |                 0.942 |          0.728 |
| ('india_fintech_pa', 2)    |                 0.383 |          0.302 |
| ('india_fintech_pa', 5)    |                 0.565 |          0.43  |
| ('india_fintech_pa', 10)   |                 0.761 |          0.571 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.731 |
| ('india_gov_central', 2)   |                 0.583 |          0.511 |
| ('india_gov_central', 5)   |                 0.738 |          0.638 |
| ('india_gov_central', 10)  |                 0.867 |          0.746 |
| ('india_gov_central', 25)  |                 0.968 |          0.84  |
| ('india_gov_state', 2)     |                 0.774 |          0.722 |
| ('india_gov_state', 5)     |                 0.868 |          0.806 |
| ('india_gov_state', 10)    |                 0.936 |          0.868 |
| ('india_gov_state', 25)    |                 0.984 |          0.916 |
| ('india_private_bank', 2)  |                 0.397 |          0.316 |
| ('india_private_bank', 5)  |                 0.58  |          0.448 |
| ('india_private_bank', 10) |                 0.772 |          0.588 |
| ('india_private_bank', 25) |                 0.946 |          0.742 |
| ('india_psu_bank', 2)      |                 0.642 |          0.575 |
| ('india_psu_bank', 5)      |                 0.781 |          0.693 |
| ('india_psu_bank', 10)     |                 0.891 |          0.787 |
| ('india_psu_bank', 25)     |                 0.974 |          0.865 |
| ('india_self_hosted', 2)   |                 0.751 |          0.696 |
| ('india_self_hosted', 5)   |                 0.854 |          0.787 |
| ('india_self_hosted', 10)  |                 0.929 |          0.855 |
| ('india_self_hosted', 25)  |                 0.983 |          0.908 |
