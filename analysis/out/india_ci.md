# India scan: entity-clustered 95% bootstrap CIs

Targets 3399; reachable (completed a TLS handshake) 2405; PQ 1202 = 50.0% of reachable, 35.4% of all targets.

PQ status = the browser-like probe (offering X25519MLKEM768, X25519, P-256, P-384) NEGOTIATED X25519MLKEM768, i.e. server-side default selection. Of these, 1185 also completed the PQ-only probe; 17 did not (probe inconsistency); hosts that completed the PQ-only probe but did not select PQ for a browser-like offer: 0.

| slice | hosts | entities (clusters) | PQ share | 95% CI (entity bootstrap) |
|---|---:|---:|---:|---|
| all reachable | 2405 | 465 | 50.0% | [45.2%, 54.7%] |
| sector: banks | 759 | 117 | 46.6% | [36.9%, 56.2%] |
| sector: fininfra | 326 | 59 | 54.9% | [42.7%, 66.0%] |
| sector: fintech_aa | 1046 | 216 | 59.8% | [52.9%, 66.3%] |
| sector: gov | 274 | 74 | 15.7% | [10.1%, 21.7%] |
| hosting: CDN/cloud | 1525 | 347 | 70.6% | [65.9%, 75.2%] |
| hosting: Indian DC/hosting | 328 | 101 | 2.4% | [0.7%, 4.9%] |
| hosting: self (own AS) | 355 | 115 | 11.5% | [6.9%, 17.5%] |
| hosting: unknown | 197 | 99 | 39.1% | [28.2%, 51.8%] |
| category: banks/foreign | 114 | 42 | 59.6% | [44.6%, 72.6%] |
| category: banks/private_sector | 290 | 21 | 47.2% | [28.3%, 65.2%] |
| category: banks/public_sector | 108 | 12 | 14.8% | [7.5%, 24.4%] |
| category: banks/regional_rural | 133 | 27 | 52.6% | [37.1%, 67.1%] |
| category: banks/small_finance | 86 | 11 | 61.6% | [27.1%, 81.9%] |
| category: fininfra/insurer_general | 76 | 9 | 64.5% | [37.5%, 86.3%] |
| category: fininfra/insurer_life | 85 | 9 | 47.1% | [27.4%, 66.2%] |
| category: fininfra/regulator | 30 | 11 | 36.7% | [13.0%, 58.3%] |
| category: fintech_aa/account_aggregator | 59 | 17 | 50.8% | [32.6%, 69.4%] |
| category: fintech_aa/card_network | 32 | 4 | 37.5% | [27.0%, 100.0%] |
| category: fintech_aa/fip_fiu_member | 374 | 70 | 65.8% | [51.9%, 78.4%] |
| category: fintech_aa/payment_aggregator | 321 | 59 | 58.3% | [45.8%, 69.5%] |
| category: fintech_aa/ppi_issuer | 72 | 29 | 54.2% | [40.3%, 71.2%] |
| category: fintech_aa/upi_tpap | 165 | 28 | 63.0% | [49.1%, 80.3%] |
| category: gov/central | 162 | 53 | 22.2% | [14.9%, 30.6%] |
| category: gov/state_ut | 112 | 21 | 6.2% | [1.0%, 13.6%] |
| role: api | 436 | 143 | 53.4% | [43.2%, 63.0%] |
| role: homepage | 1159 | 451 | 52.6% | [48.4%, 57.0%] |
| role: mobile-backend | 134 | 83 | 56.0% | [45.6%, 65.9%] |
| role: netbanking | 476 | 143 | 44.3% | [33.8%, 55.0%] |
| role: other | 133 | 70 | 40.6% | [28.6%, 54.8%] |
| role: upi | 67 | 31 | 28.4% | [16.7%, 40.7%] |

Hosting classes with the bootstrap clustered on provider (ASN/provider label) instead:

| hosting class | hosts | providers | PQ share | 95% CI (provider bootstrap) |
|---|---:|---:|---:|---|
| CDN/cloud | 1525 | 15 | 70.6% | [49.4%, 93.2%] |
| Indian DC/hosting | 328 | 17 | 2.4% | [0.4%, 6.5%] |
| self (own AS) | 355 | 99 | 11.5% | [4.7%, 19.8%] |
| unknown | 197 | 2 | 39.1% | [0.0%, 39.7%] |