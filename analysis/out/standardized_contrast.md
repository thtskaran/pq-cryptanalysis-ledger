# Family contrast standardised for assumption novelty (v2.2)

One-year risk of a first event, focal family minus structured lattice, in pre-NGCC KEM/signature candidates. *Standardised* evaluates every family at the same mix of novel and established assumptions (the observed mix). Intervals are percentile intervals from a cluster bootstrap (5,000 replicates; whole attacker groups, or whole sources, of each scheme's first event). *Bonferroni* adjusts for the 6 endpoint-by-family contrasts.

Population: 83 candidates (87 before dropping those with no coded novelty); observed mix 0.687 established, 0.313 novel.

Schemes per cell (established / novel): code 24 / 6; multivariate 8 / 14; lattice-structured 25 / 6.

## Table S1. One-year contrasts against structured lattices

| endpoint | family | unstandardised (KM) | standardised (KM) | 95% CI, attacker clusters | 95% CI, source clusters | standardised (AJ) | 95% CI, attacker | 95% CI, source | positive in all four Bonferroni intervals |
|---|---|---:|---:|---|---|---:|---|---|---|
| severe | code | +0.273 | +0.352 | [+0.128, +0.568] | [+0.126, +0.556] | +0.354 | [+0.129, +0.569] | [+0.129, +0.558] | yes |
| severe | multivariate | +0.364 | +0.263 | [-0.094, +0.583] | [-0.047, +0.570] | +0.264 | [-0.092, +0.584] | [-0.044, +0.572] | no |
| strong | code | +0.338 | +0.384 | [+0.142, +0.587] | [+0.151, +0.597] | +0.384 | [+0.142, +0.587] | [+0.151, +0.597] | yes |
| strong | multivariate | +0.371 | +0.238 | [-0.037, +0.534] | [-0.018, +0.516] | +0.238 | [-0.037, +0.534] | [-0.018, +0.516] | no |
| practical | code | +0.237 | +0.250 | [+0.012, +0.483] | [+0.008, +0.476] | +0.250 | [+0.012, +0.483] | [+0.008, +0.476] | no |
| practical | multivariate | +0.312 | +0.221 | [-0.038, +0.515] | [-0.029, +0.505] | +0.221 | [-0.038, +0.515] | [-0.029, +0.505] | no |

## Table S2. Bonferroni intervals, where the contrast comes from, and other targets

| endpoint | family | KM, attacker | KM, source | AJ, attacker | AJ, source | share from novel stratum | all-established target [95% CI] | all-novel target [95% CI] | standardised KM with one process left out |
|---|---|---|---|---|---|---:|---|---|---|
| severe | code | [+0.050, +0.642] | [+0.032, +0.613] | [+0.057, +0.642] | [+0.036, +0.614] | 74% | +0.133 [-0.149, +0.396] | +0.833 [+0.500, +1.000] | KpqC +0.376, NIST-ADDSIG +0.407, NIST-PQC +0.278 |
| severe | multivariate | [-0.189, +0.702] | [-0.132, +0.673] | [-0.185, +0.703] | [-0.132, +0.675] | 65% | +0.133 [-0.347, +0.557] | +0.548 [+0.110, +0.882] | KpqC +0.331, NIST-ADDSIG +0.309, NIST-PQC +0.173 |
| strong | code | [+0.049, +0.652] | [+0.061, +0.665] | [+0.049, +0.652] | [+0.061, +0.665] | 54% | +0.255 [+0.015, +0.493] | +0.667 [+0.167, +1.000] | KpqC +0.364, NIST-ADDSIG +0.420, NIST-PQC +0.415 |
| strong | multivariate | [-0.118, +0.619] | [-0.108, +0.643] | [-0.118, +0.619] | [-0.108, +0.643] | 63% | +0.130 [-0.167, +0.491] | +0.476 [-0.001, +0.833] | KpqC +0.261, NIST-ADDSIG +0.286, NIST-PQC +0.276 |
| practical | code | [-0.087, +0.547] | [-0.087, +0.548] | [-0.087, +0.547] | [-0.087, +0.548] | 42% | +0.212 [-0.021, +0.444] | +0.333 [-0.200, +0.857] | KpqC +0.191, NIST-ADDSIG +0.303, NIST-PQC +0.327 |
| practical | multivariate | [-0.117, +0.612] | [-0.116, +0.622] | [-0.117, +0.612] | [-0.116, +0.622] | 47% | +0.170 [-0.131, +0.529] | +0.333 [-0.108, +0.692] | KpqC +0.213, NIST-ADDSIG +0.264, NIST-PQC +0.310 |

Events within one year per cell (established / novel): **severe** code 9 / 6, multivariate 3 / 10, lattice-structured 6 / 1; **strong** code 9 / 5, multivariate 2 / 9, lattice-structured 3 / 1; **practical** code 7 / 3, multivariate 2 / 7, lattice-structured 2 / 1.

## Table S3. Security proofs: the adjustment that cannot be made

Candidates by family and `has_security_proof`:

| group              |   yes |   partial |   no |   unknown |
|:-------------------|------:|----------:|-----:|----------:|
| code               |    11 |        14 |    5 |         0 |
| multivariate       |     3 |         8 |   11 |         0 |
| lattice-structured |    21 |        10 |    0 |         0 |

Structured lattices without a proof: 0. A contrast standardised over proof status needs every family in every proof stratum, so it is not identified in this ledger: whether a security proof lowers the risk of a break cannot be separated from family here.

