# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: structured_upper95 = 0.18/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.18, "zc_scenarios": {"structured_point": 0.032, "structured_upper95": 0.18, "pooled_all_families": 0.166}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "zc_scenario_name": "structured_upper95"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.59, 1.31], 'india_private_bank': [1.38, 1.17], 'global_bank': [1.65, 1.09], 'india_gov': [2.96, 1.0], 'india_psu_bank': [4.48, 0.81], 'self_hosted_origin': [6.56, 0.62]}
zc_cumhaz table: yes (from ledger)

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.575 |                 0.146 |          0.111 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.71  |                 0.29  |          0.246 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.85  |                 0.542 |          0.507 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.976 |                 0.896 |          0.892 |
| ('global_bank', 2)         |       0.195 |     0.517 |                 0.15  |          0.118 |
| ('global_bank', 5)         |       0.344 |     0.647 |                 0.297 |          0.258 |
| ('global_bank', 10)        |       0.579 |     0.8   |                 0.548 |          0.519 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.897 |          0.894 |
| ('india_gov', 2)           |       0.195 |     0.457 |                 0.156 |          0.128 |
| ('india_gov', 5)           |       0.344 |     0.586 |                 0.305 |          0.272 |
| ('india_gov', 10)          |       0.579 |     0.754 |                 0.554 |          0.531 |
| ('india_gov', 25)          |       0.9   |     0.95  |                 0.897 |          0.895 |
| ('india_private_bank', 2)  |       0.195 |     0.528 |                 0.15  |          0.117 |
| ('india_private_bank', 5)  |       0.344 |     0.659 |                 0.296 |          0.256 |
| ('india_private_bank', 10) |       0.579 |     0.81  |                 0.547 |          0.516 |
| ('india_private_bank', 25) |       0.9   |     0.965 |                 0.897 |          0.893 |
| ('india_psu_bank', 2)      |       0.195 |     0.404 |                 0.162 |          0.137 |
| ('india_psu_bank', 5)      |       0.344 |     0.533 |                 0.312 |          0.285 |
| ('india_psu_bank', 10)     |       0.579 |     0.715 |                 0.56  |          0.541 |
| ('india_psu_bank', 25)     |       0.9   |     0.938 |                 0.898 |          0.896 |
| ('self_hosted_origin', 2)  |       0.195 |     0.338 |                 0.17  |          0.151 |
| ('self_hosted_origin', 5)  |       0.344 |     0.47  |                 0.321 |          0.302 |
| ('self_hosted_origin', 10) |       0.579 |     0.669 |                 0.566 |          0.553 |
| ('self_hosted_origin', 25) |       0.9   |     0.926 |                 0.899 |          0.897 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.759 |                 0.183 |          0.173 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.842 |                 0.335 |          0.326 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.576 |          0.574 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.98  |                 0.9   |          0.9   |
| ('global_bank', 2)         |       0.195 |     0.672 |                 0.185 |          0.175 |
| ('global_bank', 5)         |       0.344 |     0.755 |                 0.336 |          0.329 |
| ('global_bank', 10)        |       0.579 |     0.85  |                 0.577 |          0.575 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.9   |
| ('india_gov', 2)           |       0.195 |     0.582 |                 0.186 |          0.178 |
| ('india_gov', 5)           |       0.344 |     0.672 |                 0.338 |          0.332 |
| ('india_gov', 10)          |       0.579 |     0.793 |                 0.578 |          0.576 |
| ('india_gov', 25)          |       0.9   |     0.952 |                 0.9   |          0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.688 |                 0.185 |          0.175 |
| ('india_private_bank', 5)  |       0.344 |     0.772 |                 0.336 |          0.329 |
| ('india_private_bank', 10) |       0.579 |     0.862 |                 0.577 |          0.575 |
| ('india_private_bank', 25) |       0.9   |     0.969 |                 0.9   |          0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.503 |                 0.188 |          0.181 |
| ('india_psu_bank', 5)      |       0.344 |     0.6   |                 0.339 |          0.335 |
| ('india_psu_bank', 10)     |       0.579 |     0.745 |                 0.578 |          0.577 |
| ('india_psu_bank', 25)     |       0.9   |     0.94  |                 0.9   |          0.9   |
| ('self_hosted_origin', 2)  |       0.195 |     0.405 |                 0.19  |          0.185 |
| ('self_hosted_origin', 5)  |       0.344 |     0.514 |                 0.341 |          0.338 |
| ('self_hosted_origin', 10) |       0.579 |     0.688 |                 0.579 |          0.578 |
| ('self_hosted_origin', 25) |       0.9   |     0.927 |                 0.9   |          0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.855 |                 0.195 |          0.195 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.876 |                 0.344 |          0.344 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.917 |                 0.579 |          0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.98  |                 0.9   |          0.9   |
| ('global_bank', 2)         |       0.195 |     0.743 |                 0.195 |          0.195 |
| ('global_bank', 5)         |       0.344 |     0.78  |                 0.344 |          0.344 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.9   |
| ('india_gov', 2)           |       0.195 |     0.634 |                 0.195 |          0.195 |
| ('india_gov', 5)           |       0.344 |     0.69  |                 0.344 |          0.344 |
| ('india_gov', 10)          |       0.579 |     0.796 |                 0.579 |          0.579 |
| ('india_gov', 25)          |       0.9   |     0.952 |                 0.9   |          0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.765 |                 0.195 |          0.195 |
| ('india_private_bank', 5)  |       0.344 |     0.799 |                 0.344 |          0.344 |
| ('india_private_bank', 10) |       0.579 |     0.866 |                 0.579 |          0.579 |
| ('india_private_bank', 25) |       0.9   |     0.969 |                 0.9   |          0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.539 |                 0.195 |          0.195 |
| ('india_psu_bank', 5)      |       0.344 |     0.612 |                 0.344 |          0.344 |
| ('india_psu_bank', 10)     |       0.579 |     0.747 |                 0.579 |          0.579 |
| ('india_psu_bank', 25)     |       0.9   |     0.94  |                 0.9   |          0.9   |
| ('self_hosted_origin', 2)  |       0.195 |     0.426 |                 0.195 |          0.195 |
| ('self_hosted_origin', 5)  |       0.344 |     0.521 |                 0.344 |          0.344 |
| ('self_hosted_origin', 10) |       0.579 |     0.689 |                 0.579 |          0.579 |
| ('self_hosted_origin', 25) |       0.9   |     0.927 |                 0.9   |          0.9   |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.855 |  0.854 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.759 |  0.735 |
| ('cdn_fronted_web', 2, 'none')                    |   0.575 |  0.522 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.876 |  0.876 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.842 |  0.834 |
| ('cdn_fronted_web', 5, 'none')                    |   0.71  |  0.679 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.917 |  0.917 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.911 |  0.91  |
| ('cdn_fronted_web', 10, 'none')                   |   0.85  |  0.837 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.98  |  0.98  |
| ('cdn_fronted_web', 25, 'moderate')               |   0.98  |  0.98  |
| ('cdn_fronted_web', 25, 'none')                   |   0.976 |  0.975 |
| ('global_bank', 2, 'measured_early_life')         |   0.743 |  0.742 |
| ('global_bank', 2, 'moderate')                    |   0.672 |  0.652 |
| ('global_bank', 2, 'none')                        |   0.517 |  0.472 |
| ('global_bank', 5, 'measured_early_life')         |   0.78  |  0.78  |
| ('global_bank', 5, 'moderate')                    |   0.755 |  0.749 |
| ('global_bank', 5, 'none')                        |   0.647 |  0.62  |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.85  |  0.849 |
| ('global_bank', 10, 'none')                       |   0.8   |  0.79  |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.962 |  0.962 |
| ('india_gov', 2, 'measured_early_life')           |   0.634 |  0.633 |
| ('india_gov', 2, 'moderate')                      |   0.582 |  0.567 |
| ('india_gov', 2, 'none')                          |   0.457 |  0.42  |
| ('india_gov', 5, 'measured_early_life')           |   0.69  |  0.69  |
| ('india_gov', 5, 'moderate')                      |   0.672 |  0.667 |
| ('india_gov', 5, 'none')                          |   0.586 |  0.564 |
| ('india_gov', 10, 'measured_early_life')          |   0.796 |  0.796 |
| ('india_gov', 10, 'moderate')                     |   0.793 |  0.792 |
| ('india_gov', 10, 'none')                         |   0.754 |  0.746 |
| ('india_gov', 25, 'measured_early_life')          |   0.952 |  0.952 |
| ('india_gov', 25, 'moderate')                     |   0.952 |  0.952 |
| ('india_gov', 25, 'none')                         |   0.95  |  0.949 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.765 |  0.764 |
| ('india_private_bank', 2, 'moderate')             |   0.688 |  0.668 |
| ('india_private_bank', 2, 'none')                 |   0.528 |  0.481 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.799 |  0.799 |
| ('india_private_bank', 5, 'moderate')             |   0.772 |  0.765 |
| ('india_private_bank', 5, 'none')                 |   0.659 |  0.632 |
| ('india_private_bank', 10, 'measured_early_life') |   0.866 |  0.866 |
| ('india_private_bank', 10, 'moderate')            |   0.862 |  0.861 |
| ('india_private_bank', 10, 'none')                |   0.81  |  0.799 |
| ('india_private_bank', 25, 'measured_early_life') |   0.969 |  0.969 |
| ('india_private_bank', 25, 'moderate')            |   0.969 |  0.969 |
| ('india_private_bank', 25, 'none')                |   0.965 |  0.964 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.539 |  0.539 |
| ('india_psu_bank', 2, 'moderate')                 |   0.503 |  0.493 |
| ('india_psu_bank', 2, 'none')                     |   0.404 |  0.375 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.612 |  0.612 |
| ('india_psu_bank', 5, 'moderate')                 |   0.6   |  0.596 |
| ('india_psu_bank', 5, 'none')                     |   0.533 |  0.517 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.747 |  0.747 |
| ('india_psu_bank', 10, 'moderate')                |   0.745 |  0.744 |
| ('india_psu_bank', 10, 'none')                    |   0.715 |  0.708 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.94  |  0.94  |
| ('india_psu_bank', 25, 'moderate')                |   0.94  |  0.94  |
| ('india_psu_bank', 25, 'none')                    |   0.938 |  0.938 |
| ('self_hosted_origin', 2, 'measured_early_life')  |   0.426 |  0.426 |
| ('self_hosted_origin', 2, 'moderate')             |   0.405 |  0.4   |
| ('self_hosted_origin', 2, 'none')                 |   0.338 |  0.32  |
| ('self_hosted_origin', 5, 'measured_early_life')  |   0.521 |  0.521 |
| ('self_hosted_origin', 5, 'moderate')             |   0.514 |  0.513 |
| ('self_hosted_origin', 5, 'none')                 |   0.47  |  0.46  |
| ('self_hosted_origin', 10, 'measured_early_life') |   0.689 |  0.689 |
| ('self_hosted_origin', 10, 'moderate')            |   0.688 |  0.688 |
| ('self_hosted_origin', 10, 'none')                |   0.669 |  0.665 |
| ('self_hosted_origin', 25, 'measured_early_life') |   0.927 |  0.927 |
| ('self_hosted_origin', 25, 'moderate')            |   0.927 |  0.927 |
| ('self_hosted_origin', 25, 'none')                |   0.926 |  0.925 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.254 |          0.193 |
| ('cdn_fronted_web', 5)     |                 0.408 |          0.346 |
| ('cdn_fronted_web', 10)    |                 0.638 |          0.596 |
| ('cdn_fronted_web', 25)    |                 0.918 |          0.914 |
| ('global_bank', 2)         |                 0.291 |          0.228 |
| ('global_bank', 5)         |                 0.459 |          0.399 |
| ('global_bank', 10)        |                 0.685 |          0.648 |
| ('global_bank', 25)        |                 0.932 |          0.928 |
| ('india_gov', 2)           |                 0.342 |          0.279 |
| ('india_gov', 5)           |                 0.52  |          0.464 |
| ('india_gov', 10)          |                 0.735 |          0.704 |
| ('india_gov', 25)          |                 0.945 |          0.943 |
| ('india_private_bank', 2)  |                 0.284 |          0.221 |
| ('india_private_bank', 5)  |                 0.448 |          0.388 |
| ('india_private_bank', 10) |                 0.675 |          0.638 |
| ('india_private_bank', 25) |                 0.929 |          0.926 |
| ('india_psu_bank', 2)      |                 0.401 |          0.339 |
| ('india_psu_bank', 5)      |                 0.585 |          0.534 |
| ('india_psu_bank', 10)     |                 0.783 |          0.757 |
| ('india_psu_bank', 25)     |                 0.957 |          0.955 |
| ('self_hosted_origin', 2)  |                 0.504 |          0.447 |
| ('self_hosted_origin', 5)  |                 0.683 |          0.641 |
| ('self_hosted_origin', 10) |                 0.846 |          0.827 |
| ('self_hosted_origin', 25) |                 0.971 |          0.97  |
