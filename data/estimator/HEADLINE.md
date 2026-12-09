# Estimator-history: headline table (min over attacks, per commit)

| cost model                | param set   | first point (2017, legacy API)   | 2018 value         | 2026 value         |   bits lost 2018→2026 |
|:--------------------------|:------------|:---------------------------------|:-------------------|:-------------------|----------------------:|
| ADPS16 classical core-SVP | Kyber512    | 142.7 (2017-07-07)               | 118.8 (2018-01-18) | 115.5 (2026-11-27) |                   3.3 |
| ADPS16 classical core-SVP | Kyber768    | 217.3 (2017-07-07)               | 181.9 (2018-01-18) | 174.3 (2026-11-20) |                   7.6 |
| ADPS16 classical core-SVP | Kyber1024   | 302.5 (2017-07-07)               | 255.2 (2018-01-18) | 241.8 (2026-11-20) |                  13.5 |
| ADPS16 classical core-SVP | Dilithium2  | 141.3 (2017-07-07)               | 124.1 (2018-01-18) | 122.6 (2026-11-20) |                   1.5 |
| ADPS16 classical core-SVP | Dilithium3  | 203.5 (2017-07-07)               | 182.2 (2018-01-18) | 180.2 (2026-11-20) |                   2   |
| ADPS16 classical core-SVP | Dilithium5  | 279.1 (2017-07-07)               | 252.0 (2018-01-18) | 245.1 (2026-11-20) |                   6.9 |
| ADPS16 quantum core-SVP   | Kyber512    | 130.0 (2017-07-07)               | 107.9 (2018-01-18) | 106.0 (2026-11-27) |                   1.9 |
| ADPS16 quantum core-SVP   | Kyber768    | 201.9 (2017-07-07)               | 165.1 (2018-01-18) | 160.0 (2026-11-20) |                   5.1 |
| ADPS16 quantum core-SVP   | Kyber1024   | 278.2 (2017-07-07)               | 231.6 (2018-01-18) | 221.4 (2026-11-20) |                  10.2 |
| ADPS16 quantum core-SVP   | Dilithium2  | 130.4 (2017-07-07)               | 112.6 (2018-01-18) | 111.6 (2026-11-20) |                   1.1 |
| ADPS16 quantum core-SVP   | Dilithium3  | 189.5 (2017-07-07)               | 165.4 (2018-01-18) | 164.2 (2026-11-20) |                   1.2 |
| ADPS16 quantum core-SVP   | Dilithium5  | 255.2 (2017-07-07)               | 228.7 (2018-01-18) | 223.7 (2026-11-20) |                   5   |
| MATZOV (gate count)       | Kyber512    | 140.3 (2022-04-29)               | 140.3 (2022-04-29) | 139.7 (2026-11-27) |                   0.7 |
| MATZOV (gate count)       | Kyber768    | 201.0 (2022-04-29)               | 201.0 (2022-04-29) | 196.4 (2026-11-20) |                   4.6 |
| MATZOV (gate count)       | Kyber1024   | 270.8 (2022-04-29)               | 270.8 (2022-04-29) | 261.9 (2026-11-20) |                   8.8 |
| MATZOV (gate count)       | Dilithium2  | 148.1 (2022-04-29)               | 148.1 (2022-04-29) | 148.0 (2026-11-20) |                   0.1 |
| MATZOV (gate count)       | Dilithium3  | 203.8 (2022-04-29)               | 203.8 (2022-04-29) | 203.8 (2026-11-20) |                   0   |
| MATZOV (gate count)       | Dilithium5  | 271.0 (2022-04-29)               | 271.0 (2022-04-29) | 267.0 (2026-11-20) |                   4   |

The 2017-07 lwe-estimator point uses a different uSVP success condition (pre-2018 API) and is not comparable; deltas use 2018 as the baseline. The step in 2024-02 is the lattice-estimator's dual_hybrid / bdd refinements for the ADPS16 core-SVP metric. 142 of 7,051 runs failed (34+78 early lattice-estimator commits with API churn, 30 pre-2018 lwe-estimator); see README.
