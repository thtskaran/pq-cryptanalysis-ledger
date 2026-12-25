# Family contrast standardised for assumption novelty (v2.2)

One-year risk of a first event, focal family minus structured lattice, in pre-NGCC KEM/signature candidates. *Standardised* evaluates every family at the same mix of novel and established assumptions (the observed mix). Intervals are percentile intervals from a cluster bootstrap (5,000 replicates; whole attacker groups, or whole sources, of each scheme's first event). *Bonferroni* adjusts for the 6 endpoint-by-family contrasts.

Population: 83 candidates (87 before dropping those with no coded novelty); observed mix 0.687 established, 0.313 novel.

Schemes per cell (established / novel): code 24 / 6; multivariate 8 / 14; lattice-structured 25 / 6.

## Table S1. One-year contrasts against structured lattices

| endpoint | family | unstandardised (KM) | standardised (KM) | 95% CI, attacker clusters | 95% CI, source clusters | standardised (AJ) | 95% CI, attacker | 95% CI, source | positive in all four Bonferroni intervals |
|---|---|---:|---:|---|---|---:|---|---|---|
| severe | code | +0.241 | +0.325 | [+0.091, +0.538] | [+0.101, +0.538] | +0.326 | [+0.094, +0.538] | [+0.103, +0.539] | yes |
| severe | multivariate | +0.331 | +0.235 | [-0.117, +0.556] | [-0.059, +0.552] | +0.237 | [-0.115, +0.557] | [-0.056, +0.553] | no |
| strong | code | +0.338 | +0.384 | [+0.136, +0.590] | [+0.153, +0.596] | +0.384 | [+0.136, +0.590] | [+0.153, +0.596] | yes |
| strong | multivariate | +0.371 | +0.238 | [-0.039, +0.529] | [-0.018, +0.515] | +0.238 | [-0.039, +0.529] | [-0.018, +0.515] | no |
| practical | code | +0.237 | +0.250 | [+0.011, +0.474] | [+0.007, +0.476] | +0.250 | [+0.011, +0.474] | [+0.007, +0.476] | no |
| practical | multivariate | +0.312 | +0.221 | [-0.039, +0.514] | [-0.032, +0.515] | +0.221 | [-0.039, +0.514] | [-0.032, +0.515] | no |

## Table S2. Bonferroni intervals, where the contrast comes from, and other targets

| endpoint | family | KM, attacker | KM, source | AJ, attacker | AJ, source | share from novel stratum | all-established target [95% CI] | all-novel target [95% CI] | standardised KM with one process left out |
|---|---|---|---|---|---|---:|---|---|---|
| severe | code | [+0.003, +0.604] | [+0.015, +0.595] | [+0.005, +0.604] | [+0.015, +0.595] | 80% | +0.093 [-0.181, +0.369] | +0.833 [+0.500, +1.000] | KpqC +0.335, NIST-ADDSIG +0.407, NIST-PQC +0.209 |
| severe | multivariate | [-0.209, +0.658] | [-0.161, +0.674] | [-0.201, +0.658] | [-0.159, +0.677] | 73% | +0.093 [-0.364, +0.536] | +0.548 [+0.100, +0.882] | KpqC +0.291, NIST-ADDSIG +0.309, NIST-PQC +0.104 |
| strong | code | [+0.052, +0.657] | [+0.041, +0.670] | [+0.052, +0.657] | [+0.041, +0.670] | 54% | +0.255 [-0.002, +0.497] | +0.667 [+0.171, +1.000] | KpqC +0.364, NIST-ADDSIG +0.420, NIST-PQC +0.415 |
| strong | multivariate | [-0.121, +0.622] | [-0.097, +0.633] | [-0.121, +0.622] | [-0.097, +0.633] | 63% | +0.130 [-0.167, +0.513] | +0.476 [-0.026, +0.833] | KpqC +0.261, NIST-ADDSIG +0.286, NIST-PQC +0.276 |
| practical | code | [-0.081, +0.543] | [-0.067, +0.554] | [-0.081, +0.543] | [-0.067, +0.554] | 42% | +0.212 [-0.016, +0.445] | +0.333 [-0.208, +0.833] | KpqC +0.191, NIST-ADDSIG +0.303, NIST-PQC +0.327 |
| practical | multivariate | [-0.116, +0.636] | [-0.129, +0.642] | [-0.116, +0.636] | [-0.129, +0.642] | 47% | +0.170 [-0.136, +0.533] | +0.333 [-0.114, +0.700] | KpqC +0.213, NIST-ADDSIG +0.264, NIST-PQC +0.310 |

Events within one year per cell (established / novel): **severe** code 9 / 6, multivariate 3 / 10, lattice-structured 7 / 1; **strong** code 9 / 5, multivariate 2 / 9, lattice-structured 3 / 1; **practical** code 7 / 3, multivariate 2 / 7, lattice-structured 2 / 1.

## Table S3. Security proofs: the adjustment that cannot be made

Candidates by family and `has_security_proof`:

| group              |   yes |   partial |   no |   unknown |
|:-------------------|------:|----------:|-----:|----------:|
| code               |    11 |        14 |    5 |         0 |
| multivariate       |     3 |         8 |   11 |         0 |
| lattice-structured |    21 |        10 |    0 |         0 |

Structured lattices without a proof: 0. A contrast standardised over proof status needs every family in every proof stratum, so it is not identified in this ledger: whether a security proof lowers the risk of a break cannot be separated from family here.

