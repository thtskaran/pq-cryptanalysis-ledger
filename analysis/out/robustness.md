# Robustness analyses

## R1. Posterior-predictive exposure (Jeffreys posterior on the late-life hazard, shared by both PQ legs)

| hazard posterior | shape | scheme-years | mean | sector | classical | pq_only | hybrid_classical_pq | hybrid_pq_pq | hybrid_classical_pq_pq | P(PQ-only worse than classical) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | cdn_fronted_web | 0.579 | 0.402 | 0.273 | 0.240 | 0.174 | 0.20 (break-even 0.066/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_private_bank | 0.579 | 0.423 | 0.320 | 0.288 | 0.235 | 0.19 (break-even 0.068/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_psu_bank | 0.579 | 0.476 | 0.418 | 0.394 | 0.364 | 0.16 (break-even 0.074/yr) |
| structured lattice (1 event) | 1.5 | 35.1 | 0.043 | india_gov_state | 0.579 | 0.506 | 0.469 | 0.452 | 0.432 | 0.14 (break-even 0.077/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | cdn_fronted_web | 0.579 | 0.283 | 0.199 | 0.174 | 0.133 | 0.13 (break-even 0.066/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_private_bank | 0.579 | 0.324 | 0.257 | 0.233 | 0.199 | 0.12 (break-even 0.068/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_psu_bank | 0.579 | 0.415 | 0.377 | 0.359 | 0.340 | 0.11 (break-even 0.074/yr) |
| structured-lattice KEMs only (0 events) | 0.5 | 17.4 | 0.029 | india_gov_state | 0.579 | 0.465 | 0.441 | 0.427 | 0.415 | 0.10 (break-even 0.077/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | cdn_fronted_web | 0.579 | 0.562 | 0.371 | 0.376 | 0.258 | 0.49 (break-even 0.066/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_private_bank | 0.579 | 0.557 | 0.404 | 0.404 | 0.308 | 0.45 (break-even 0.068/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_psu_bank | 0.579 | 0.555 | 0.471 | 0.465 | 0.411 | 0.38 (break-even 0.074/yr) |
| all families pooled | 5.5 | 79.6 | 0.069 | india_gov_state | 0.579 | 0.559 | 0.506 | 0.499 | 0.465 | 0.34 (break-even 0.077/yr) |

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
| 0.5 | 0.467 | 0.467 | [0.396, 0.534] |
| 1 | 0.547 | 0.545 | [0.472, 0.613] |
| 2 | 0.646 | 0.600 | [0.525, 0.667] |
| 5 | 0.849 | 0.669 | [0.595, 0.733] |

Non-security departures without a prior event: 50; events: 131.

Worst-case bound (no censoring at departure, events after elimination counted): 3 extra first events (all-severe), 5 under the strong definition; P(event by 1 y) = 0.545, by 5 y = 0.692.

Strong first events that occur only after departure: nist1-round2 (lattice-structured, 2.2 y); nist1-big-quake (code, 2.2 y); nist1-classic-mceliece (code, 8.7 y); nist1-nts-kem (code, 3.0 y); nist1-luov (multivariate, 2.6 y)

## R4. Cox model with standard errors clustered on the attacker group of the first severe event

131 events in 82 attacker clusters (schemes without an event are their own cluster).

| covariate                  |   exp(coef) |   exp(coef) lower 95% |   exp(coef) upper 95% |     p |   robust lower |   robust upper |   robust p |
|:---------------------------|------------:|----------------------:|----------------------:|------:|---------------:|---------------:|-----------:|
| group_braid                |       5.626 |                 0.712 |                44.474 | 0.102 |          3.245 |          9.755 |      0     |
| group_code                 |       2.1   |                 1.357 |                 3.249 | 0.001 |          1.464 |          3.011 |      0     |
| group_hash                 |       0.814 |                 0.3   |                 2.208 | 0.686 |          0.36  |          1.842 |      0.621 |
| group_isogeny              |       1.067 |                 0.434 |                 2.627 | 0.887 |          0.538 |          2.116 |      0.852 |
| group_lattice-unstructured |       1.447 |                 0.712 |                 2.938 | 0.307 |          0.762 |          2.747 |      0.259 |
| group_multivariate         |       2.23  |                 1.286 |                 3.866 | 0.004 |          1.316 |          3.778 |      0.003 |
| group_other                |       3.495 |                 1.67  |                 7.317 | 0.001 |          1.548 |          7.894 |      0.003 |
| group_symmetric            |       1.016 |                 0.482 |                 2.139 | 0.967 |          0.475 |          2.174 |      0.968 |
| type_SIG                   |       1.567 |                 1.025 |                 2.395 | 0.038 |          1.024 |          2.397 |      0.038 |
| competition_KpqC           |       1.901 |                 1.009 |                 3.581 | 0.047 |          1.192 |          3.034 |      0.007 |
| competition_NGCC           |       4.425 |                 2.777 |                 7.051 | 0     |          2.556 |          7.662 |      0     |
| competition_NIST-ADDSIG    |       1.153 |                 0.68  |                 1.954 | 0.598 |          0.654 |          2.031 |      0.623 |

Pooled P(first severe event within 1 y) = 0.547; Greenwood 95% CI [0.477, 0.619]; attacker-cluster bootstrap 95% CI [0.431, 0.642].

## R5. Time-origin sensitivity: 78-day first-severe rates with each cohort's origin moved -30 / 0 / +30 days

| cohort | -30 d | as published | +30 d |
|---|---|---|---|
| NIST-PQC | 1.08 (15) | 1.15 (15) | 1.36 (17) |
| KpqC | 0.57 (2) | 0.59 (2) | 0.62 (2) |
| NIST-ADDSIG | 2.13 (15) | 2.58 (15) | 2.68 (15) |
| NGCC | 3.91 (50) | 6.28 (54) | 11.84 (54) |

Cells: events per scheme-year in the first 78 days (number of events). Moving the origin later drops events dated before the new origin to T = 0.5 d, so early events are kept, not lost.

## R6. Quantum-timeline scenarios (GRI optimistic / mid / pessimistic), 10-year secrecy, rho = 0, Jeffreys posterior hazard

| quantum                     | sector          |   classical |   pq_only |   hybrid_classical_pq |   hybrid_pq_pq |   hybrid_classical_pq_pq |
|:----------------------------|:----------------|------------:|----------:|----------------------:|---------------:|-------------------------:|
| slow CRQC (GRI optimistic)  | cdn_fronted_web |       0.332 |     0.367 |                 0.154 |          0.205 |                    0.096 |
| slow CRQC (GRI optimistic)  | india_psu_bank  |       0.332 |     0.335 |                 0.233 |          0.253 |                    0.2   |
| slow CRQC (GRI optimistic)  | india_gov_state |       0.332 |     0.33  |                 0.263 |          0.275 |                    0.24  |
| GRI-mid                     | cdn_fronted_web |       0.579 |     0.402 |                 0.273 |          0.24  |                    0.174 |
| GRI-mid                     | india_psu_bank  |       0.579 |     0.476 |                 0.418 |          0.394 |                    0.364 |
| GRI-mid                     | india_gov_state |       0.579 |     0.506 |                 0.469 |          0.452 |                    0.432 |
| fast CRQC (GRI pessimistic) | cdn_fronted_web |       0.749 |     0.428 |                 0.355 |          0.266 |                    0.229 |
| fast CRQC (GRI pessimistic) | india_psu_bank  |       0.749 |     0.575 |                 0.546 |          0.494 |                    0.478 |
| fast CRQC (GRI pessimistic) | india_gov_state |       0.749 |     0.629 |                 0.612 |          0.575 |                    0.566 |

## R7. Exposure averaged over migration-rate uncertainty (k in {0.6, 1.13, 1.9} x slow divisor in {2, 3, 5}), 10-year secrecy, GRI-mid, posterior hazard

Cells: mean over the nine (k, divisor) combinations (min-max across them).

| sector             | classical         | pq_only           | hybrid_classical_pq   | hybrid_pq_pq      | hybrid_classical_pq_pq   |
|:-------------------|:------------------|:------------------|:----------------------|:------------------|:-------------------------|
| cdn_fronted_web    | 0.579 (0.58-0.58) | 0.405 (0.40-0.42) | 0.279 (0.26-0.30)     | 0.246 (0.23-0.27) | 0.182 (0.16-0.21)        |
| india_private_bank | 0.579 (0.58-0.58) | 0.429 (0.41-0.46) | 0.328 (0.29-0.38)     | 0.298 (0.25-0.35) | 0.247 (0.19-0.31)        |
| india_gov_central  | 0.579 (0.58-0.58) | 0.472 (0.41-0.55) | 0.407 (0.30-0.53)     | 0.384 (0.27-0.52) | 0.351 (0.21-0.51)        |
| india_psu_bank     | 0.579 (0.58-0.58) | 0.483 (0.42-0.56) | 0.428 (0.31-0.55)     | 0.407 (0.28-0.55) | 0.378 (0.22-0.54)        |
| india_self_hosted  | 0.579 (0.58-0.58) | 0.504 (0.42-0.57) | 0.462 (0.33-0.57)     | 0.445 (0.29-0.57) | 0.423 (0.24-0.57)        |
| india_gov_state    | 0.579 (0.58-0.58) | 0.508 (0.42-0.58) | 0.469 (0.33-0.57)     | 0.453 (0.30-0.57) | 0.432 (0.25-0.57)        |
