# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.02, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "strong": 5.0}, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.59, 1.31], 'india_private_bank': [1.38, 1.17], 'global_bank': [1.65, 1.09], 'india_gov': [2.96, 1.0], 'india_psu_bank': [4.48, 0.81], 'self_hosted_origin': [6.56, 0.62]}
zc_cumhaz table: yes (from ledger)

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.008 |                 0.008 |          0.007 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.024 |                 0.024 |          0.024 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.065 |                 0.065 |          0.064 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.13  |                 0.13  |          0.128 |
| ('global_bank', 2)         |       0.195 |     0.022 |                 0.021 |          0.021 |
| ('global_bank', 5)         |       0.344 |     0.056 |                 0.056 |          0.056 |
| ('global_bank', 10)        |       0.579 |     0.13  |                 0.13  |          0.129 |
| ('global_bank', 25)        |       0.9   |     0.243 |                 0.243 |          0.241 |
| ('india_gov', 2)           |       0.195 |     0.041 |                 0.041 |          0.041 |
| ('india_gov', 5)           |       0.344 |     0.096 |                 0.096 |          0.096 |
| ('india_gov', 10)          |       0.579 |     0.203 |                 0.202 |          0.202 |
| ('india_gov', 25)          |       0.9   |     0.36  |                 0.36  |          0.358 |
| ('india_private_bank', 2)  |       0.195 |     0.019 |                 0.019 |          0.019 |
| ('india_private_bank', 5)  |       0.344 |     0.05  |                 0.05  |          0.05  |
| ('india_private_bank', 10) |       0.579 |     0.118 |                 0.118 |          0.117 |
| ('india_private_bank', 25) |       0.9   |     0.222 |                 0.222 |          0.22  |
| ('india_psu_bank', 2)      |       0.195 |     0.06  |                 0.06  |          0.06  |
| ('india_psu_bank', 5)      |       0.344 |     0.133 |                 0.132 |          0.132 |
| ('india_psu_bank', 10)     |       0.579 |     0.267 |                 0.267 |          0.267 |
| ('india_psu_bank', 25)     |       0.9   |     0.462 |                 0.462 |          0.461 |
| ('self_hosted_origin', 2)  |       0.195 |     0.089 |                 0.089 |          0.089 |
| ('self_hosted_origin', 5)  |       0.344 |     0.185 |                 0.185 |          0.185 |
| ('self_hosted_origin', 10) |       0.579 |     0.353 |                 0.353 |          0.353 |
| ('self_hosted_origin', 25) |       0.9   |     0.591 |                 0.591 |          0.59  |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.008 |                 0.008 |          0.007 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.024 |                 0.024 |          0.024 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.065 |                 0.065 |          0.064 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.13  |                 0.13  |          0.128 |
| ('global_bank', 2)         |       0.195 |     0.022 |                 0.021 |          0.021 |
| ('global_bank', 5)         |       0.344 |     0.056 |                 0.056 |          0.056 |
| ('global_bank', 10)        |       0.579 |     0.13  |                 0.13  |          0.129 |
| ('global_bank', 25)        |       0.9   |     0.243 |                 0.243 |          0.241 |
| ('india_gov', 2)           |       0.195 |     0.041 |                 0.041 |          0.041 |
| ('india_gov', 5)           |       0.344 |     0.096 |                 0.096 |          0.096 |
| ('india_gov', 10)          |       0.579 |     0.203 |                 0.202 |          0.202 |
| ('india_gov', 25)          |       0.9   |     0.36  |                 0.36  |          0.358 |
| ('india_private_bank', 2)  |       0.195 |     0.019 |                 0.019 |          0.019 |
| ('india_private_bank', 5)  |       0.344 |     0.05  |                 0.05  |          0.05  |
| ('india_private_bank', 10) |       0.579 |     0.118 |                 0.118 |          0.117 |
| ('india_private_bank', 25) |       0.9   |     0.222 |                 0.222 |          0.22  |
| ('india_psu_bank', 2)      |       0.195 |     0.06  |                 0.06  |          0.06  |
| ('india_psu_bank', 5)      |       0.344 |     0.133 |                 0.132 |          0.132 |
| ('india_psu_bank', 10)     |       0.579 |     0.267 |                 0.267 |          0.267 |
| ('india_psu_bank', 25)     |       0.9   |     0.462 |                 0.462 |          0.461 |
| ('self_hosted_origin', 2)  |       0.195 |     0.089 |                 0.089 |          0.089 |
| ('self_hosted_origin', 5)  |       0.344 |     0.185 |                 0.185 |          0.185 |
| ('self_hosted_origin', 10) |       0.579 |     0.353 |                 0.353 |          0.353 |
| ('self_hosted_origin', 25) |       0.9   |     0.591 |                 0.591 |          0.59  |

## AI multiplier = strong (5.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.008 |                 0.008 |          0.007 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.024 |                 0.024 |          0.024 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.065 |                 0.065 |          0.064 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.13  |                 0.13  |          0.128 |
| ('global_bank', 2)         |       0.195 |     0.022 |                 0.021 |          0.021 |
| ('global_bank', 5)         |       0.344 |     0.056 |                 0.056 |          0.056 |
| ('global_bank', 10)        |       0.579 |     0.13  |                 0.13  |          0.129 |
| ('global_bank', 25)        |       0.9   |     0.243 |                 0.243 |          0.241 |
| ('india_gov', 2)           |       0.195 |     0.041 |                 0.041 |          0.041 |
| ('india_gov', 5)           |       0.344 |     0.096 |                 0.096 |          0.096 |
| ('india_gov', 10)          |       0.579 |     0.203 |                 0.202 |          0.202 |
| ('india_gov', 25)          |       0.9   |     0.36  |                 0.36  |          0.358 |
| ('india_private_bank', 2)  |       0.195 |     0.019 |                 0.019 |          0.019 |
| ('india_private_bank', 5)  |       0.344 |     0.05  |                 0.05  |          0.05  |
| ('india_private_bank', 10) |       0.579 |     0.118 |                 0.118 |          0.117 |
| ('india_private_bank', 25) |       0.9   |     0.222 |                 0.222 |          0.22  |
| ('india_psu_bank', 2)      |       0.195 |     0.06  |                 0.06  |          0.06  |
| ('india_psu_bank', 5)      |       0.344 |     0.133 |                 0.132 |          0.132 |
| ('india_psu_bank', 10)     |       0.579 |     0.267 |                 0.267 |          0.267 |
| ('india_psu_bank', 25)     |       0.9   |     0.462 |                 0.462 |          0.461 |
| ('self_hosted_origin', 2)  |       0.195 |     0.089 |                 0.089 |          0.089 |
| ('self_hosted_origin', 5)  |       0.344 |     0.185 |                 0.185 |          0.185 |
| ('self_hosted_origin', 10) |       0.579 |     0.353 |                 0.353 |          0.353 |
| ('self_hosted_origin', 25) |       0.9   |     0.591 |                 0.591 |          0.59  |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                        |   False |   True |
|:---------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'moderate')     |   0.008 |  0.008 |
| ('cdn_fronted_web', 2, 'none')         |   0.008 |  0.008 |
| ('cdn_fronted_web', 2, 'strong')       |   0.008 |  0.008 |
| ('cdn_fronted_web', 5, 'moderate')     |   0.024 |  0.024 |
| ('cdn_fronted_web', 5, 'none')         |   0.024 |  0.024 |
| ('cdn_fronted_web', 5, 'strong')       |   0.024 |  0.024 |
| ('cdn_fronted_web', 10, 'moderate')    |   0.065 |  0.065 |
| ('cdn_fronted_web', 10, 'none')        |   0.065 |  0.065 |
| ('cdn_fronted_web', 10, 'strong')      |   0.065 |  0.065 |
| ('cdn_fronted_web', 25, 'moderate')    |   0.13  |  0.13  |
| ('cdn_fronted_web', 25, 'none')        |   0.13  |  0.13  |
| ('cdn_fronted_web', 25, 'strong')      |   0.13  |  0.13  |
| ('global_bank', 2, 'moderate')         |   0.022 |  0.021 |
| ('global_bank', 2, 'none')             |   0.022 |  0.021 |
| ('global_bank', 2, 'strong')           |   0.022 |  0.021 |
| ('global_bank', 5, 'moderate')         |   0.056 |  0.056 |
| ('global_bank', 5, 'none')             |   0.056 |  0.056 |
| ('global_bank', 5, 'strong')           |   0.056 |  0.056 |
| ('global_bank', 10, 'moderate')        |   0.13  |  0.13  |
| ('global_bank', 10, 'none')            |   0.13  |  0.13  |
| ('global_bank', 10, 'strong')          |   0.13  |  0.13  |
| ('global_bank', 25, 'moderate')        |   0.243 |  0.243 |
| ('global_bank', 25, 'none')            |   0.243 |  0.243 |
| ('global_bank', 25, 'strong')          |   0.243 |  0.243 |
| ('india_gov', 2, 'moderate')           |   0.041 |  0.041 |
| ('india_gov', 2, 'none')               |   0.041 |  0.041 |
| ('india_gov', 2, 'strong')             |   0.041 |  0.041 |
| ('india_gov', 5, 'moderate')           |   0.096 |  0.096 |
| ('india_gov', 5, 'none')               |   0.096 |  0.096 |
| ('india_gov', 5, 'strong')             |   0.096 |  0.096 |
| ('india_gov', 10, 'moderate')          |   0.203 |  0.203 |
| ('india_gov', 10, 'none')              |   0.203 |  0.203 |
| ('india_gov', 10, 'strong')            |   0.203 |  0.203 |
| ('india_gov', 25, 'moderate')          |   0.36  |  0.36  |
| ('india_gov', 25, 'none')              |   0.36  |  0.36  |
| ('india_gov', 25, 'strong')            |   0.36  |  0.36  |
| ('india_private_bank', 2, 'moderate')  |   0.019 |  0.019 |
| ('india_private_bank', 2, 'none')      |   0.019 |  0.019 |
| ('india_private_bank', 2, 'strong')    |   0.019 |  0.019 |
| ('india_private_bank', 5, 'moderate')  |   0.05  |  0.05  |
| ('india_private_bank', 5, 'none')      |   0.05  |  0.05  |
| ('india_private_bank', 5, 'strong')    |   0.05  |  0.05  |
| ('india_private_bank', 10, 'moderate') |   0.118 |  0.118 |
| ('india_private_bank', 10, 'none')     |   0.118 |  0.118 |
| ('india_private_bank', 10, 'strong')   |   0.118 |  0.118 |
| ('india_private_bank', 25, 'moderate') |   0.222 |  0.222 |
| ('india_private_bank', 25, 'none')     |   0.222 |  0.222 |
| ('india_private_bank', 25, 'strong')   |   0.222 |  0.222 |
| ('india_psu_bank', 2, 'moderate')      |   0.06  |  0.06  |
| ('india_psu_bank', 2, 'none')          |   0.06  |  0.06  |
| ('india_psu_bank', 2, 'strong')        |   0.06  |  0.06  |
| ('india_psu_bank', 5, 'moderate')      |   0.133 |  0.132 |
| ('india_psu_bank', 5, 'none')          |   0.133 |  0.132 |
| ('india_psu_bank', 5, 'strong')        |   0.133 |  0.132 |
| ('india_psu_bank', 10, 'moderate')     |   0.267 |  0.267 |
| ('india_psu_bank', 10, 'none')         |   0.267 |  0.267 |
| ('india_psu_bank', 10, 'strong')       |   0.267 |  0.267 |
| ('india_psu_bank', 25, 'moderate')     |   0.462 |  0.462 |
| ('india_psu_bank', 25, 'none')         |   0.462 |  0.462 |
| ('india_psu_bank', 25, 'strong')       |   0.462 |  0.462 |
| ('self_hosted_origin', 2, 'moderate')  |   0.089 |  0.089 |
| ('self_hosted_origin', 2, 'none')      |   0.089 |  0.089 |
| ('self_hosted_origin', 2, 'strong')    |   0.089 |  0.089 |
| ('self_hosted_origin', 5, 'moderate')  |   0.185 |  0.185 |
| ('self_hosted_origin', 5, 'none')      |   0.185 |  0.185 |
| ('self_hosted_origin', 5, 'strong')    |   0.185 |  0.185 |
| ('self_hosted_origin', 10, 'moderate') |   0.353 |  0.353 |
| ('self_hosted_origin', 10, 'none')     |   0.353 |  0.353 |
| ('self_hosted_origin', 10, 'strong')   |   0.353 |  0.353 |
| ('self_hosted_origin', 25, 'moderate') |   0.591 |  0.591 |
| ('self_hosted_origin', 25, 'none')     |   0.591 |  0.591 |
| ('self_hosted_origin', 25, 'strong')   |   0.591 |  0.591 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.961 |          0.947 |
| ('cdn_fronted_web', 5)     |                 0.983 |          0.972 |
| ('cdn_fronted_web', 10)    |                 0.993 |          0.983 |
| ('cdn_fronted_web', 25)    |                 0.998 |          0.981 |
| ('global_bank', 2)         |                 0.988 |          0.983 |
| ('global_bank', 5)         |                 0.994 |          0.989 |
| ('global_bank', 10)        |                 0.997 |          0.992 |
| ('global_bank', 25)        |                 0.999 |          0.991 |
| ('india_gov', 2)           |                 0.995 |          0.992 |
| ('india_gov', 5)           |                 0.997 |          0.995 |
| ('india_gov', 10)          |                 0.998 |          0.996 |
| ('india_gov', 25)          |                 1     |          0.995 |
| ('india_private_bank', 2)  |                 0.986 |          0.98  |
| ('india_private_bank', 5)  |                 0.993 |          0.988 |
| ('india_private_bank', 10) |                 0.997 |          0.991 |
| ('india_private_bank', 25) |                 0.999 |          0.99  |
| ('india_psu_bank', 2)      |                 0.997 |          0.996 |
| ('india_psu_bank', 5)      |                 0.998 |          0.997 |
| ('india_psu_bank', 10)     |                 0.999 |          0.997 |
| ('india_psu_bank', 25)     |                 1     |          0.997 |
| ('self_hosted_origin', 2)  |                 0.999 |          0.998 |
| ('self_hosted_origin', 5)  |                 0.999 |          0.998 |
| ('self_hosted_origin', 10) |                 1     |          0.999 |
| ('self_hosted_origin', 25) |                 1     |          0.998 |
