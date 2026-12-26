# Robustness analyses

## R1. Posterior-predictive exposure (Jeffreys posterior on the late-life hazard, shared by both PQ legs)

| hazard posterior | shape | scheme-years | mean | sector | classical | pq_only | hybrid_classical_pq | hybrid_pq_pq | hybrid_classical_pq_pq | P(PQ-only worse than classical) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| structured lattice (1 event) | 1.5 | 34.5 | 0.043 | cdn_fronted_web | 0.579 | 0.406 | 0.276 | 0.244 | 0.177 | 0.21 (break-even 0.066/yr) |
| structured lattice (1 event) | 1.5 | 34.5 | 0.043 | india_private_bank | 0.579 | 0.427 | 0.322 | 0.292 | 0.237 | 0.19 (break-even 0.068/yr) |
| structured lattice (1 event) | 1.5 | 34.5 | 0.043 | india_psu_bank | 0.579 | 0.478 | 0.419 | 0.396 | 0.365 | 0.17 (break-even 0.073/yr) |
| structured lattice (1 event) | 1.5 | 34.5 | 0.043 | india_gov_state | 0.579 | 0.508 | 0.470 | 0.453 | 0.433 | 0.15 (break-even 0.077/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | cdn_fronted_web | 0.579 | 0.284 | 0.200 | 0.175 | 0.133 | 0.13 (break-even 0.066/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_private_bank | 0.579 | 0.325 | 0.257 | 0.234 | 0.200 | 0.12 (break-even 0.068/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_psu_bank | 0.579 | 0.415 | 0.378 | 0.360 | 0.341 | 0.11 (break-even 0.073/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_gov_state | 0.579 | 0.465 | 0.442 | 0.428 | 0.416 | 0.10 (break-even 0.077/yr) |
| all families pooled | 5.5 | 79.0 | 0.070 | cdn_fronted_web | 0.579 | 0.565 | 0.373 | 0.380 | 0.261 | 0.50 (break-even 0.066/yr) |
| all families pooled | 5.5 | 79.0 | 0.070 | india_private_bank | 0.579 | 0.559 | 0.405 | 0.407 | 0.310 | 0.46 (break-even 0.068/yr) |
| all families pooled | 5.5 | 79.0 | 0.070 | india_psu_bank | 0.579 | 0.557 | 0.472 | 0.467 | 0.412 | 0.40 (break-even 0.073/yr) |
| all families pooled | 5.5 | 79.0 | 0.070 | india_gov_state | 0.579 | 0.561 | 0.507 | 0.501 | 0.466 | 0.36 (break-even 0.077/yr) |

## R2. Decryption-relevant event definition (practical, or post-attack cost < 2^100)

Schemes with a first decryption-relevant event: 78 of 215; KM P(event by 1 y) = 0.347, by 5 y = 0.588.

| population | late events | scheme-years | rate | exact 95% CI | late events (scheme, age) |
|---|---:|---:|---:|---|---|
| all families | 4 | 85.1 | 0.047 | [0.013, 0.120] | nist1-rqc (2.1 y); nist1-sike (4.6 y); nist1-rainbow (4.2 y); nist1-gemss (4.0 y) |
| structured lattice | 0 | 35.5 | 0.000 | [0.000, 0.104] |  |

First decryption-relevant events by cohort (any time): KpqC 8/17, NGCC 26/84, NIST-ADDSIG 15/41, NIST-PQC 29/73

## R3. Competing risks: Aalen-Johansen cumulative incidence (elimination for non-security reasons competes)

| age (y) | 1 - KM | Aalen-Johansen CIF | 95% CI |
|---:|---:|---:|---|
| 0.5 | 0.471 | 0.471 | [0.401, 0.539] |
| 1 | 0.552 | 0.550 | [0.477, 0.618] |
| 2 | 0.657 | 0.605 | [0.531, 0.672] |
| 5 | 0.854 | 0.675 | [0.600, 0.738] |

Non-security departures without a prior event: 49; events: 132.

Worst-case bound (no censoring at departure, events after elimination counted): 4 extra first events (all-severe), 5 under the strong definition; P(event by 1 y) = 0.550, by 5 y = 0.704.

Strong first events that occur only after departure: nist1-round2 (lattice-structured, 2.2 y); nist1-big-quake (code, 2.2 y); nist1-classic-mceliece (code, 8.7 y); nist1-nts-kem (code, 3.0 y); nist1-luov (multivariate, 2.6 y)

## R4. Cox model with standard errors clustered on the attacker group of the first severe event

132 events in 85 attacker clusters (schemes without an event are their own cluster).

| covariate                  |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |   robust lower |   robust upper |   robust p |
|:---------------------------|------------:|----------------------:|----------------------:|------:|---------------:|---------------:|-----------:|
| group_braid                |       5.097 |                 0.649 |                40.026 | 0.121 |          2.975 |          8.732 |      0     |
| group_code                 |       2.028 |                 1.314 |                 3.13  | 0.001 |          1.421 |          2.894 |      0     |
| group_hash                 |       0.766 |                 0.283 |                 2.073 | 0.6   |          0.341 |          1.725 |      0.52  |
| group_isogeny              |       1.021 |                 0.415 |                 2.507 | 0.965 |          0.513 |          2.031 |      0.954 |
| group_lattice-unstructured |       1.417 |                 0.699 |                 2.873 | 0.333 |          0.747 |          2.689 |      0.285 |
| group_multivariate         |       2.082 |                 1.204 |                 3.6   | 0.009 |          1.231 |          3.522 |      0.006 |
| group_other                |       3.366 |                 1.611 |                 7.033 | 0.001 |          1.49  |          7.601 |      0.004 |
| group_symmetric            |       0.962 |                 0.458 |                 2.02  | 0.919 |          0.45  |          2.057 |      0.921 |
| type_SIG                   |       1.646 |                 1.079 |                 2.509 | 0.021 |          1.08  |          2.508 |      0.021 |
| competition_KpqC           |       1.886 |                 1.004 |                 3.545 | 0.049 |          1.173 |          3.034 |      0.009 |
| competition_NGCC           |       4.26  |                 2.683 |                 6.765 | 0     |          2.486 |          7.301 |      0     |
| competition_NIST-ADDSIG    |       1.105 |                 0.653 |                 1.868 | 0.711 |          0.629 |          1.939 |      0.729 |

Pooled P(first severe event within 1 y) = 0.552; Greenwood 95% CI [0.482, 0.624]; attacker-cluster bootstrap 95% CI [0.434, 0.643].

## R5. Time-origin sensitivity: 78-day first-severe rates with each cohort's origin moved -30 / 0 / +30 days

| cohort | -30 d | as published | +30 d |
|---|---|---|---|
| NIST-PQC | 1.08 (15) | 1.15 (15) | 1.36 (17) |
| KpqC | 0.87 (3) | 0.93 (3) | 1.00 (3) |
| NIST-ADDSIG | 2.13 (15) | 2.58 (15) | 2.68 (15) |
| NGCC | 3.91 (50) | 6.28 (54) | 11.84 (54) |

Cells: events per scheme-year in the first 78 days (number of events). Moving the origin later drops events dated before the new origin to T = 0.5 d, so early events are kept, not lost.

## R6. Quantum-timeline scenarios (GRI optimistic / mid / pessimistic), 10-year secrecy, rho = 0, Jeffreys posterior hazard

| quantum                     | sector          |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:----------------------------|:----------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| slow CRQC (GRI optimistic)  | cdn_fronted_web |       0.332 |     0.371 |                 0.156 |          0.209 |                    0.097 |
| slow CRQC (GRI optimistic)  | india_psu_bank  |       0.332 |     0.337 |                 0.234 |          0.256 |                    0.201 |
| slow CRQC (GRI optimistic)  | india_gov_state |       0.332 |     0.331 |                 0.264 |          0.277 |                    0.24  |
| GRI-mid                     | cdn_fronted_web |       0.579 |     0.406 |                 0.276 |          0.244 |                    0.177 |
| GRI-mid                     | india_psu_bank  |       0.579 |     0.478 |                 0.419 |          0.396 |                    0.365 |
| GRI-mid                     | india_gov_state |       0.579 |     0.508 |                 0.47  |          0.453 |                    0.433 |
| fast CRQC (GRI pessimistic) | cdn_fronted_web |       0.749 |     0.432 |                 0.359 |          0.27  |                    0.232 |
| fast CRQC (GRI pessimistic) | india_psu_bank  |       0.749 |     0.577 |                 0.548 |          0.496 |                    0.48  |
| fast CRQC (GRI pessimistic) | india_gov_state |       0.749 |     0.631 |                 0.613 |          0.577 |                    0.567 |

## R7. Exposure averaged over migration-rate uncertainty (k in {0.6, 1.13, 1.9} x slow divisor in {2, 3, 5}), 10-year secrecy, GRI-mid, posterior hazard

Cells: mean over the nine (k, divisor) combinations (min-max across them).

| sector             | classical         | pq_only           | hybrid_classical_pq   | hybrid_pq_pq      | hybrid_classical_pq_pq   |
|:-------------------|:------------------|:------------------|:----------------------|:------------------|:-------------------------|
| cdn_fronted_web    | 0.579 (0.58-0.58) | 0.409 (0.40-0.42) | 0.281 (0.26-0.31)     | 0.250 (0.23-0.27) | 0.184 (0.16-0.22)        |
| india_private_bank | 0.579 (0.58-0.58) | 0.432 (0.41-0.46) | 0.331 (0.29-0.38)     | 0.301 (0.26-0.36) | 0.249 (0.19-0.31)        |
| india_gov_central  | 0.579 (0.58-0.58) | 0.474 (0.42-0.55) | 0.409 (0.30-0.53)     | 0.386 (0.27-0.52) | 0.352 (0.21-0.51)        |
| india_psu_bank     | 0.579 (0.58-0.58) | 0.486 (0.42-0.56) | 0.429 (0.31-0.55)     | 0.409 (0.28-0.55) | 0.379 (0.22-0.54)        |
| india_self_hosted  | 0.579 (0.58-0.58) | 0.505 (0.43-0.57) | 0.464 (0.33-0.57)     | 0.447 (0.30-0.57) | 0.424 (0.25-0.57)        |
| india_gov_state    | 0.579 (0.58-0.58) | 0.509 (0.43-0.58) | 0.470 (0.33-0.57)     | 0.454 (0.30-0.57) | 0.433 (0.25-0.57)        |
