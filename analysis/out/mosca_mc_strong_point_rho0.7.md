# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: strong_point_rho0.7 = 0.0285/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.0285, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.36566354967495585, 0.4477601901866253, 0.49172950974335095, 0.538873533805396, 0.55295804084765, 0.5767675646571737, 0.6261578085596131, 0.6788258612276659, 0.6788258612276659, 0.7091288915306961, 0.7091288915306961, 0.7091288915306961, 0.7526071524002615, 0.7526071524002615, 0.7526071524002615, 0.8192738190669284, 0.8192738190669284, 0.8192738190669284, 0.9442738190669284, 0.9442738190669284, 0.9442738190669284, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712, 1.0871309619240712]}, "zc_scenario_name": "strong_point"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.0285/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.7

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.151 |                 0.045 |          0.107 |                    0.033 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.229 |                 0.108 |          0.175 |                    0.086 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.357 |                 0.247 |          0.293 |                    0.207 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.619 |                 0.574 |          0.551 |                    0.512 |
| ('global_bank', 2)         |       0.195 |     0.149 |                 0.057 |          0.11  |                    0.045 |
| ('global_bank', 5)         |       0.344 |     0.235 |                 0.132 |          0.188 |                    0.111 |
| ('global_bank', 10)        |       0.579 |     0.382 |                 0.289 |          0.325 |                    0.253 |
| ('global_bank', 25)        |       0.9   |     0.659 |                 0.621 |          0.599 |                    0.567 |
| ('india_fintech_pa', 2)    |       0.195 |     0.149 |                 0.057 |          0.11  |                    0.046 |
| ('india_fintech_pa', 5)    |       0.344 |     0.235 |                 0.133 |          0.188 |                    0.113 |
| ('india_fintech_pa', 10)   |       0.579 |     0.383 |                 0.291 |          0.327 |                    0.255 |
| ('india_fintech_pa', 25)   |       0.9   |     0.66  |                 0.623 |          0.601 |                    0.569 |
| ('india_gov_central', 2)   |       0.195 |     0.151 |                 0.088 |          0.123 |                    0.079 |
| ('india_gov_central', 5)   |       0.344 |     0.257 |                 0.189 |          0.224 |                    0.174 |
| ('india_gov_central', 10)  |       0.579 |     0.439 |                 0.38  |          0.4   |                    0.354 |
| ('india_gov_central', 25)  |       0.9   |     0.74  |                 0.716 |          0.7   |                    0.679 |
| ('india_gov_state', 2)     |       0.195 |     0.161 |                 0.124 |          0.143 |                    0.117 |
| ('india_gov_state', 5)     |       0.344 |     0.286 |                 0.247 |          0.265 |                    0.237 |
| ('india_gov_state', 10)    |       0.579 |     0.493 |                 0.461 |          0.47  |                    0.445 |
| ('india_gov_state', 25)    |       0.9   |     0.808 |                 0.795 |          0.784 |                    0.773 |
| ('india_private_bank', 2)  |       0.195 |     0.148 |                 0.059 |          0.11  |                    0.048 |
| ('india_private_bank', 5)  |       0.344 |     0.236 |                 0.137 |          0.19  |                    0.117 |
| ('india_private_bank', 10) |       0.579 |     0.387 |                 0.298 |          0.333 |                    0.264 |
| ('india_private_bank', 25) |       0.9   |     0.668 |                 0.631 |          0.61  |                    0.579 |
| ('india_psu_bank', 2)      |       0.195 |     0.153 |                 0.098 |          0.128 |                    0.09  |
| ('india_psu_bank', 5)      |       0.344 |     0.265 |                 0.206 |          0.235 |                    0.192 |
| ('india_psu_bank', 10)     |       0.579 |     0.455 |                 0.405 |          0.421 |                    0.382 |
| ('india_psu_bank', 25)     |       0.9   |     0.761 |                 0.741 |          0.726 |                    0.709 |
| ('india_self_hosted', 2)   |       0.195 |     0.159 |                 0.119 |          0.14  |                    0.112 |
| ('india_self_hosted', 5)   |       0.344 |     0.282 |                 0.24  |          0.259 |                    0.229 |
| ('india_self_hosted', 10)  |       0.579 |     0.487 |                 0.451 |          0.461 |                    0.434 |
| ('india_self_hosted', 25)  |       0.9   |     0.8   |                 0.786 |          0.774 |                    0.762 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.284 |                 0.08  |          0.22  |                    0.064 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.395 |                 0.176 |          0.328 |                    0.149 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.555 |                 0.369 |          0.488 |                    0.328 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.828 |                 0.763 |          0.788 |                    0.726 |
| ('global_bank', 2)         |       0.195 |     0.268 |                 0.089 |          0.211 |                    0.074 |
| ('global_bank', 5)         |       0.344 |     0.382 |                 0.193 |          0.323 |                    0.169 |
| ('global_bank', 10)        |       0.579 |     0.554 |                 0.397 |          0.496 |                    0.361 |
| ('global_bank', 25)        |       0.9   |     0.838 |                 0.784 |          0.804 |                    0.753 |
| ('india_fintech_pa', 2)    |       0.195 |     0.267 |                 0.09  |          0.211 |                    0.075 |
| ('india_fintech_pa', 5)    |       0.344 |     0.382 |                 0.194 |          0.323 |                    0.17  |
| ('india_fintech_pa', 10)   |       0.579 |     0.554 |                 0.398 |          0.496 |                    0.362 |
| ('india_fintech_pa', 25)   |       0.9   |     0.839 |                 0.785 |          0.805 |                    0.754 |
| ('india_gov_central', 2)   |       0.195 |     0.237 |                 0.114 |          0.196 |                    0.102 |
| ('india_gov_central', 5)   |       0.344 |     0.36  |                 0.236 |          0.319 |                    0.217 |
| ('india_gov_central', 10)  |       0.579 |     0.556 |                 0.457 |          0.517 |                    0.431 |
| ('india_gov_central', 25)  |       0.9   |     0.86  |                 0.826 |          0.837 |                    0.805 |
| ('india_gov_state', 2)     |       0.195 |     0.214 |                 0.142 |          0.189 |                    0.133 |
| ('india_gov_state', 5)     |       0.344 |     0.348 |                 0.277 |          0.323 |                    0.265 |
| ('india_gov_state', 10)    |       0.579 |     0.563 |                 0.508 |          0.54  |                    0.492 |
| ('india_gov_state', 25)    |       0.9   |     0.877 |                 0.859 |          0.864 |                    0.847 |
| ('india_private_bank', 2)  |       0.195 |     0.264 |                 0.091 |          0.209 |                    0.076 |
| ('india_private_bank', 5)  |       0.344 |     0.379 |                 0.197 |          0.321 |                    0.173 |
| ('india_private_bank', 10) |       0.579 |     0.554 |                 0.404 |          0.497 |                    0.368 |
| ('india_private_bank', 25) |       0.9   |     0.841 |                 0.789 |          0.808 |                    0.759 |
| ('india_psu_bank', 2)      |       0.195 |     0.229 |                 0.122 |          0.193 |                    0.111 |
| ('india_psu_bank', 5)      |       0.344 |     0.355 |                 0.248 |          0.319 |                    0.232 |
| ('india_psu_bank', 10)     |       0.579 |     0.558 |                 0.473 |          0.523 |                    0.45  |
| ('india_psu_bank', 25)     |       0.9   |     0.865 |                 0.836 |          0.846 |                    0.819 |
| ('india_self_hosted', 2)   |       0.195 |     0.216 |                 0.138 |          0.189 |                    0.129 |
| ('india_self_hosted', 5)   |       0.344 |     0.349 |                 0.272 |          0.322 |                    0.259 |
| ('india_self_hosted', 10)  |       0.579 |     0.562 |                 0.502 |          0.537 |                    0.485 |
| ('india_self_hosted', 25)  |       0.9   |     0.875 |                 0.855 |          0.861 |                    0.842 |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.596 |                 0.155 |          0.545 |                    0.145 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.716 |                 0.297 |          0.68  |                    0.285 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.847 |                 0.544 |          0.829 |                    0.534 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.974 |                 0.895 |          0.973 |                    0.894 |
| ('global_bank', 2)         |       0.195 |     0.541 |                 0.159 |          0.499 |                    0.15  |
| ('global_bank', 5)         |       0.344 |     0.659 |                 0.303 |          0.629 |                    0.292 |
| ('global_bank', 10)        |       0.579 |     0.803 |                 0.55  |          0.788 |                    0.541 |
| ('global_bank', 25)        |       0.9   |     0.962 |                 0.896 |          0.961 |                    0.895 |
| ('india_fintech_pa', 2)    |       0.195 |     0.539 |                 0.159 |          0.497 |                    0.15  |
| ('india_fintech_pa', 5)    |       0.344 |     0.657 |                 0.303 |          0.627 |                    0.293 |
| ('india_fintech_pa', 10)   |       0.579 |     0.801 |                 0.55  |          0.786 |                    0.542 |
| ('india_fintech_pa', 25)   |       0.9   |     0.961 |                 0.896 |          0.96  |                    0.895 |
| ('india_gov_central', 2)   |       0.195 |     0.426 |                 0.168 |          0.399 |                    0.162 |
| ('india_gov_central', 5)   |       0.344 |     0.545 |                 0.317 |          0.527 |                    0.31  |
| ('india_gov_central', 10)  |       0.579 |     0.718 |                 0.561 |          0.71  |                    0.556 |
| ('india_gov_central', 25)  |       0.9   |     0.938 |                 0.898 |          0.938 |                    0.897 |
| ('india_gov_state', 2)     |       0.195 |     0.326 |                 0.179 |          0.312 |                    0.174 |
| ('india_gov_state', 5)     |       0.344 |     0.454 |                 0.329 |          0.445 |                    0.325 |
| ('india_gov_state', 10)    |       0.579 |     0.654 |                 0.57  |          0.65  |                    0.567 |
| ('india_gov_state', 25)    |       0.9   |     0.921 |                 0.899 |          0.92  |                    0.899 |
| ('india_private_bank', 2)  |       0.195 |     0.529 |                 0.159 |          0.488 |                    0.151 |
| ('india_private_bank', 5)  |       0.344 |     0.646 |                 0.304 |          0.617 |                    0.294 |
| ('india_private_bank', 10) |       0.579 |     0.792 |                 0.551 |          0.779 |                    0.543 |
| ('india_private_bank', 25) |       0.9   |     0.959 |                 0.897 |          0.958 |                    0.896 |
| ('india_psu_bank', 2)      |       0.195 |     0.394 |                 0.171 |          0.372 |                    0.165 |
| ('india_psu_bank', 5)      |       0.344 |     0.516 |                 0.321 |          0.501 |                    0.314 |
| ('india_psu_bank', 10)     |       0.579 |     0.697 |                 0.564 |          0.69  |                    0.56  |
| ('india_psu_bank', 25)     |       0.9   |     0.933 |                 0.898 |          0.932 |                    0.898 |
| ('india_self_hosted', 2)   |       0.195 |     0.338 |                 0.177 |          0.322 |                    0.173 |
| ('india_self_hosted', 5)   |       0.344 |     0.464 |                 0.327 |          0.455 |                    0.323 |
| ('india_self_hosted', 10)  |       0.579 |     0.661 |                 0.569 |          0.657 |                    0.566 |
| ('india_self_hosted', 25)  |       0.9   |     0.923 |                 0.899 |          0.922 |                    0.898 |

## Value of agility: pq_only, P_exposed not-agile -> agile
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.596 |  0.595 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.284 |  0.269 |
| ('cdn_fronted_web', 2, 'none')                    |   0.151 |  0.13  |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.716 |  0.716 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.395 |  0.385 |
| ('cdn_fronted_web', 5, 'none')                    |   0.229 |  0.211 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.847 |  0.847 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.555 |  0.547 |
| ('cdn_fronted_web', 10, 'none')                   |   0.357 |  0.341 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.974 |  0.974 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.828 |  0.825 |
| ('cdn_fronted_web', 25, 'none')                   |   0.619 |  0.609 |
| ('global_bank', 2, 'measured_early_life')         |   0.541 |  0.541 |
| ('global_bank', 2, 'moderate')                    |   0.268 |  0.255 |
| ('global_bank', 2, 'none')                        |   0.149 |  0.13  |
| ('global_bank', 5, 'measured_early_life')         |   0.659 |  0.659 |
| ('global_bank', 5, 'moderate')                    |   0.382 |  0.373 |
| ('global_bank', 5, 'none')                        |   0.235 |  0.219 |
| ('global_bank', 10, 'measured_early_life')        |   0.803 |  0.803 |
| ('global_bank', 10, 'moderate')                   |   0.554 |  0.547 |
| ('global_bank', 10, 'none')                       |   0.382 |  0.368 |
| ('global_bank', 25, 'measured_early_life')        |   0.962 |  0.962 |
| ('global_bank', 25, 'moderate')                   |   0.838 |  0.835 |
| ('global_bank', 25, 'none')                       |   0.659 |  0.649 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.539 |  0.539 |
| ('india_fintech_pa', 2, 'moderate')               |   0.267 |  0.254 |
| ('india_fintech_pa', 2, 'none')                   |   0.149 |  0.13  |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.657 |  0.656 |
| ('india_fintech_pa', 5, 'moderate')               |   0.382 |  0.372 |
| ('india_fintech_pa', 5, 'none')                   |   0.235 |  0.22  |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.801 |  0.801 |
| ('india_fintech_pa', 10, 'moderate')              |   0.554 |  0.547 |
| ('india_fintech_pa', 10, 'none')                  |   0.383 |  0.369 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.961 |  0.961 |
| ('india_fintech_pa', 25, 'moderate')              |   0.839 |  0.836 |
| ('india_fintech_pa', 25, 'none')                  |   0.66  |  0.651 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.426 |  0.425 |
| ('india_gov_central', 2, 'moderate')              |   0.237 |  0.228 |
| ('india_gov_central', 2, 'none')                  |   0.151 |  0.138 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.545 |  0.545 |
| ('india_gov_central', 5, 'moderate')              |   0.36  |  0.353 |
| ('india_gov_central', 5, 'none')                  |   0.257 |  0.246 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.718 |  0.718 |
| ('india_gov_central', 10, 'moderate')             |   0.556 |  0.551 |
| ('india_gov_central', 10, 'none')                 |   0.439 |  0.429 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.938 |  0.938 |
| ('india_gov_central', 25, 'moderate')             |   0.86  |  0.857 |
| ('india_gov_central', 25, 'none')                 |   0.74  |  0.733 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.326 |  0.326 |
| ('india_gov_state', 2, 'moderate')                |   0.214 |  0.209 |
| ('india_gov_state', 2, 'none')                    |   0.161 |  0.153 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.454 |  0.454 |
| ('india_gov_state', 5, 'moderate')                |   0.348 |  0.344 |
| ('india_gov_state', 5, 'none')                    |   0.286 |  0.279 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.654 |  0.654 |
| ('india_gov_state', 10, 'moderate')               |   0.563 |  0.56  |
| ('india_gov_state', 10, 'none')                   |   0.493 |  0.487 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.921 |  0.921 |
| ('india_gov_state', 25, 'moderate')               |   0.877 |  0.876 |
| ('india_gov_state', 25, 'none')                   |   0.808 |  0.804 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.529 |  0.528 |
| ('india_private_bank', 2, 'moderate')             |   0.264 |  0.252 |
| ('india_private_bank', 2, 'none')                 |   0.148 |  0.13  |
| ('india_private_bank', 5, 'measured_early_life')  |   0.646 |  0.646 |
| ('india_private_bank', 5, 'moderate')             |   0.379 |  0.37  |
| ('india_private_bank', 5, 'none')                 |   0.236 |  0.221 |
| ('india_private_bank', 10, 'measured_early_life') |   0.792 |  0.792 |
| ('india_private_bank', 10, 'moderate')            |   0.554 |  0.547 |
| ('india_private_bank', 10, 'none')                |   0.387 |  0.373 |
| ('india_private_bank', 25, 'measured_early_life') |   0.959 |  0.959 |
| ('india_private_bank', 25, 'moderate')            |   0.841 |  0.838 |
| ('india_private_bank', 25, 'none')                |   0.668 |  0.659 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.394 |  0.394 |
| ('india_psu_bank', 2, 'moderate')                 |   0.229 |  0.222 |
| ('india_psu_bank', 2, 'none')                     |   0.153 |  0.142 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.516 |  0.515 |
| ('india_psu_bank', 5, 'moderate')                 |   0.355 |  0.349 |
| ('india_psu_bank', 5, 'none')                     |   0.265 |  0.255 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.697 |  0.697 |
| ('india_psu_bank', 10, 'moderate')                |   0.558 |  0.553 |
| ('india_psu_bank', 10, 'none')                    |   0.455 |  0.447 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.933 |  0.932 |
| ('india_psu_bank', 25, 'moderate')                |   0.865 |  0.863 |
| ('india_psu_bank', 25, 'none')                    |   0.761 |  0.755 |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.338 |  0.338 |
| ('india_self_hosted', 2, 'moderate')              |   0.216 |  0.211 |
| ('india_self_hosted', 2, 'none')                  |   0.159 |  0.15  |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.464 |  0.464 |
| ('india_self_hosted', 5, 'moderate')              |   0.349 |  0.344 |
| ('india_self_hosted', 5, 'none')                  |   0.282 |  0.274 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.661 |  0.661 |
| ('india_self_hosted', 10, 'moderate')             |   0.562 |  0.558 |
| ('india_self_hosted', 10, 'none')                 |   0.487 |  0.48  |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.923 |  0.923 |
| ('india_self_hosted', 25, 'moderate')             |   0.875 |  0.874 |
| ('india_self_hosted', 25, 'none')                 |   0.8   |  0.796 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.301 |          0.712 |
| ('cdn_fronted_web', 5)     |                 0.474 |          0.765 |
| ('cdn_fronted_web', 10)    |                 0.693 |          0.82  |
| ('cdn_fronted_web', 25)    |                 0.927 |          0.89  |
| ('global_bank', 2)         |                 0.38  |          0.738 |
| ('global_bank', 5)         |                 0.561 |          0.797 |
| ('global_bank', 10)        |                 0.757 |          0.852 |
| ('global_bank', 25)        |                 0.942 |          0.91  |
| ('india_fintech_pa', 2)    |                 0.384 |          0.739 |
| ('india_fintech_pa', 5)    |                 0.565 |          0.799 |
| ('india_fintech_pa', 10)   |                 0.76  |          0.854 |
| ('india_fintech_pa', 25)   |                 0.943 |          0.911 |
| ('india_gov_central', 2)   |                 0.583 |          0.813 |
| ('india_gov_central', 5)   |                 0.736 |          0.869 |
| ('india_gov_central', 10)  |                 0.865 |          0.911 |
| ('india_gov_central', 25)  |                 0.968 |          0.946 |
| ('india_gov_state', 2)     |                 0.77  |          0.889 |
| ('india_gov_state', 5)     |                 0.865 |          0.927 |
| ('india_gov_state', 10)    |                 0.934 |          0.952 |
| ('india_gov_state', 25)    |                 0.984 |          0.971 |
| ('india_private_bank', 2)  |                 0.398 |          0.744 |
| ('india_private_bank', 5)  |                 0.58  |          0.804 |
| ('india_private_bank', 10) |                 0.771 |          0.859 |
| ('india_private_bank', 25) |                 0.946 |          0.914 |
| ('india_psu_bank', 2)      |                 0.641 |          0.835 |
| ('india_psu_bank', 5)      |                 0.779 |          0.888 |
| ('india_psu_bank', 10)     |                 0.889 |          0.925 |
| ('india_psu_bank', 25)     |                 0.974 |          0.954 |
| ('india_self_hosted', 2)   |                 0.748 |          0.879 |
| ('india_self_hosted', 5)   |                 0.851 |          0.921 |
| ('india_self_hosted', 10)  |                 0.927 |          0.948 |
| ('india_self_hosted', 25)  |                 0.982 |          0.968 |
