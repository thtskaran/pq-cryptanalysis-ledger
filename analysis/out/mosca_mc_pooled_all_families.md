# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: pooled_all_families = 0.1633/yr)

Params: {"zq_p10": 0.35, "zq_p20": 0.75, "zc_hazard_per_year": 0.1633, "zc_scenarios": {"strong_point": 0.0285, "strong_upper95": 0.1588, "all_point": 0.0308, "all_upper95": 0.1715, "pooled_all_families": 0.1633, "strong_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "all_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "all_harmonised_point": 0.0308, "all_harmonised_upper95": 0.1715, "all_harmonised_jeffreys": {"shape": 1.5, "exposure": 32.479, "mean": 0.0462}, "strong_harmonised_point": 0.0285, "strong_harmonised_upper95": 0.1588, "strong_harmonised_jeffreys": {"shape": 1.5, "exposure": 35.08, "mean": 0.0428}, "reestimate_sensitivity": {"as coded (lattice re-estimates minor, McEliece/SIKE severe) | structured lattice": 0.0308, "as coded (lattice re-estimates minor, McEliece/SIKE severe) | all families": 0.1633, "all re-estimates severe (lattice MATZOV rows -> category-drop) | structured lattice": 0.1749, "all re-estimates severe (lattice MATZOV rows -> category-drop) | all families": 0.2637, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | structured lattice": 0.0308, "all re-estimates minor (McEliece/SIKE rows -> estimate-drop) | all families": 0.1383}}, "zc_age0": 9.0, "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0}, "rho_common_mode": 0.0, "Y_agile": [1.0, 0.5], "Y_not_agile": [4.0, 0.5], "x_lifetimes": [2, 5, 10, 25], "scenarios": {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75}, "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.5}, "expert_pessimistic": {"zq_p10": 0.5, "zq_p20": 0.9}, "trend_cap_double_2y_req_trend": {"zq_p10": 0.720165536401238, "zq_p20": 0.9999551091235074, "crossing_year": 2035.2499999999916}, "trend_cap_double_2y_req_frozen": {"zq_p10": 9.920763885875473e-06, "zq_p20": 0.17532394485409158, "crossing_year": 2049.7999999999784}, "trend_cap_double_1y_req_trend": {"zq_p10": 0.9192433407665377, "zq_p20": 0.9999988956883555, "crossing_year": 2032.7999999999938}, "trend_cap_double_1y_req_frozen": {"zq_p10": 0.3820885778124233, "zq_p20": 0.9987906586333501, "crossing_year": 2037.8999999999892}, "trend_cap_double_3y_req_trend": {"zq_p10": 0.2524925375481819, "zq_p20": 0.9961696194324552, "crossing_year": 2038.9999999999882}, "trend_cap_double_3y_req_frozen": {"zq_p10": 9.103731870452389e-17, "zq_p20": 4.791832766167157e-07, "crossing_year": 2061.6999999999675}}, "zc_cumhaz_source": "lattice-structured", "logistic_fits": {"cloudflare_clients": [1.1555635286359918, -1.2504812785892743], "domcop_top1m_panel": [1.1033786380881132, -0.8571655443747278]}, "k_web": 1.1294710833620525, "fresh_cumhaz": {"ages": [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 6.0, 6.25, 6.5, 6.75, 7.0, 7.25, 7.5, 7.75, 8.0, 8.25, 8.5, 8.75, 9.0], "cumhaz": [0.0, 0.5092784410785001, 0.6264324220368964, 0.7344301457159439, 0.774523385809184, 0.7894487589435126, 0.8157645484171967, 0.9285525464993123, 0.991113641318472, 0.991113641318472, 1.0666122168170475, 1.112066762271593, 1.1676223178271483, 1.2889458472389128, 1.2889458472389128, 1.2889458472389128, 1.2889458472389128, 1.2889458472389128, 1.2889458472389128, 1.525056958350024, 1.525056958350024, 1.525056958350024, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238, 1.7750569583500238]}, "zc_scenario_name": "pooled_all_families"}
Y_sector (median years, sigma): {'cdn_fronted_web': [0.71, 1.21], 'india_fintech_pa': [1.7, 1.08], 'india_private_bank': [1.95, 1.02], 'global_bank': [1.65, 1.09], 'india_gov_central': [4.46, 0.81], 'india_psu_bank': [5.37, 0.72], 'india_self_hosted': [7.1, 0.58], 'india_gov_state': [7.48, 0.56]}
Z_c: constant late-life hazard 0.1633/yr for the deployed scheme; fresh replacements use the pooled early-life cumulative hazard table (yes); common-mode rho=0.0

## AI multiplier = none (1.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.531 |                 0.136 |          0.341 |                    0.095 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.67  |                 0.276 |          0.521 |                    0.223 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.819 |                 0.526 |          0.737 |                    0.478 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.971 |                 0.893 |          0.964 |                    0.886 |
| ('global_bank', 2)         |       0.195 |     0.482 |                 0.14  |          0.32  |                    0.103 |
| ('global_bank', 5)         |       0.344 |     0.616 |                 0.283 |          0.491 |                    0.236 |
| ('global_bank', 10)        |       0.579 |     0.777 |                 0.533 |          0.709 |                    0.492 |
| ('global_bank', 25)        |       0.9   |     0.959 |                 0.894 |          0.953 |                    0.888 |
| ('india_fintech_pa', 2)    |       0.195 |     0.48  |                 0.141 |          0.319 |                    0.103 |
| ('india_fintech_pa', 5)    |       0.344 |     0.614 |                 0.284 |          0.49  |                    0.237 |
| ('india_fintech_pa', 10)   |       0.579 |     0.775 |                 0.534 |          0.707 |                    0.492 |
| ('india_fintech_pa', 25)   |       0.9   |     0.959 |                 0.894 |          0.952 |                    0.888 |
| ('india_gov_central', 2)   |       0.195 |     0.379 |                 0.154 |          0.274 |                    0.125 |
| ('india_gov_central', 5)   |       0.344 |     0.512 |                 0.301 |          0.432 |                    0.267 |
| ('india_gov_central', 10)  |       0.579 |     0.699 |                 0.549 |          0.656 |                    0.521 |
| ('india_gov_central', 25)  |       0.9   |     0.937 |                 0.896 |          0.933 |                    0.893 |
| ('india_gov_state', 2)     |       0.195 |     0.295 |                 0.168 |          0.236 |                    0.149 |
| ('india_gov_state', 5)     |       0.344 |     0.432 |                 0.318 |          0.389 |                    0.297 |
| ('india_gov_state', 10)    |       0.579 |     0.641 |                 0.562 |          0.618 |                    0.546 |
| ('india_gov_state', 25)    |       0.9   |     0.92  |                 0.898 |          0.917 |                    0.896 |
| ('india_private_bank', 2)  |       0.195 |     0.47  |                 0.141 |          0.315 |                    0.105 |
| ('india_private_bank', 5)  |       0.344 |     0.603 |                 0.285 |          0.484 |                    0.239 |
| ('india_private_bank', 10) |       0.579 |     0.767 |                 0.535 |          0.702 |                    0.495 |
| ('india_private_bank', 25) |       0.9   |     0.957 |                 0.894 |          0.95  |                    0.889 |
| ('india_psu_bank', 2)      |       0.195 |     0.352 |                 0.158 |          0.261 |                    0.132 |
| ('india_psu_bank', 5)      |       0.344 |     0.485 |                 0.306 |          0.418 |                    0.276 |
| ('india_psu_bank', 10)     |       0.579 |     0.68  |                 0.553 |          0.643 |                    0.529 |
| ('india_psu_bank', 25)     |       0.9   |     0.931 |                 0.897 |          0.928 |                    0.894 |
| ('india_self_hosted', 2)   |       0.195 |     0.304 |                 0.166 |          0.24  |                    0.146 |
| ('india_self_hosted', 5)   |       0.344 |     0.441 |                 0.316 |          0.393 |                    0.293 |
| ('india_self_hosted', 10)  |       0.579 |     0.648 |                 0.56  |          0.622 |                    0.543 |
| ('india_self_hosted', 25)  |       0.9   |     0.921 |                 0.898 |          0.919 |                    0.896 |

## AI multiplier = moderate (2.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.728 |                 0.178 |          0.63  |                    0.163 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.822 |                 0.33  |          0.778 |                    0.317 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.901 |                 0.574 |          0.89  |                    0.568 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.651 |                 0.18  |          0.572 |                    0.166 |
| ('global_bank', 5)         |       0.344 |     0.744 |                 0.332 |          0.71  |                    0.321 |
| ('global_bank', 10)        |       0.579 |     0.846 |                 0.575 |          0.837 |                    0.57  |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.647 |                 0.18  |          0.57  |                    0.166 |
| ('india_fintech_pa', 5)    |       0.344 |     0.741 |                 0.332 |          0.707 |                    0.321 |
| ('india_fintech_pa', 10)   |       0.579 |     0.844 |                 0.575 |          0.835 |                    0.57  |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.49  |                 0.184 |          0.445 |                    0.174 |
| ('india_gov_central', 5)   |       0.344 |     0.593 |                 0.336 |          0.574 |                    0.328 |
| ('india_gov_central', 10)  |       0.579 |     0.742 |                 0.576 |          0.738 |                    0.573 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.358 |                 0.188 |          0.336 |                    0.182 |
| ('india_gov_state', 5)     |       0.344 |     0.477 |                 0.339 |          0.468 |                    0.335 |
| ('india_gov_state', 10)    |       0.579 |     0.665 |                 0.578 |          0.663 |                    0.576 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.633 |                 0.18  |          0.559 |                    0.166 |
| ('india_private_bank', 5)  |       0.344 |     0.726 |                 0.332 |          0.694 |                    0.322 |
| ('india_private_bank', 10) |       0.579 |     0.833 |                 0.575 |          0.825 |                    0.57  |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.448 |                 0.185 |          0.411 |                    0.176 |
| ('india_psu_bank', 5)      |       0.344 |     0.555 |                 0.337 |          0.54  |                    0.331 |
| ('india_psu_bank', 10)     |       0.579 |     0.717 |                 0.577 |          0.713 |                    0.574 |
| ('india_psu_bank', 25)     |       0.9   |     0.934 |                 0.9   |          0.934 |                    0.9   |
| ('india_self_hosted', 2)   |       0.195 |     0.373 |                 0.188 |          0.349 |                    0.181 |
| ('india_self_hosted', 5)   |       0.344 |     0.49  |                 0.339 |          0.479 |                    0.334 |
| ('india_self_hosted', 10)  |       0.579 |     0.674 |                 0.578 |          0.671 |                    0.576 |
| ('india_self_hosted', 25)  |       0.9   |     0.924 |                 0.9   |          0.924 |                    0.9   |

## AI multiplier = measured_early_life (6.0x), not agile
|                            |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:---------------------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| ('cdn_fronted_web', 2)     |       0.195 |     0.844 |                 0.195 |          0.838 |                    0.195 |
| ('cdn_fronted_web', 5)     |       0.344 |     0.868 |                 0.344 |          0.868 |                    0.344 |
| ('cdn_fronted_web', 10)    |       0.579 |     0.911 |                 0.579 |          0.911 |                    0.579 |
| ('cdn_fronted_web', 25)    |       0.9   |     0.979 |                 0.9   |          0.979 |                    0.9   |
| ('global_bank', 2)         |       0.195 |     0.742 |                 0.195 |          0.738 |                    0.195 |
| ('global_bank', 5)         |       0.344 |     0.78  |                 0.344 |          0.78  |                    0.344 |
| ('global_bank', 10)        |       0.579 |     0.854 |                 0.579 |          0.854 |                    0.579 |
| ('global_bank', 25)        |       0.9   |     0.966 |                 0.9   |          0.966 |                    0.9   |
| ('india_fintech_pa', 2)    |       0.195 |     0.738 |                 0.195 |          0.734 |                    0.195 |
| ('india_fintech_pa', 5)    |       0.344 |     0.776 |                 0.344 |          0.776 |                    0.344 |
| ('india_fintech_pa', 10)   |       0.579 |     0.852 |                 0.579 |          0.852 |                    0.579 |
| ('india_fintech_pa', 25)   |       0.9   |     0.965 |                 0.9   |          0.965 |                    0.9   |
| ('india_gov_central', 2)   |       0.195 |     0.54  |                 0.195 |          0.539 |                    0.195 |
| ('india_gov_central', 5)   |       0.344 |     0.613 |                 0.344 |          0.613 |                    0.344 |
| ('india_gov_central', 10)  |       0.579 |     0.747 |                 0.579 |          0.747 |                    0.579 |
| ('india_gov_central', 25)  |       0.9   |     0.941 |                 0.9   |          0.941 |                    0.9   |
| ('india_gov_state', 2)     |       0.195 |     0.382 |                 0.195 |          0.381 |                    0.195 |
| ('india_gov_state', 5)     |       0.344 |     0.487 |                 0.344 |          0.487 |                    0.344 |
| ('india_gov_state', 10)    |       0.579 |     0.668 |                 0.579 |          0.668 |                    0.579 |
| ('india_gov_state', 25)    |       0.9   |     0.922 |                 0.9   |          0.922 |                    0.9   |
| ('india_private_bank', 2)  |       0.195 |     0.718 |                 0.195 |          0.715 |                    0.195 |
| ('india_private_bank', 5)  |       0.344 |     0.76  |                 0.344 |          0.76  |                    0.344 |
| ('india_private_bank', 10) |       0.579 |     0.841 |                 0.579 |          0.841 |                    0.579 |
| ('india_private_bank', 25) |       0.9   |     0.963 |                 0.9   |          0.963 |                    0.9   |
| ('india_psu_bank', 2)      |       0.195 |     0.488 |                 0.195 |          0.488 |                    0.195 |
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
| ('cdn_fronted_web', 2, 'measured_early_life')     |   0.844 |  0.844 |
| ('cdn_fronted_web', 2, 'moderate')                |   0.728 |  0.719 |
| ('cdn_fronted_web', 2, 'none')                    |   0.531 |  0.492 |
| ('cdn_fronted_web', 5, 'measured_early_life')     |   0.868 |  0.868 |
| ('cdn_fronted_web', 5, 'moderate')                |   0.822 |  0.817 |
| ('cdn_fronted_web', 5, 'none')                    |   0.67  |  0.642 |
| ('cdn_fronted_web', 10, 'measured_early_life')    |   0.911 |  0.911 |
| ('cdn_fronted_web', 10, 'moderate')               |   0.901 |  0.9   |
| ('cdn_fronted_web', 10, 'none')                   |   0.819 |  0.805 |
| ('cdn_fronted_web', 25, 'measured_early_life')    |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'moderate')               |   0.979 |  0.979 |
| ('cdn_fronted_web', 25, 'none')                   |   0.971 |  0.97  |
| ('global_bank', 2, 'measured_early_life')         |   0.742 |  0.742 |
| ('global_bank', 2, 'moderate')                    |   0.651 |  0.643 |
| ('global_bank', 2, 'none')                        |   0.482 |  0.448 |
| ('global_bank', 5, 'measured_early_life')         |   0.78  |  0.78  |
| ('global_bank', 5, 'moderate')                    |   0.744 |  0.74  |
| ('global_bank', 5, 'none')                        |   0.616 |  0.592 |
| ('global_bank', 10, 'measured_early_life')        |   0.854 |  0.854 |
| ('global_bank', 10, 'moderate')                   |   0.846 |  0.845 |
| ('global_bank', 10, 'none')                       |   0.777 |  0.765 |
| ('global_bank', 25, 'measured_early_life')        |   0.966 |  0.966 |
| ('global_bank', 25, 'moderate')                   |   0.966 |  0.966 |
| ('global_bank', 25, 'none')                       |   0.959 |  0.958 |
| ('india_fintech_pa', 2, 'measured_early_life')    |   0.738 |  0.738 |
| ('india_fintech_pa', 2, 'moderate')               |   0.647 |  0.64  |
| ('india_fintech_pa', 2, 'none')                   |   0.48  |  0.446 |
| ('india_fintech_pa', 5, 'measured_early_life')    |   0.776 |  0.776 |
| ('india_fintech_pa', 5, 'moderate')               |   0.741 |  0.737 |
| ('india_fintech_pa', 5, 'none')                   |   0.614 |  0.59  |
| ('india_fintech_pa', 10, 'measured_early_life')   |   0.852 |  0.852 |
| ('india_fintech_pa', 10, 'moderate')              |   0.844 |  0.843 |
| ('india_fintech_pa', 10, 'none')                  |   0.775 |  0.763 |
| ('india_fintech_pa', 25, 'measured_early_life')   |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'moderate')              |   0.965 |  0.965 |
| ('india_fintech_pa', 25, 'none')                  |   0.959 |  0.958 |
| ('india_gov_central', 2, 'measured_early_life')   |   0.54  |  0.54  |
| ('india_gov_central', 2, 'moderate')              |   0.49  |  0.487 |
| ('india_gov_central', 2, 'none')                  |   0.379 |  0.357 |
| ('india_gov_central', 5, 'measured_early_life')   |   0.613 |  0.613 |
| ('india_gov_central', 5, 'moderate')              |   0.593 |  0.591 |
| ('india_gov_central', 5, 'none')                  |   0.512 |  0.496 |
| ('india_gov_central', 10, 'measured_early_life')  |   0.747 |  0.747 |
| ('india_gov_central', 10, 'moderate')             |   0.742 |  0.742 |
| ('india_gov_central', 10, 'none')                 |   0.699 |  0.692 |
| ('india_gov_central', 25, 'measured_early_life')  |   0.941 |  0.941 |
| ('india_gov_central', 25, 'moderate')             |   0.941 |  0.941 |
| ('india_gov_central', 25, 'none')                 |   0.937 |  0.936 |
| ('india_gov_state', 2, 'measured_early_life')     |   0.382 |  0.382 |
| ('india_gov_state', 2, 'moderate')                |   0.358 |  0.357 |
| ('india_gov_state', 2, 'none')                    |   0.295 |  0.284 |
| ('india_gov_state', 5, 'measured_early_life')     |   0.487 |  0.487 |
| ('india_gov_state', 5, 'moderate')                |   0.477 |  0.476 |
| ('india_gov_state', 5, 'none')                    |   0.432 |  0.424 |
| ('india_gov_state', 10, 'measured_early_life')    |   0.668 |  0.668 |
| ('india_gov_state', 10, 'moderate')               |   0.665 |  0.665 |
| ('india_gov_state', 10, 'none')                   |   0.641 |  0.638 |
| ('india_gov_state', 25, 'measured_early_life')    |   0.922 |  0.922 |
| ('india_gov_state', 25, 'moderate')               |   0.922 |  0.922 |
| ('india_gov_state', 25, 'none')                   |   0.92  |  0.919 |
| ('india_private_bank', 2, 'measured_early_life')  |   0.718 |  0.718 |
| ('india_private_bank', 2, 'moderate')             |   0.633 |  0.625 |
| ('india_private_bank', 2, 'none')                 |   0.47  |  0.437 |
| ('india_private_bank', 5, 'measured_early_life')  |   0.76  |  0.76  |
| ('india_private_bank', 5, 'moderate')             |   0.726 |  0.722 |
| ('india_private_bank', 5, 'none')                 |   0.603 |  0.58  |
| ('india_private_bank', 10, 'measured_early_life') |   0.841 |  0.841 |
| ('india_private_bank', 10, 'moderate')            |   0.833 |  0.832 |
| ('india_private_bank', 10, 'none')                |   0.767 |  0.756 |
| ('india_private_bank', 25, 'measured_early_life') |   0.963 |  0.963 |
| ('india_private_bank', 25, 'moderate')            |   0.963 |  0.963 |
| ('india_private_bank', 25, 'none')                |   0.957 |  0.956 |
| ('india_psu_bank', 2, 'measured_early_life')      |   0.488 |  0.488 |
| ('india_psu_bank', 2, 'moderate')                 |   0.448 |  0.445 |
| ('india_psu_bank', 2, 'none')                     |   0.352 |  0.334 |
| ('india_psu_bank', 5, 'measured_early_life')      |   0.571 |  0.571 |
| ('india_psu_bank', 5, 'moderate')                 |   0.555 |  0.553 |
| ('india_psu_bank', 5, 'none')                     |   0.485 |  0.472 |
| ('india_psu_bank', 10, 'measured_early_life')     |   0.721 |  0.721 |
| ('india_psu_bank', 10, 'moderate')                |   0.717 |  0.717 |
| ('india_psu_bank', 10, 'none')                    |   0.68  |  0.674 |
| ('india_psu_bank', 25, 'measured_early_life')     |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'moderate')                |   0.934 |  0.934 |
| ('india_psu_bank', 25, 'none')                    |   0.931 |  0.93  |
| ('india_self_hosted', 2, 'measured_early_life')   |   0.399 |  0.399 |
| ('india_self_hosted', 2, 'moderate')              |   0.373 |  0.372 |
| ('india_self_hosted', 2, 'none')                  |   0.304 |  0.292 |
| ('india_self_hosted', 5, 'measured_early_life')   |   0.5   |  0.5   |
| ('india_self_hosted', 5, 'moderate')              |   0.49  |  0.489 |
| ('india_self_hosted', 5, 'none')                  |   0.441 |  0.432 |
| ('india_self_hosted', 10, 'measured_early_life')  |   0.676 |  0.676 |
| ('india_self_hosted', 10, 'moderate')             |   0.674 |  0.674 |
| ('india_self_hosted', 10, 'none')                 |   0.648 |  0.644 |
| ('india_self_hosted', 25, 'measured_early_life')  |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'moderate')             |   0.924 |  0.924 |
| ('india_self_hosted', 25, 'none')                 |   0.921 |  0.921 |

## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile
|                            |   hybrid_classical_pq |   hybrid_pq_pq |
|:---------------------------|----------------------:|---------------:|
| ('cdn_fronted_web', 2)     |                 0.255 |          0.642 |
| ('cdn_fronted_web', 5)     |                 0.412 |          0.778 |
| ('cdn_fronted_web', 10)    |                 0.642 |          0.9   |
| ('cdn_fronted_web', 25)    |                 0.919 |          0.992 |
| ('global_bank', 2)         |                 0.291 |          0.664 |
| ('global_bank', 5)         |                 0.46  |          0.797 |
| ('global_bank', 10)        |                 0.686 |          0.912 |
| ('global_bank', 25)        |                 0.932 |          0.993 |
| ('india_fintech_pa', 2)    |                 0.293 |          0.665 |
| ('india_fintech_pa', 5)    |                 0.462 |          0.798 |
| ('india_fintech_pa', 10)   |                 0.688 |          0.912 |
| ('india_fintech_pa', 25)   |                 0.932 |          0.993 |
| ('india_gov_central', 2)   |                 0.405 |          0.722 |
| ('india_gov_central', 5)   |                 0.589 |          0.845 |
| ('india_gov_central', 10)  |                 0.785 |          0.938 |
| ('india_gov_central', 25)  |                 0.957 |          0.996 |
| ('india_gov_state', 2)     |                 0.57  |          0.8   |
| ('india_gov_state', 5)     |                 0.736 |          0.899 |
| ('india_gov_state', 10)    |                 0.876 |          0.963 |
| ('india_gov_state', 25)    |                 0.977 |          0.998 |
| ('india_private_bank', 2)  |                 0.301 |          0.669 |
| ('india_private_bank', 5)  |                 0.473 |          0.802 |
| ('india_private_bank', 10) |                 0.697 |          0.915 |
| ('india_private_bank', 25) |                 0.935 |          0.993 |
| ('india_psu_bank', 2)      |                 0.448 |          0.743 |
| ('india_psu_bank', 5)      |                 0.631 |          0.861 |
| ('india_psu_bank', 10)     |                 0.813 |          0.946 |
| ('india_psu_bank', 25)     |                 0.963 |          0.996 |
| ('india_self_hosted', 2)   |                 0.546 |          0.789 |
| ('india_self_hosted', 5)   |                 0.717 |          0.892 |
| ('india_self_hosted', 10)  |                 0.865 |          0.96  |
| ('india_self_hosted', 25)  |                 0.974 |          0.997 |
