# Diversity / common-mode analysis (severe events: 274, schemes: 135)

Events by level: {'design': 158, 'assumption': 116}; by family x level:
| family       |   assumption |   design |
|:-------------|-------------:|---------:|
| braid        |            3 |        2 |
| code         |           33 |       36 |
| hash         |            1 |        7 |
| isogeny      |            4 |        6 |
| lattice      |           24 |       56 |
| multivariate |           32 |       25 |
| other        |           10 |       13 |
| symmetric    |            9 |       13 |

## 1. Technique x family (distinct schemes hit)
| technique                     |   braid |   code |   hash |   isogeny |   lattice |   multivariate |   other |   symmetric |   families_hit |
|:------------------------------|--------:|-------:|-------:|----------:|----------:|---------------:|--------:|------------:|---------------:|
| generic-bound-cap             |       1 |      3 |      0 |         0 |        13 |              4 |       1 |           1 |              6 |
| parameter-estimate-refinement |       0 |      2 |      1 |         1 |         1 |              1 |       0 |           1 |              6 |
| missing-validation            |       0 |      1 |      2 |         1 |         2 |              1 |       0 |           0 |              5 |
| signature-leakage-learning    |       0 |      4 |      0 |         0 |        12 |              1 |       1 |           0 |              4 |
| proof-soundness-forgery       |       0 |      1 |      0 |         2 |         0 |              1 |       0 |           3 |              4 |
| multi-target-attack           |       0 |      1 |      1 |         0 |         0 |              0 |       1 |           4 |              4 |
| algebraic-groebner-xl         |       0 |      1 |      0 |         0 |         0 |              3 |       2 |           2 |              4 |
| meet-in-the-middle            |       0 |      0 |      1 |         0 |         2 |              1 |       0 |           0 |              3 |
| trivial-trapdoor              |       0 |      0 |      0 |         0 |         2 |              2 |       4 |           0 |              3 |
| structural-key-recovery       |       0 |     10 |      0 |         0 |         2 |              6 |       0 |           0 |              3 |
| other                         |       1 |      0 |      0 |         1 |         2 |              0 |       0 |           0 |              3 |
| cca-transform-flaw            |       0 |      3 |      0 |         0 |         3 |              1 |       0 |           0 |              3 |
| lattice-reduction             |       0 |      0 |      0 |         0 |         4 |              1 |       2 |           0 |              3 |
| key-mismatch-oracle           |       0 |      1 |      0 |         0 |         6 |              0 |       0 |           0 |              2 |
| decryption-failure-reaction   |       0 |      7 |      0 |         0 |         3 |              0 |       0 |           0 |              2 |
| subfield-subring-structure    |       0 |      0 |      0 |         0 |         4 |              2 |       0 |           0 |              2 |
| statistical-distinguisher     |       0 |      0 |      0 |         1 |         0 |              0 |       2 |           0 |              2 |
| isd-decoding                  |       0 |     10 |      0 |         0 |         0 |              0 |       0 |           1 |              2 |
| quantum-algorithm             |       0 |      0 |      0 |         0 |         1 |              0 |       1 |           0 |              2 |
| hash-construction-flaw        |       0 |      1 |      1 |         0 |         0 |              0 |       0 |           0 |              2 |
| braid-conjugacy-cloaking      |       1 |      0 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| dual-attack                   |       0 |      0 |      0 |         0 |         2 |              0 |       0 |           0 |              1 |
| equivalence-problem-solver    |       0 |      1 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| minrank                       |       0 |      0 |      0 |         0 |         0 |              5 |       0 |           0 |              1 |
| drbg-randomness               |       0 |      1 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| rank-decoding                 |       0 |      6 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| protocol-binding-flaw         |       0 |      0 |      0 |         0 |         2 |              0 |       0 |           0 |              1 |
| symmetric-primitive-structure |       0 |      0 |      0 |         0 |         0 |              0 |       1 |           0 |              1 |
| torsion-point-isogeny         |       0 |      0 |      0 |         1 |         0 |              0 |       0 |           0 |              1 |
| uov-oil-space                 |       0 |      0 |      0 |         0 |         0 |              5 |       0 |           0 |              1 |
| weak-key-class                |       0 |      0 |      0 |         0 |         0 |              0 |       1 |           0 |              1 |

Share of severe events whose technique is family-agnostic, by family:
| family       |   technique_family_agnostic |
|:-------------|----------------------------:|
| braid        |                        0.2  |
| code         |                        0.43 |
| hash         |                        1    |
| isogeny      |                        0.6  |
| lattice      |                        0.95 |
| multivariate |                        0.61 |
| other        |                        0.96 |
| symmetric    |                        0.95 |

Techniques that broke schemes in >= 2 families: 20 of 31: algebraic-groebner-xl, cca-transform-flaw, decryption-failure-reaction, generic-bound-cap, hash-construction-flaw, isd-decoding, key-mismatch-oracle, lattice-reduction, meet-in-the-middle, missing-validation, multi-target-attack, other, parameter-estimate-refinement, proof-soundness-forgery, quantum-algorithm, signature-leakage-learning, statistical-distinguisher, structural-key-recovery, subfield-subring-structure, trivial-trapdoor

## 2. Pairwise family co-failure via shared techniques
| family A     | family B     |   schemes broken A |   schemes broken B |   shared techniques | which                                                        |   P(B's technique also hit A) |   P(A's technique also hit B) |
|:-------------|:-------------|-------------------:|-------------------:|--------------------:|:-------------------------------------------------------------|------------------------------:|------------------------------:|
| braid        | code         |                  1 |                 39 |                   1 | generic-bound-cap                                            |                          0.07 |                          0.2  |
| braid        | hash         |                  1 |                  4 |                   0 |                                                              |                          0    |                          0    |
| braid        | isogeny      |                  1 |                  5 |                   1 | other                                                        |                          0.1  |                          0.2  |
| braid        | lattice      |                  1 |                 45 |                   2 | generic-bound-cap, other                                     |                          0.25 |                          0.4  |
| braid        | multivariate |                  1 |                 24 |                   1 | generic-bound-cap                                            |                          0.07 |                          0.2  |
| braid        | other        |                  1 |                  9 |                   1 | generic-bound-cap                                            |                          0.04 |                          0.2  |
| braid        | symmetric    |                  1 |                  8 |                   1 | generic-bound-cap                                            |                          0.05 |                          0.2  |
| code         | hash         |                 39 |                  4 |                   4 | hash-construction-flaw, missing-validation, multi-target-att |                          0.88 |                          0.09 |
| code         | isogeny      |                 39 |                  5 |                   3 | missing-validation, parameter-estimate-refinement, proof-sou |                          0.5  |                          0.06 |
| code         | lattice      |                 39 |                 45 |                   8 | cca-transform-flaw, decryption-failure-reaction, generic-bou |                          0.69 |                          0.55 |
| code         | multivariate |                 39 |                 24 |                   8 | algebraic-groebner-xl, cca-transform-flaw, generic-bound-cap |                          0.46 |                          0.46 |
| code         | other        |                 39 |                  9 |                   4 | algebraic-groebner-xl, generic-bound-cap, multi-target-attac |                          0.26 |                          0.19 |
| code         | symmetric    |                 39 |                  8 |                   6 | algebraic-groebner-xl, generic-bound-cap, isd-decoding, mult |                          1    |                          0.35 |
| hash         | isogeny      |                  4 |                  5 |                   2 | missing-validation, parameter-estimate-refinement            |                          0.2  |                          0.38 |
| hash         | lattice      |                  4 |                 45 |                   3 | meet-in-the-middle, missing-validation, parameter-estimate-r |                          0.06 |                          0.5  |
| hash         | multivariate |                  4 |                 24 |                   3 | meet-in-the-middle, missing-validation, parameter-estimate-r |                          0.05 |                          0.5  |
| hash         | other        |                  4 |                  9 |                   1 | multi-target-attack                                          |                          0.04 |                          0.12 |
| hash         | symmetric    |                  4 |                  8 |                   2 | multi-target-attack, parameter-estimate-refinement           |                          0.32 |                          0.25 |
| isogeny      | lattice      |                  5 |                 45 |                   3 | missing-validation, other, parameter-estimate-refinement     |                          0.06 |                          0.3  |
| isogeny      | multivariate |                  5 |                 24 |                   3 | missing-validation, parameter-estimate-refinement, proof-sou |                          0.05 |                          0.5  |
| isogeny      | other        |                  5 |                  9 |                   1 | statistical-distinguisher                                    |                          0.09 |                          0.1  |
| isogeny      | symmetric    |                  5 |                  8 |                   2 | parameter-estimate-refinement, proof-soundness-forgery       |                          0.27 |                          0.4  |
| lattice      | multivariate |                 45 |                 24 |                  10 | cca-transform-flaw, generic-bound-cap, lattice-reduction, me |                          0.54 |                          0.75 |
| lattice      | other        |                 45 |                  9 |                   5 | generic-bound-cap, lattice-reduction, quantum-algorithm, sig |                          0.7  |                          0.55 |
| lattice      | symmetric    |                 45 |                  8 |                   2 | generic-bound-cap, parameter-estimate-refinement             |                          0.09 |                          0.24 |
| multivariate | other        |                 24 |                  9 |                   5 | algebraic-groebner-xl, generic-bound-cap, lattice-reduction, |                          0.74 |                          0.26 |
| multivariate | symmetric    |                 24 |                  8 |                   4 | algebraic-groebner-xl, generic-bound-cap, parameter-estimate |                          0.68 |                          0.18 |
| other        | symmetric    |                  9 |                  8 |                   3 | algebraic-groebner-xl, generic-bound-cap, multi-target-attac |                          0.68 |                          0.17 |

## 3. Attacker clustering
Distinct attacker groups: 156; schemes broken: 247 scheme-attacker pairs; effective number of independent attackers (1/sum p_i^2) = 45.2. Top groups:
| attacker_group     |   scheme_id |
|:-------------------|------------:|
| Xiong2026          |          22 |
| Saarinen2026       |          19 |
| Feussner2026       |          14 |
| Beullens2018       |           5 |
| Louiso2026         |           4 |
| WangY2026          |           4 |
| Saarinen2023       |           4 |
| MechCrypto2026     |           4 |
| Briaud2023         |           3 |
| WangT2026          |           3 |
| Baena2021          |           2 |
| AlperinSheriff2018 |           2 |

Cluster-robust (attacker-group bootstrap) 78-day rate ratios:

- NGCC/NIST-PQC: point 5.46, 95% CI [1.95, 13.09] (scheme-level CI in rate_ratios_78d.md)
- NGCC/NIST-ADDSIG: point 2.43, 95% CI [0.67, 6.55] (scheme-level CI in rate_ratios_78d.md)

## 4. Technique diffusion: first use per family (days after first appearance in the ledger)
| technique                     | families in order of first hit (lag)                                                                   |
|:------------------------------|:-------------------------------------------------------------------------------------------------------|
| algebraic-groebner-xl         | other (0 d), multivariate (2 d), code (499 d), symmetric (2030 d)                                      |
| cca-transform-flaw            | multivariate (0 d), lattice (497 d), code (797 d)                                                      |
| decryption-failure-reaction   | code (0 d), lattice (9 d)                                                                              |
| generic-bound-cap             | code (0 d), braid (30 d), lattice (1143 d), multivariate (2033 d), symmetric (3203 d), other (3207 d)  |
| hash-construction-flaw        | hash (0 d), code (2055 d)                                                                              |
| isd-decoding                  | code (0 d), symmetric (2045 d)                                                                         |
| key-mismatch-oracle           | lattice (0 d), code (517 d)                                                                            |
| lattice-reduction             | multivariate (0 d), other (3 d), lattice (14 d)                                                        |
| meet-in-the-middle            | multivariate (0 d), lattice (1900 d), hash (2041 d)                                                    |
| missing-validation            | code (0 d), multivariate (6 d), lattice (1160 d), hash (1161 d), isogeny (1166 d)                      |
| multi-target-attack           | symmetric (0 d), hash (799 d), other (1904 d), code (2857 d)                                           |
| other                         | braid (0 d), lattice (437 d), isogeny (3091 d)                                                         |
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
| lattice+code         |                              24 |    33 | 0.21 [0.08, 0.38] | 0.21 [0.09, 0.33] | 0.69 / 0.55                  |
| lattice+multivariate |                              24 |    32 | 0.67 [0.50, 0.83] | 0.22 [0.09, 0.38] | 0.75 / 0.54                  |
| lattice+hash         |                              24 |     1 | 0.08 [0.00, 0.21] | 1.00 [1.00, 1.00] | 0.06 / 0.50                  |
| lattice+isogeny      |                              24 |     4 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.06 / 0.30                  |
| lattice+symmetric    |                              24 |     9 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.24 / 0.09                  |
| code+multivariate    |                              33 |    32 | 0.03 [0.00, 0.11] | 0.12 [0.03, 0.25] | 0.46 / 0.46                  |
| code+hash            |                              33 |     1 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.09 / 0.88                  |
| code+symmetric       |                              33 |     9 | 0.42 [0.27, 0.58] | 1.00 [1.00, 1.00] | 0.35 / 1.00                  |

- sensitivity, FuLeeca excluded: rho(lattice->code) = 0.21 [0.04, 0.38] (n=24)
- sensitivity, FuLeeca excluded: rho(code->lattice) = 0.21 [0.09, 0.36] (n=33)
- lattice & code shared assumption-level techniques: decryption-failure-reaction
- lattice & multivariate shared assumption-level techniques: lattice-reduction, meet-in-the-middle, subfield-subring-structure
- lattice & hash shared assumption-level techniques: meet-in-the-middle
- lattice & symmetric shared assumption-level techniques: none
