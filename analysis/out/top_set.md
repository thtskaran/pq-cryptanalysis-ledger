# Fate of the largest parameter set in strong breaks (pre-registration 04)

Two coding passes, 92 units. Agreement on `top` (falls / survives / unknown): 0.91, Cohen's kappa 0.85. Agreement on `levels`: 0.98 (kappa 0.88).

| pass A   |   falls |   survives |   unknown |
|:---------|--------:|-----------:|----------:|
| falls    |      50 |          1 |         4 |
| survives |       0 |         23 |         0 |
| unknown  |       1 |          2 |        11 |

Codes used: adjudicated codes (final.csv). Units: 92; with more than one security level: 84; single level: 8; levels unknown: 0.

Among the 84 multi-level candidates the highest-security set **fell** in 42, **survived** (128 bits or more kept) in 25, and is **unknown** in 17.

- S_upper (not fallen, unknown counted as not fallen): **0.50**, exact 95% [0.39, 0.61]; one-sided 99% upper limit 0.63 (exact), 0.64 (attacker-cluster bootstrap).
- S_lower (survived outright): **0.30**, exact 95% [0.20, 0.41]; one-sided 99% lower limit 0.19 (exact), 0.16 (bootstrap).

**Pre-registered verdict: INCONCLUSIVE** (yes needs the 99% upper limit of S_upper below 0.5; no needs the 99% lower limit of S_lower above 0.5).

## Secondary: by process, family, class and credit (multi-level candidates)

| group | candidates | falls | survives | unknown | S_lower | S_upper |
|---|---:|---:|---:|---:|---:|---:|
| NIST-PQC | 25 | 15 | 6 | 4 | 0.24 | 0.40 |
| KpqC | 8 | 4 | 2 | 2 | 0.25 | 0.50 |
| NIST-ADDSIG | 17 | 8 | 7 | 2 | 0.41 | 0.53 |
| NGCC | 34 | 15 | 10 | 9 | 0.29 | 0.56 |
| family: lattice-structured | 13 | 6 | 3 | 4 | 0.23 | 0.54 |
| family: lattice-unstructured | 6 | 3 | 0 | 3 | 0.00 | 0.50 |
| family: code | 29 | 12 | 10 | 7 | 0.34 | 0.59 |
| family: multivariate | 17 | 10 | 7 | 0 | 0.41 | 0.41 |
| family: symmetric | 5 | 2 | 3 | 0 | 0.60 | 0.60 |
| family: isogeny | 4 | 4 | 0 | 0 | 0.00 | 0.00 |
| family: hash | 2 | 0 | 1 | 1 | 0.50 | 1.00 |
| family: other | 7 | 4 | 1 | 2 | 0.14 | 0.43 |
| first strong event: practical break | 36 | 27 | 2 | 7 | 0.06 | 0.25 |
| first strong event: costed below 2^128 | 48 | 15 | 23 | 10 | 0.48 | 0.69 |
| first strong event AI-credited | 27 | 13 | 8 | 6 | 0.30 | 0.52 |
| first strong event human-credited | 57 | 29 | 17 | 11 | 0.30 | 0.49 |
| conditional = no | 38 | 23 | 11 | 4 | 0.29 | 0.39 |
| conditional (data, model, spec-only or both) | 46 | 19 | 14 | 13 | 0.30 | 0.59 |

Single-level submissions: 8 (addsig-enhanced-pqsigrm, addsig-xifrat1-sign.i, nist1-compact-lwe, nist1-emblem, nist1-guess-again, nist1-hila5, nist1-himq3, nist1-racoss); no larger set existed to choose.

Complement: 40 candidates had a severe event inside observation but no strong one (category-drops and theoretical breaks at or above 2^128, or of unknown cost): there the lowest set keeps what is known, and a larger set was not needed.

Post-attack cost of the highest set where it survived and a source states one (21 candidates): median 2^215, range 2^128 to 2^568; within 2^128 to 2^136: 5.

