# Migration-curve fits

- cloudflare_clients: k=1.16/yr, midpoint=2025.7, n=4
- domcop_top1m_panel: k=1.10/yr, midpoint=2026.1, n=3

Pooled logistic rate k = 1.13/yr (median of fitted series)

| sector | level now | k | Y median (yrs, from 2027) | sigma |
|---|---|---|---|---|
| cdn_fronted_web | 0.706 | 1.13 | 0.7 | 1.21 |
| india_fintech_pa | 0.583 | 0.56 | 1.7 | 1.08 |
| india_private_bank | 0.472 | 0.56 | 1.9 | 1.02 |
| global_bank | 0.610 | 0.56 | 1.6 | 1.09 |
| india_gov_central | 0.222 | 0.38 | 4.5 | 0.81 |
| india_psu_bank | 0.148 | 0.38 | 5.4 | 0.72 |
| india_self_hosted | 0.072 | 0.38 | 7.1 | 0.58 |
| india_gov_state | 0.062 | 0.38 | 7.5 | 0.56 |

Sensitivity of median Y to the assumed slow-sector rate (k/2 for mid sectors kept):

| sector | k/2 | k/3 (main) | k/5 |
|---|---|---|---|
| cdn_fronted_web | 0.7 | 0.7 | 0.7 |
| india_fintech_pa | 1.7 | 1.7 | 1.7 |
| india_private_bank | 1.9 | 1.9 | 1.9 |
| global_bank | 1.6 | 1.6 | 1.6 |
| india_gov_central | 3.0 | 4.5 | 7.5 |
| india_psu_bank | 3.6 | 5.4 | 9.0 |
| india_self_hosted | 4.7 | 7.1 | 11.9 |
| india_gov_state | 5.0 | 7.5 | 12.5 |