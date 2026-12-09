# Quantum clock scenarios

## RSA-2048 physical-qubit requirement (comparable: surface/QLDPC, p=1e-3, 1 us, <= ~1 week)
| date       | authors                              |   physical_qubits |      frontier | runtime   |
|:-----------|:-------------------------------------|------------------:|--------------:|:----------|
| 2012-09-01 | Fowler et al.                        |          1e+09    |      1e+09    | ~1 day    |
| 2017-03-01 | O'Gorman & Campbell                  |          2.3e+08  |      2.3e+08  | unknown   |
| 2019-02-01 | Gheorghiu & Mosca                    |          1.72e+08 |      1.72e+08 | 1 day     |
| 2019-05-23 | Gidney & Ekerå                       |          2e+07    |      2e+07    | 8 h       |
| 2025-05-21 | Gidney                               |     897864        | 897864        | ~5 days   |
| 2026-02-01 | Webster et al. (Iceberg Pinnacle v2) |     381000        | 381000        | 1 day     |


Requirement frontier slope: -0.264 log10/yr (1.84x fewer qubits per year; halving every 1.1 yr). Residual sd 0.32 dex.

- trend_cap_double_2y_req_trend: crossing 2035.2
- trend_cap_double_2y_req_frozen: crossing 2049.8
- trend_cap_double_1y_req_trend: crossing 2032.8
- trend_cap_double_1y_req_frozen: crossing 2037.9
- trend_cap_double_3y_req_trend: crossing 2039.0
- trend_cap_double_3y_req_frozen: crossing 2061.7

Caveat: qubit counts ignore error rates, connectivity and runtime; a crossing is necessary, not sufficient. These are scenarios for the sensitivity table, not forecasts.

## Scenarios (P(CRQC within 10y of 2027), within 20y)

- expert_GRI2025_mid: p10=0.35, p20=0.75
- expert_optimistic: p10=0.15, p20=0.50
- expert_pessimistic: p10=0.50, p20=0.90
- trend_cap_double_2y_req_trend: p10=0.72, p20=1.00
- trend_cap_double_2y_req_frozen: p10=0.00, p20=0.18
- trend_cap_double_1y_req_trend: p10=0.92, p20=1.00
- trend_cap_double_1y_req_frozen: p10=0.38, p20=1.00
- trend_cap_double_3y_req_trend: p10=0.25, p20=1.00
- trend_cap_double_3y_req_frozen: p10=0.00, p20=0.00