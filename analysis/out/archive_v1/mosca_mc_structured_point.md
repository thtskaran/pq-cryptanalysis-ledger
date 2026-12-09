# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: structured_point = 0.032/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.032, "zc_scenarios": {"structured_point": 0.032, "structured_upper95": 0.18, "pooled_all_families": 0.166}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "zc_scenario_name": "structured_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.59, 1.31], 'india_private_bank': [1.38, 1.17], 'global_bank': [1.65, 1.09], 'india_gov': [2.96, 1.0], 'india_psu_bank': [4.48, 0.81], 'self_hosted_origin': [6.56, 0.62]}
zc_cumhaz table: yes (from ledger)

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.151 |                 0.043 |          0.014 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.232 |                 0.107 |          0.045 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.369 |                 0.251 |          0.132 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.642 |                 0.593 |          0.407 |
| ('global_bank', 2)         |       0.195 |     0.147 |                 0.055 |          0.028 |
| ('global_bank', 5)         |       0.344 |     0.237 |                 0.131 |          0.075 |
| ('global_bank', 10)        |       0.579 |     0.392 |                 0.294 |          0.189 |
| ('global_bank', 25)        |       0.9   |     0.68  |                 0.639 |          0.481 |
| ('india_gov', 2)           |       0.195 |     0.147 |                 0.071 |          0.047 |
| ('india_gov', 5)           |       0.344 |     0.247 |                 0.161 |          0.113 |
| ('india_gov', 10)          |       0.579 |     0.419 |                 0.341 |          0.253 |
| ('india_gov', 25)          |       0.9   |     0.718 |                 0.686 |          0.556 |
| ('india_private_bank', 2)  |       0.195 |     0.148 |                 0.053 |          0.025 |
| ('india_private_bank', 5)  |       0.344 |     0.236 |                 0.126 |          0.069 |
| ('india_private_bank', 10) |       0.579 |     0.387 |                 0.286 |          0.178 |
| ('india_private_bank', 25) |       0.9   |     0.672 |                 0.63  |          0.467 |
| ('india_psu_bank', 2)      |       0.195 |     0.148 |                 0.086 |          0.065 |
| ('india_psu_bank', 5)      |       0.344 |     0.256 |                 0.188 |          0.147 |
| ('india_psu_bank', 10)     |       0.579 |     0.444 |                 0.383 |          0.309 |
| ('india_psu_bank', 25)     |       0.9   |     0.752 |                 0.728 |          0.623 |
| ('self_hosted_origin', 2)  |       0.195 |     0.153 |                 0.11  |          0.093 |
| ('self_hosted_origin', 5)  |       0.344 |     0.273 |                 0.227 |          0.196 |
| ('self_hosted_origin', 10) |       0.579 |     0.478 |                 0.438 |          0.384 |
| ('self_hosted_origin', 25) |       0.9   |     0.795 |                 0.779 |          0.705 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.276 |                 0.075 |          0.032 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.395 |                 0.171 |          0.091 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.567 |                 0.373 |          0.248 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.847 |                 0.779 |          0.676 |
| ('global_bank', 2)         |       0.195 |     0.257 |                 0.084 |          0.044 |
| ('global_bank', 5)         |       0.344 |     0.378 |                 0.189 |          0.117 |
| ('global_bank', 10)        |       0.579 |     0.561 |                 0.401 |          0.293 |
| ('global_bank', 25)        |       0.9   |     0.854 |                 0.798 |          0.712 |
| ('india_gov', 2)           |       0.195 |     0.24  |                 0.097 |          0.062 |
| ('india_gov', 5)           |       0.344 |     0.364 |                 0.212 |          0.15  |
| ('india_gov', 10)          |       0.579 |     0.559 |                 0.431 |          0.341 |
| ('india_gov', 25)          |       0.9   |     0.861 |                 0.817 |          0.747 |
| ('india_private_bank', 2)  |       0.195 |     0.261 |                 0.083 |          0.042 |
| ('india_private_bank', 5)  |       0.344 |     0.381 |                 0.186 |          0.113 |
| ('india_private_bank', 10) |       0.579 |     0.562 |                 0.395 |          0.284 |
| ('india_private_bank', 25) |       0.9   |     0.852 |                 0.794 |          0.705 |
| ('india_psu_bank', 2)      |       0.195 |     0.225 |                 0.11  |          0.078 |
| ('india_psu_bank', 5)      |       0.344 |     0.353 |                 0.232 |          0.179 |
| ('india_psu_bank', 10)     |       0.579 |     0.557 |                 0.458 |          0.383 |
| ('india_psu_bank', 25)     |       0.9   |     0.868 |                 0.834 |          0.778 |
| ('self_hosted_origin', 2)  |       0.195 |     0.209 |                 0.129 |          0.104 |
| ('self_hosted_origin', 5)  |       0.344 |     0.342 |                 0.261 |          0.221 |
| ('self_hosted_origin', 10) |       0.579 |     0.559 |                 0.493 |          0.439 |
| ('self_hosted_origin', 25) |       0.9   |     0.877 |                 0.854 |          0.815 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.595 |                 0.151 |          0.118 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.727 |                 0.296 |          0.256 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.86  |                 0.548 |          0.518 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.977 |                 0.897 |          0.894 |
| ('global_bank', 2)         |       0.195 |     0.534 |                 0.155 |          0.124 |
| ('global_bank', 5)         |       0.344 |     0.661 |                 0.302 |          0.268 |
| ('global_bank', 10)        |       0.579 |     0.809 |                 0.553 |          0.529 |
| ('global_bank', 25)        |       0.9   |     0.963 |                 0.898 |          0.895 |
| ('india_gov', 2)           |       0.195 |     0.471 |                 0.16  |          0.133 |
| ('india_gov', 5)           |       0.344 |     0.598 |                 0.309 |          0.28  |
| ('india_gov', 10)          |       0.579 |     0.761 |                 0.558 |          0.539 |
| ('india_gov', 25)          |       0.9   |     0.95  |                 0.898 |          0.896 |
| ('india_private_bank', 2)  |       0.195 |     0.546 |                 0.154 |          0.123 |
| ('india_private_bank', 5)  |       0.344 |     0.674 |                 0.301 |          0.265 |
| ('india_private_bank', 10) |       0.579 |     0.819 |                 0.552 |          0.527 |
| ('india_private_bank', 25) |       0.9   |     0.966 |                 0.898 |          0.895 |
| ('india_psu_bank', 2)      |       0.195 |     0.415 |                 0.165 |          0.142 |
| ('india_psu_bank', 5)      |       0.344 |     0.542 |                 0.316 |          0.292 |
| ('india_psu_bank', 10)     |       0.579 |     0.72  |                 0.563 |          0.547 |
| ('india_psu_bank', 25)     |       0.9   |     0.939 |                 0.899 |          0.897 |
| ('self_hosted_origin', 2)  |       0.195 |     0.346 |                 0.173 |          0.155 |
| ('self_hosted_origin', 5)  |       0.344 |     0.477 |                 0.324 |          0.307 |
| ('self_hosted_origin', 10) |       0.579 |     0.672 |                 0.568 |          0.558 |
| ('self_hosted_origin', 25) |       0.9   |     0.926 |                 0.899 |          0.898 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.595 |  0.545 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.276 |  0.214 |
| ('cdn_fronted_web', 2, 'none')                    |   0.151 |  0.106 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.727 |  0.699 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.395 |  0.344 |
| ('cdn_fronted_web', 5, 'none')                    |   0.232 |  0.192 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.86  |  0.849 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.567 |  0.53  |
| ('cdn_fronted_web', 10, 'none')                   |   0.369 |  0.334 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.977 |  0.977 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.847 |  0.832 |
| ('cdn_fronted_web', 25, 'none')                   |   0.642 |  0.621 |
| ('global_bank', 2, 'measured_early_life')         |   0.534 |  0.491 |
| ('global_bank', 2, 'moderate')                    |   0.257 |  0.202 |
| ('global_bank', 2, 'none')                        |   0.147 |  0.107 |
| ('global_bank', 5, 'measured_early_life')         |   0.661 |  0.637 |
| ('global_bank', 5, 'moderate')                    |   0.378 |  0.332 |
| ('global_bank', 5, 'none')                        |   0.237 |  0.2   |
| ('global_bank', 10, 'measured_early_life')        |   0.809 |  0.8   |
| ('global_bank', 10, 'moderate')                   |   0.561 |  0.528 |
| ('global_bank', 10, 'none')                       |   0.392 |  0.36  |
| ('global_bank', 25, 'measured_early_life')        |   0.963 |  0.963 |
| ('global_bank', 25, 'moderate')                   |   0.854 |  0.841 |
| ('global_bank', 25, 'none')                       |   0.68  |  0.66  |
| ('india_gov', 2, 'measured_early_life')           |   0.471 |  0.436 |
| ('india_gov', 2, 'moderate')                      |   0.24  |  0.193 |
| ('india_gov', 2, 'none')                          |   0.147 |  0.113 |
| ('india_gov', 5, 'measured_early_life')           |   0.598 |  0.578 |
| ('india_gov', 5, 'moderate')                      |   0.364 |  0.325 |
| ('india_gov', 5, 'none')                          |   0.247 |  0.215 |
| ('india_gov', 10, 'measured_early_life')          |   0.761 |  0.754 |
| ('india_gov', 10, 'moderate')                     |   0.559 |  0.531 |
| ('india_gov', 10, 'none')                         |   0.419 |  0.392 |
| ('india_gov', 25, 'measured_early_life')          |   0.95  |  0.95  |
| ('india_gov', 25, 'moderate')                     |   0.861 |  0.851 |
| ('india_gov', 25, 'none')                         |   0.718 |  0.702 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.546 |  0.501 |
| ('india_private_bank', 2, 'moderate')             |   0.261 |  0.204 |
| ('india_private_bank', 2, 'none')                 |   0.148 |  0.107 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.674 |  0.649 |
| ('india_private_bank', 5, 'moderate')             |   0.381 |  0.334 |
| ('india_private_bank', 5, 'none')                 |   0.236 |  0.199 |
| ('india_private_bank', 10, 'measured_early_life') |   0.819 |  0.809 |
| ('india_private_bank', 10, 'moderate')            |   0.562 |  0.529 |
| ('india_private_bank', 10, 'none')                |   0.387 |  0.356 |
| ('india_private_bank', 25, 'measured_early_life') |   0.966 |  0.966 |
| ('india_private_bank', 25, 'moderate')            |   0.852 |  0.839 |
| ('india_private_bank', 25, 'none')                |   0.672 |  0.653 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.415 |  0.389 |
| ('india_psu_bank', 2, 'moderate')                 |   0.225 |  0.186 |
| ('india_psu_bank', 2, 'none')                     |   0.148 |  0.119 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.542 |  0.527 |
| ('india_psu_bank', 5, 'moderate')                 |   0.353 |  0.321 |
| ('india_psu_bank', 5, 'none')                     |   0.256 |  0.23  |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.72  |  0.714 |
| ('india_psu_bank', 10, 'moderate')                |   0.557 |  0.534 |
| ('india_psu_bank', 10, 'none')                    |   0.444 |  0.421 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.939 |  0.939 |
| ('india_psu_bank', 25, 'moderate')                |   0.868 |  0.859 |
| ('india_psu_bank', 25, 'none')                    |   0.752 |  0.739 |
| ('self_hosted_origin', 2, 'measured_early_life')  |   0.346 |  0.33  |
| ('self_hosted_origin', 2, 'moderate')             |   0.209 |  0.182 |
| ('self_hosted_origin', 2, 'none')                 |   0.153 |  0.132 |
| ('self_hosted_origin', 5, 'measured_early_life')  |   0.477 |  0.467 |
| ('self_hosted_origin', 5, 'moderate')             |   0.342 |  0.32  |
| ('self_hosted_origin', 5, 'none')                 |   0.273 |  0.254 |
| ('self_hosted_origin', 10, 'measured_early_life') |   0.672 |  0.669 |
| ('self_hosted_origin', 10, 'moderate')            |   0.559 |  0.543 |
| ('self_hosted_origin', 10, 'none')                |   0.478 |  0.462 |
| ('self_hosted_origin', 25, 'measured_early_life') |   0.926 |  0.926 |
| ('self_hosted_origin', 25, 'moderate')            |   0.877 |  0.871 |
| ('self_hosted_origin', 25, 'none')                |   0.795 |  0.786 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.288 |          0.096 |
| ('cdn_fronted_web', 5)     |                 0.459 |          0.194 |
| ('cdn_fronted_web', 10)    |                 0.681 |          0.357 |
| ('cdn_fronted_web', 25)    |                 0.924 |          0.634 |
| ('global_bank', 2)         |                 0.371 |          0.188 |
| ('global_bank', 5)         |                 0.553 |          0.317 |
| ('global_bank', 10)        |                 0.752 |          0.483 |
| ('global_bank', 25)        |                 0.941 |          0.708 |
| ('india_gov', 2)           |                 0.483 |          0.319 |
| ('india_gov', 5)           |                 0.653 |          0.457 |
| ('india_gov', 10)          |                 0.815 |          0.603 |
| ('india_gov', 25)          |                 0.956 |          0.775 |
| ('india_private_bank', 2)  |                 0.356 |          0.172 |
| ('india_private_bank', 5)  |                 0.535 |          0.294 |
| ('india_private_bank', 10) |                 0.739 |          0.46  |
| ('india_private_bank', 25) |                 0.938 |          0.694 |
| ('india_psu_bank', 2)      |                 0.584 |          0.44  |
| ('india_psu_bank', 5)      |                 0.735 |          0.573 |
| ('india_psu_bank', 10)     |                 0.863 |          0.697 |
| ('india_psu_bank', 25)     |                 0.967 |          0.827 |
| ('self_hosted_origin', 2)  |                 0.721 |          0.612 |
| ('self_hosted_origin', 5)  |                 0.832 |          0.717 |
| ('self_hosted_origin', 10) |                 0.915 |          0.803 |
| ('self_hosted_origin', 25) |                 0.979 |          0.887 |
