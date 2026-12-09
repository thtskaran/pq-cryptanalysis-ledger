# Diversity / common-mode analysis (severe events: 263, schemes: 126)

Events by level: {'design': 152, 'assumption': 111}; by family x level:
| family       |   assumption |   design |
|:-------------|-------------:|---------:|
| braid        |            3 |        2 |
| code         |           30 |       36 |
| hash         |            1 |        6 |
| isogeny      |            4 |        5 |
| lattice      |           22 |       53 |
| multivariate |           32 |       25 |
| other        |           10 |       13 |
| symmetric    |            9 |       12 |

## 1. Technique x family (distinct schemes hit)
| technique                     |   braid |   code |   hash |   isogeny |   lattice |   multivariate |   other |   symmetric |   families_hit |
|:------------------------------|--------:|-------:|-------:|----------:|----------:|---------------:|--------:|------------:|---------------:|
| generic-bound-cap             |       1 |      3 |      0 |         0 |        10 |              4 |       1 |           1 |              6 |
| parameter-estimate-refinement |       0 |      2 |      1 |         1 |         1 |              1 |       0 |           1 |              6 |
| missing-validation            |       0 |      1 |      1 |         1 |         2 |              1 |       0 |           0 |              5 |
| signature-leakage-learning    |       0 |      4 |      0 |         0 |        12 |              1 |       1 |           0 |              4 |
| proof-soundness-forgery       |       0 |      1 |      0 |         2 |         0 |              1 |       0 |           3 |              4 |
| multi-target-attack           |       0 |      1 |      1 |         0 |         0 |              0 |       1 |           3 |              4 |
| algebraic-groebner-xl         |       0 |      1 |      0 |         0 |         0 |              3 |       2 |           2 |              4 |
| meet-in-the-middle            |       0 |      0 |      1 |         0 |         2 |              1 |       0 |           0 |              3 |
| lattice-reduction             |       0 |      0 |      0 |         0 |         3 |              1 |       2 |           0 |              3 |
| structural-key-recovery       |       0 |     10 |      0 |         0 |         2 |              6 |       0 |           0 |              3 |
| trivial-trapdoor              |       0 |      0 |      0 |         0 |         2 |              2 |       4 |           0 |              3 |
| cca-transform-flaw            |       0 |      3 |      0 |         0 |         3 |              1 |       0 |           0 |              3 |
| isd-decoding                  |       0 |     10 |      0 |         0 |         0 |              0 |       0 |           1 |              2 |
| key-mismatch-oracle           |       0 |      1 |      0 |         0 |         6 |              0 |       0 |           0 |              2 |
| decryption-failure-reaction   |       0 |      7 |      0 |         0 |         3 |              0 |       0 |           0 |              2 |
| subfield-subring-structure    |       0 |      0 |      0 |         0 |         4 |              2 |       0 |           0 |              2 |
| statistical-distinguisher     |       0 |      0 |      0 |         1 |         0 |              0 |       2 |           0 |              2 |
| other                         |       1 |      0 |      0 |         0 |         2 |              0 |       0 |           0 |              2 |
| quantum-algorithm             |       0 |      0 |      0 |         0 |         1 |              0 |       1 |           0 |              2 |
| hash-construction-flaw        |       0 |      1 |      1 |         0 |         0 |              0 |       0 |           0 |              2 |
| braid-conjugacy-cloaking      |       1 |      0 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| dual-attack                   |       0 |      0 |      0 |         0 |         1 |              0 |       0 |           0 |              1 |
| equivalence-problem-solver    |       0 |      1 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| minrank                       |       0 |      0 |      0 |         0 |         0 |              5 |       0 |           0 |              1 |
| drbg-randomness               |       0 |      1 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| rank-decoding                 |       0 |      4 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| protocol-binding-flaw         |       0 |      0 |      0 |         0 |         2 |              0 |       0 |           0 |              1 |
| symmetric-primitive-structure |       0 |      0 |      0 |         0 |         0 |              0 |       1 |           0 |              1 |
| torsion-point-isogeny         |       0 |      0 |      0 |         1 |         0 |              0 |       0 |           0 |              1 |
| uov-oil-space                 |       0 |      0 |      0 |         0 |         0 |              5 |       0 |           0 |              1 |
| weak-key-class                |       0 |      0 |      0 |         0 |         0 |              0 |       1 |           0 |              1 |

Share of severe events whose technique is family-agnostic, by family:
| family       |   technique_family_agnostic |
|:-------------|----------------------------:|
| braid        |                        0.2  |
| code         |                        0.45 |
| hash         |                        1    |
| isogeny      |                        0.67 |
| lattice      |                        0.95 |
| multivariate |                        0.61 |
| other        |                        0.96 |
| symmetric    |                        0.95 |

Techniques that broke schemes in >= 2 families: 20 of 31: algebraic-groebner-xl, cca-transform-flaw, decryption-failure-reaction, generic-bound-cap, hash-construction-flaw, isd-decoding, key-mismatch-oracle, lattice-reduction, meet-in-the-middle, missing-validation, multi-target-attack, other, parameter-estimate-refinement, proof-soundness-forgery, quantum-algorithm, signature-leakage-learning, statistical-distinguisher, structural-key-recovery, subfield-subring-structure, trivial-trapdoor

## 2. Pairwise family co-failure via shared techniques
| family A     | family B     |   schemes broken A |   schemes broken B |   shared techniques | which                                                        |   P(B's technique also hit A) |   P(A's technique also hit B) |
|:-------------|:-------------|-------------------:|-------------------:|--------------------:|:-------------------------------------------------------------|------------------------------:|------------------------------:|
| braid        | code         |                  1 |                 38 |                   1 | generic-bound-cap                                            |                          0.08 |                          0.2  |
| braid        | hash         |                  1 |                  3 |                   0 |                                                              |                          0    |                          0    |
| braid        | isogeny      |                  1 |                  4 |                   0 |                                                              |                          0    |                          0    |
| braid        | lattice      |                  1 |                 40 |                   2 | generic-bound-cap, other                                     |                          0.23 |                          0.4  |
| braid        | multivariate |                  1 |                 24 |                   1 | generic-bound-cap                                            |                          0.07 |                          0.2  |
| braid        | other        |                  1 |                  9 |                   1 | generic-bound-cap                                            |                          0.04 |                          0.2  |
| braid        | symmetric    |                  1 |                  7 |                   1 | generic-bound-cap                                            |                          0.05 |                          0.2  |
| code         | hash         |                 38 |                  3 |                   4 | hash-construction-flaw, missing-validation, multi-target-att |                          0.86 |                          0.09 |
| code         | isogeny      |                 38 |                  4 |                   3 | missing-validation, parameter-estimate-refinement, proof-sou |                          0.56 |                          0.06 |
| code         | lattice      |                 38 |                 40 |                   8 | cca-transform-flaw, decryption-failure-reaction, generic-bou |                          0.69 |                          0.58 |
| code         | multivariate |                 38 |                 24 |                   8 | algebraic-groebner-xl, cca-transform-flaw, generic-bound-cap |                          0.46 |                          0.48 |
| code         | other        |                 38 |                  9 |                   4 | algebraic-groebner-xl, generic-bound-cap, multi-target-attac |                          0.26 |                          0.2  |
| code         | symmetric    |                 38 |                  7 |                   6 | algebraic-groebner-xl, generic-bound-cap, isd-decoding, mult |                          1    |                          0.36 |
| hash         | isogeny      |                  3 |                  4 |                   2 | missing-validation, parameter-estimate-refinement            |                          0.22 |                          0.29 |
| hash         | lattice      |                  3 |                 40 |                   3 | meet-in-the-middle, missing-validation, parameter-estimate-r |                          0.07 |                          0.43 |
| hash         | multivariate |                  3 |                 24 |                   3 | meet-in-the-middle, missing-validation, parameter-estimate-r |                          0.05 |                          0.43 |
| hash         | other        |                  3 |                  9 |                   1 | multi-target-attack                                          |                          0.04 |                          0.14 |
| hash         | symmetric    |                  3 |                  7 |                   2 | multi-target-attack, parameter-estimate-refinement           |                          0.29 |                          0.29 |
| isogeny      | lattice      |                  4 |                 40 |                   2 | missing-validation, parameter-estimate-refinement            |                          0.04 |                          0.22 |
| isogeny      | multivariate |                  4 |                 24 |                   3 | missing-validation, parameter-estimate-refinement, proof-sou |                          0.05 |                          0.56 |
| isogeny      | other        |                  4 |                  9 |                   1 | statistical-distinguisher                                    |                          0.09 |                          0.11 |
| isogeny      | symmetric    |                  4 |                  7 |                   2 | parameter-estimate-refinement, proof-soundness-forgery       |                          0.29 |                          0.44 |
| lattice      | multivariate |                 40 |                 24 |                  10 | cca-transform-flaw, generic-bound-cap, lattice-reduction, me |                          0.54 |                          0.75 |
| lattice      | other        |                 40 |                  9 |                   5 | generic-bound-cap, lattice-reduction, quantum-algorithm, sig |                          0.7  |                          0.53 |
| lattice      | symmetric    |                 40 |                  7 |                   2 | generic-bound-cap, parameter-estimate-refinement             |                          0.1  |                          0.21 |
| multivariate | other        |                 24 |                  9 |                   5 | algebraic-groebner-xl, generic-bound-cap, lattice-reduction, |                          0.74 |                          0.26 |
| multivariate | symmetric    |                 24 |                  7 |                   4 | algebraic-groebner-xl, generic-bound-cap, parameter-estimate |                          0.71 |                          0.18 |
| other        | symmetric    |                  9 |                  7 |                   3 | algebraic-groebner-xl, generic-bound-cap, multi-target-attac |                          0.67 |                          0.17 |

## 3. Attacker clustering
Distinct attacker groups: 151; schemes broken: 236 scheme-attacker pairs; effective number of independent attackers (1/sum p_i^2) = 42.2. Top groups:
| attacker_group   |   scheme_id |
|:-----------------|------------:|
| Xiong2026        |          22 |
| Saarinen2026     |          19 |
| Feussner2026     |          14 |
| Beullens2018     |           5 |
| Saarinen2023     |           4 |
| MechCrypto2026   |           4 |
| WangY2026        |           4 |
| Briaud2023       |           3 |
| LeeJ2023         |           2 |
| Gaborit2017      |           2 |
| Ding2019         |           2 |
| Beullens2024     |           2 |

Cluster-robust (attacker-group bootstrap) 78-day rate ratios:

- NGCC/NIST-PQC: point 5.01, 95% CI [1.38, 12.65] (scheme-level CI in rate_ratios_78d.md)
- NGCC/NIST-ADDSIG: point 2.24, 95% CI [0.60, 5.84] (scheme-level CI in rate_ratios_78d.md)

## 4. Technique diffusion: first use per family (days after first appearance in the ledger)
| technique                     | families in order of first hit (lag)                                                                   |
|:------------------------------|:-------------------------------------------------------------------------------------------------------|
| algebraic-groebner-xl         | other (0 d), multivariate (2 d), code (499 d), symmetric (2030 d)                                      |
| cca-transform-flaw            | multivariate (0 d), lattice (497 d), code (797 d)                                                      |
| decryption-failure-reaction   | code (0 d), lattice (9 d)                                                                              |
| generic-bound-cap             | code (0 d), braid (30 d), multivariate (2033 d), lattice (3194 d), symmetric (3203 d), other (3207 d)  |
| hash-construction-flaw        | hash (0 d), code (2055 d)                                                                              |
| isd-decoding                  | code (0 d), symmetric (2045 d)                                                                         |
| key-mismatch-oracle           | lattice (0 d), code (517 d)                                                                            |
| lattice-reduction             | multivariate (0 d), other (3 d), lattice (14 d)                                                        |
| meet-in-the-middle            | multivariate (0 d), lattice (1900 d), hash (2041 d)                                                    |
| missing-validation            | code (0 d), multivariate (6 d), lattice (1160 d), hash (1161 d), isogeny (1166 d)                      |
| multi-target-attack           | symmetric (0 d), hash (799 d), other (1904 d), code (2857 d)                                           |
| other                         | braid (0 d), lattice (437 d)                                                                           |
| parameter-estimate-refinement | lattice (0 d), multivariate (62 d), code (1545 d), isogeny (1545 d), symmetric (1969 d), hash (3085 d) |
| proof-soundness-forgery       | multivariate (0 d), code (2002 d), symmetric (2608 d), isogeny (2609 d)                                |
| quantum-algorithm             | other (0 d), lattice (268 d)                                                                           |
| signature-leakage-learning    | lattice (0 d), code (1940 d), other (1940 d), multivariate (3100 d)                                    |
| statistical-distinguisher     | other (0 d), isogeny (3198 d)                                                                          |
| structural-key-recovery       | code (0 d), multivariate (292 d), lattice (3187 d)                                                     |
| subfield-subring-structure    | lattice (0 d), multivariate (586 d)                                                                    |
| trivial-trapdoor              | other (0 d), multivariate (8 d), lattice (3198 d)                                                      |

## 5. Empirical common-mode parameter for hybrid pairings
rho(A->B) = share of A's ASSUMPTION-LEVEL severe events whose technique has also broken a scheme in B at the assumption level (bootstrap 95% CI over events). Design-level events (proof gaps, missing checks, undersized parameters, leaky signing) are scheme-specific and excluded; the last column repeats the statistic over all events for comparison. Use the larger direction as a conservative rho in the Monte Carlo.
| pairing              |   n_A (assumption-level events) |   n_B | rho(A->B)         | rho(B->A)         | all-events rho A->B / B->A   |
|:---------------------|--------------------------------:|------:|:------------------|:------------------|:-----------------------------|
| lattice+code         |                              22 |    30 | 0.23 [0.05, 0.41] | 0.23 [0.10, 0.38] | 0.69 / 0.58                  |
| lattice+multivariate |                              22 |    32 | 0.68 [0.50, 0.86] | 0.22 [0.09, 0.38] | 0.75 / 0.54                  |
| lattice+hash         |                              22 |     1 | 0.09 [0.00, 0.23] | 1.00 [1.00, 1.00] | 0.07 / 0.43                  |
| lattice+isogeny      |                              22 |     4 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.04 / 0.22                  |
| lattice+symmetric    |                              22 |     9 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.21 / 0.10                  |
| code+multivariate    |                              30 |    32 | 0.03 [0.00, 0.10] | 0.12 [0.03, 0.25] | 0.48 / 0.46                  |
| code+hash            |                              30 |     1 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.09 / 0.86                  |
| code+symmetric       |                              30 |     9 | 0.47 [0.30, 0.63] | 1.00 [1.00, 1.00] | 0.36 / 1.00                  |

- sensitivity, FuLeeca excluded: rho(lattice->code) = 0.23 [0.05, 0.41] (n=22)
- sensitivity, FuLeeca excluded: rho(code->lattice) = 0.23 [0.10, 0.40] (n=30)
- lattice & code shared assumption-level techniques: decryption-failure-reaction
- lattice & multivariate shared assumption-level techniques: lattice-reduction, meet-in-the-middle, subfield-subring-structure
- lattice & hash shared assumption-level techniques: meet-in-the-middle
- lattice & symmetric shared assumption-level techniques: none
