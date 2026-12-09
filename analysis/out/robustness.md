# Robustness analyses

## R1. Posterior-predictive exposure (Jeffreys posterior on the late-life hazard, shared by both PQ legs)

| hazard posterior | shape | scheme-years | mean | sector | classical | pq_only | hybrid_classical_pq | hybrid_pq_pq | hybrid_classical_pq_pq | P(PQ-only worse than classical) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | cdn_fronted_web | 0.579 | 0.401 | 0.272 | 0.239 | 0.174 | 0.20 (break-even 0.066/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_private_bank | 0.579 | 0.422 | 0.319 | 0.287 | 0.235 | 0.18 (break-even 0.069/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_psu_bank | 0.579 | 0.475 | 0.417 | 0.394 | 0.363 | 0.16 (break-even 0.074/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_gov_state | 0.579 | 0.506 | 0.469 | 0.451 | 0.432 | 0.14 (break-even 0.078/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | cdn_fronted_web | 0.579 | 0.282 | 0.199 | 0.173 | 0.132 | 0.13 (break-even 0.066/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_private_bank | 0.579 | 0.324 | 0.256 | 0.232 | 0.199 | 0.12 (break-even 0.069/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_psu_bank | 0.579 | 0.414 | 0.377 | 0.359 | 0.340 | 0.11 (break-even 0.074/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_gov_state | 0.579 | 0.465 | 0.441 | 0.427 | 0.415 | 0.10 (break-even 0.078/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | cdn_fronted_web | 0.579 | 0.561 | 0.370 | 0.375 | 0.257 | 0.48 (break-even 0.066/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_private_bank | 0.579 | 0.555 | 0.403 | 0.402 | 0.307 | 0.45 (break-even 0.069/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_psu_bank | 0.579 | 0.554 | 0.470 | 0.463 | 0.410 | 0.38 (break-even 0.074/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_gov_state | 0.579 | 0.559 | 0.506 | 0.498 | 0.464 | 0.33 (break-even 0.078/yr) |

## R2. Decryption-relevant event definition (practical, or post-attack cost < 2^100)

Schemes with a first decryption-relevant event: 76 of 215; KM P(event by 1 y) = 0.342, by 5 y = 0.574.

| population | late events | scheme-years | rate | exact 95% CI | late events (scheme, age) |
|---|---:|---:|---:|---|---|
| all families | 4 | 85.7 | 0.047 | [0.013, 0.120] | nist1-rqc (2.1 y); nist1-sike (4.6 y); nist1-rainbow (4.2 y); nist1-gemss (4.0 y) |
| structured lattice | 0 | 36.1 | 0.000 | [0.000, 0.102] |  |

First decryption-relevant events by cohort (any time): KpqC 7/17, NGCC 26/84, NIST-ADDSIG 15/41, NIST-PQC 28/73

## R3. Competing risks: Aalen-Johansen cumulative incidence (elimination for non-security reasons competes)

| age (y) | 1 - KM | Aalen-Johansen CIF | 95% CI |
|---:|---:|---:|---|
| 0.5 | 0.450 | 0.450 | [0.380, 0.518] |
| 1 | 0.526 | 0.525 | [0.451, 0.594] |
| 2 | 0.620 | 0.575 | [0.500, 0.643] |
| 5 | 0.782 | 0.632 | [0.554, 0.699] |

Non-security departures without a prior event: 51; events: 122.

Worst-case bound (no censoring at departure, events after elimination counted): 3 extra first events (all-severe), 5 under the strong definition; P(event by 1 y) = 0.525, by 5 y = 0.652.

Strong first events that occur only after departure: nist1-round2 (lattice-structured, 2.2 y); nist1-big-quake (code, 2.2 y); nist1-classic-mceliece (code, 8.7 y); nist1-nts-kem (code, 3.0 y); nist1-luov (multivariate, 2.6 y)

## R4. Cox model with standard errors clustered on the attacker group of the first severe event

122 events in 77 attacker clusters (schemes without an event are their own cluster).

| covariate                  |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |   robust lower |   robust upper |   robust p |
|:---------------------------|------------:|----------------------:|----------------------:|------:|---------------:|---------------:|-----------:|
| group_braid                |       5.747 |                 0.724 |                45.642 | 0.098 |          3.254 |         10.152 |      0     |
| group_code                 |       2.319 |                 1.473 |                 3.65  | 0     |          1.588 |          3.386 |      0     |
| group_hash                 |       0.78  |                 0.255 |                 2.381 | 0.662 |          0.283 |          2.146 |      0.63  |
| group_isogeny              |       1.035 |                 0.385 |                 2.788 | 0.945 |          0.446 |          2.402 |      0.935 |
| group_lattice-unstructured |       1.642 |                 0.799 |                 3.376 | 0.177 |          0.861 |          3.133 |      0.132 |
| group_multivariate         |       2.661 |                 1.512 |                 4.681 | 0.001 |          1.574 |          4.497 |      0     |
| group_other                |       3.82  |                 1.808 |                 8.074 | 0     |          1.682 |          8.678 |      0.001 |
| group_symmetric            |       1.125 |                 0.514 |                 2.463 | 0.769 |          0.495 |          2.558 |      0.779 |
| type_SIG                   |       1.468 |                 0.948 |                 2.272 | 0.085 |          0.938 |          2.295 |      0.093 |
| competition_KpqC           |       1.705 |                 0.892 |                 3.259 | 0.106 |          1.031 |          2.821 |      0.038 |
| competition_NGCC           |       3.917 |                 2.45  |                 6.262 | 0     |          2.228 |          6.886 |      0     |
| competition_NIST-ADDSIG    |       1.069 |                 0.619 |                 1.844 | 0.812 |          0.594 |          1.922 |      0.825 |

Pooled P(first severe event within 1 y) = 0.526; Greenwood 95% CI [0.457, 0.600]; attacker-cluster bootstrap 95% CI [0.404, 0.627].

## R5. Time-origin sensitivity: 78-day first-severe rates with each cohort's origin moved -30 / 0 / +30 days

| cohort | -30 d | as published | +30 d |
|---|---|---|---|
| NIST-PQC | 1.08 (15) | 1.15 (15) | 1.36 (17) |
| KpqC | 0.57 (2) | 0.59 (2) | 0.62 (2) |
| NIST-ADDSIG | 2.13 (15) | 2.58 (15) | 2.68 (15) |
| NGCC | 3.91 (50) | 5.76 (50) | 10.80 (50) |

Cells: events per scheme-year in the first 78 days (number of events). Moving the origin later drops events dated before the new origin to T = 0.5 d, so early events are kept, not lost.

## R6. Quantum-timeline scenarios (GRI optimistic / mid / pessimistic), 10-year secrecy, rho = 0, Jeffreys posterior hazard

| quantum                     | sector          |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:----------------------------|:----------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| slow CRQC (GRI optimistic)  | cdn_fronted_web |       0.332 |     0.366 |                 0.154 |          0.204 |                    0.095 |
| slow CRQC (GRI optimistic)  | india_psu_bank  |       0.332 |     0.334 |                 0.233 |          0.253 |                    0.199 |
| slow CRQC (GRI optimistic)  | india_gov_state |       0.332 |     0.329 |                 0.263 |          0.275 |                    0.239 |
| GRI-mid                     | cdn_fronted_web |       0.579 |     0.401 |                 0.272 |          0.239 |                    0.174 |
| GRI-mid                     | india_psu_bank  |       0.579 |     0.475 |                 0.417 |          0.394 |                    0.363 |
| GRI-mid                     | india_gov_state |       0.579 |     0.506 |                 0.469 |          0.451 |                    0.432 |
| fast CRQC (GRI pessimistic) | cdn_fronted_web |       0.749 |     0.427 |                 0.354 |          0.264 |                    0.228 |
| fast CRQC (GRI pessimistic) | india_psu_bank  |       0.749 |     0.574 |                 0.545 |          0.493 |                    0.478 |
| fast CRQC (GRI pessimistic) | india_gov_state |       0.749 |     0.629 |                 0.612 |          0.574 |                    0.565 |

## R7. Exposure averaged over migration-rate uncertainty (k in {0.6, 1.13, 1.9} x slow divisor in {2, 3, 5}), 10-year secrecy, GRI-mid, posterior hazard

Cells: mean over the nine (k, divisor) combinations (min-max across them).

| sector             | classical         | pq_only           | hybrid_classical_pq   | hybrid_pq_pq      | hybrid_classical_pq_pq   |
|:-------------------|:------------------|:------------------|:----------------------|:------------------|:-------------------------|
| cdn_fronted_web    | 0.579 (0.58-0.58) | 0.404 (0.40-0.41) | 0.278 (0.26-0.30)     | 0.245 (0.23-0.27) | 0.181 (0.16-0.21)        |
| india_private_bank | 0.579 (0.58-0.58) | 0.428 (0.41-0.45) | 0.328 (0.29-0.38)     | 0.297 (0.25-0.35) | 0.246 (0.19-0.31)        |
| india_gov_central  | 0.579 (0.58-0.58) | 0.471 (0.41-0.55) | 0.407 (0.30-0.53)     | 0.383 (0.27-0.52) | 0.350 (0.21-0.51)        |
| india_psu_bank     | 0.579 (0.58-0.58) | 0.483 (0.41-0.56) | 0.428 (0.31-0.55)     | 0.406 (0.28-0.55) | 0.377 (0.22-0.54)        |
| india_self_hosted  | 0.579 (0.58-0.58) | 0.503 (0.42-0.57) | 0.462 (0.33-0.57)     | 0.445 (0.29-0.57) | 0.423 (0.24-0.57)        |
| india_gov_state    | 0.579 (0.58-0.58) | 0.507 (0.42-0.58) | 0.469 (0.33-0.57)     | 0.452 (0.30-0.57) | 0.432 (0.25-0.57)        |
