# Diversity / common-mode analysis (severe events: 169, schemes: 76)

Events by level: {'assumption': 96, 'design': 73}; by family x level:
| family       |   assumption |   design |
|:-------------|-------------:|---------:|
| braid        |            3 |        2 |
| code         |           19 |       21 |
| hash         |            1 |        4 |
| isogeny      |            4 |        0 |
| lattice      |           18 |       18 |
| multivariate |           32 |       14 |
| other        |            9 |       12 |
| symmetric    |           10 |        2 |

## 1. Technique x family (distinct schemes hit)
| technique                     |   braid |   code |   hash |   isogeny |   lattice |   multivariate |   other |   symmetric |   families_hit |
|:------------------------------|--------:|-------:|-------:|----------:|----------:|---------------:|--------:|------------:|---------------:|
| parameter-estimate-refinement |       0 |      1 |      0 |         1 |         1 |              1 |       0 |           1 |              5 |
| lattice-reduction             |       0 |      1 |      0 |         0 |         2 |              1 |       2 |           0 |              4 |
| algebraic-groebner-xl         |       0 |      1 |      0 |         0 |         0 |              3 |       2 |           2 |              4 |
| meet-in-the-middle            |       0 |      0 |      1 |         0 |         2 |              1 |       0 |           0 |              3 |
| generic-bound-cap             |       1 |      1 |      0 |         0 |         0 |              1 |       0 |           0 |              3 |
| multi-target-attack           |       0 |      0 |      1 |         0 |         0 |              0 |       1 |           1 |              3 |
| cca-transform-flaw            |       0 |      2 |      0 |         0 |         2 |              1 |       0 |           0 |              3 |
| signature-leakage-learning    |       0 |      2 |      0 |         0 |         4 |              0 |       1 |           0 |              3 |
| proof-soundness-forgery       |       0 |      1 |      0 |         0 |         0 |              1 |       0 |           1 |              3 |
| key-mismatch-oracle           |       0 |      1 |      0 |         0 |         5 |              0 |       0 |           0 |              2 |
| decryption-failure-reaction   |       0 |      4 |      0 |         0 |         2 |              0 |       0 |           0 |              2 |
| subfield-subring-structure    |       0 |      0 |      0 |         0 |         2 |              2 |       0 |           0 |              2 |
| trivial-trapdoor              |       0 |      0 |      0 |         0 |         0 |              2 |       4 |           0 |              2 |
| structural-key-recovery       |       0 |      8 |      0 |         0 |         0 |              4 |       0 |           0 |              2 |
| isd-decoding                  |       0 |      3 |      0 |         0 |         0 |              0 |       0 |           1 |              2 |
| quantum-algorithm             |       0 |      0 |      0 |         0 |         1 |              0 |       1 |           0 |              2 |
| other                         |       1 |      0 |      0 |         0 |         2 |              0 |       0 |           0 |              2 |
| missing-validation            |       0 |      1 |      0 |         0 |         0 |              1 |       0 |           0 |              2 |
| braid-conjugacy-cloaking      |       1 |      0 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| equivalence-problem-solver    |       0 |      1 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| hash-construction-flaw        |       0 |      0 |      1 |         0 |         0 |              0 |       0 |           0 |              1 |
| rank-decoding                 |       0 |      3 |      0 |         0 |         0 |              0 |       0 |           0 |              1 |
| minrank                       |       0 |      0 |      0 |         0 |         0 |              5 |       0 |           0 |              1 |
| statistical-distinguisher     |       0 |      0 |      0 |         0 |         0 |              0 |       2 |           0 |              1 |
| torsion-point-isogeny         |       0 |      0 |      0 |         1 |         0 |              0 |       0 |           0 |              1 |
| uov-oil-space                 |       0 |      0 |      0 |         0 |         0 |              4 |       0 |           0 |              1 |
| weak-key-class                |       0 |      0 |      0 |         0 |         0 |              0 |       1 |           0 |              1 |

Share of severe events whose technique is family-agnostic, by family:
| family       |   technique_family_agnostic |
|:-------------|----------------------------:|
| braid        |                        0.2  |
| code         |                        0.4  |
| hash         |                        1    |
| isogeny      |                        0.25 |
| lattice      |                        0.94 |
| multivariate |                        0.67 |
| other        |                        1    |
| symmetric    |                        0.92 |

Techniques that broke schemes in >= 2 families: 18 of 27: algebraic-groebner-xl, cca-transform-flaw, decryption-failure-reaction, generic-bound-cap, isd-decoding, key-mismatch-oracle, lattice-reduction, meet-in-the-middle, missing-validation, multi-target-attack, other, parameter-estimate-refinement, proof-soundness-forgery, quantum-algorithm, signature-leakage-learning, structural-key-recovery, subfield-subring-structure, trivial-trapdoor

## 2. Pairwise family co-failure via shared techniques
| family A     | family B     |   schemes broken A |   schemes broken B |   shared techniques | which                                                        |   P(B's technique also hit A) |   P(A's technique also hit B) |
|:-------------|:-------------|-------------------:|-------------------:|--------------------:|:-------------------------------------------------------------|------------------------------:|------------------------------:|
| braid        | code         |                  1 |                 22 |                   1 | generic-bound-cap                                            |                          0.05 |                          0.2  |
| braid        | hash         |                  1 |                  2 |                   0 |                                                              |                          0    |                          0    |
| braid        | isogeny      |                  1 |                  1 |                   0 |                                                              |                          0    |                          0    |
| braid        | lattice      |                  1 |                 19 |                   1 | other                                                        |                          0.06 |                          0.2  |
| braid        | multivariate |                  1 |                 19 |                   1 | generic-bound-cap                                            |                          0.02 |                          0.2  |
| braid        | other        |                  1 |                  8 |                   0 |                                                              |                          0    |                          0    |
| braid        | symmetric    |                  1 |                  4 |                   0 |                                                              |                          0    |                          0    |
| code         | hash         |                 22 |                  2 |                   0 |                                                              |                          0    |                          0    |
| code         | isogeny      |                 22 |                  1 |                   1 | parameter-estimate-refinement                                |                          0.25 |                          0.02 |
| code         | lattice      |                 22 |                 19 |                   6 | cca-transform-flaw, decryption-failure-reaction, key-mismatc |                          0.72 |                          0.28 |
| code         | multivariate |                 22 |                 19 |                   8 | algebraic-groebner-xl, cca-transform-flaw, generic-bound-cap |                          0.41 |                          0.52 |
| code         | other        |                 22 |                  8 |                   3 | algebraic-groebner-xl, lattice-reduction, signature-leakage- |                          0.33 |                          0.1  |
| code         | symmetric    |                 22 |                  4 |                   4 | algebraic-groebner-xl, isd-decoding, parameter-estimate-refi |                          0.92 |                          0.18 |
| hash         | isogeny      |                  2 |                  1 |                   0 |                                                              |                          0    |                          0    |
| hash         | lattice      |                  2 |                 19 |                   1 | meet-in-the-middle                                           |                          0.06 |                          0.2  |
| hash         | multivariate |                  2 |                 19 |                   1 | meet-in-the-middle                                           |                          0.02 |                          0.2  |
| hash         | other        |                  2 |                  8 |                   1 | multi-target-attack                                          |                          0.05 |                          0.2  |
| hash         | symmetric    |                  2 |                  4 |                   1 | multi-target-attack                                          |                          0.08 |                          0.2  |
| isogeny      | lattice      |                  1 |                 19 |                   1 | parameter-estimate-refinement                                |                          0.03 |                          0.25 |
| isogeny      | multivariate |                  1 |                 19 |                   1 | parameter-estimate-refinement                                |                          0.02 |                          0.25 |
| isogeny      | other        |                  1 |                  8 |                   0 |                                                              |                          0    |                          0    |
| isogeny      | symmetric    |                  1 |                  4 |                   1 | parameter-estimate-refinement                                |                          0.08 |                          0.25 |
| lattice      | multivariate |                 19 |                 19 |                   5 | cca-transform-flaw, lattice-reduction, meet-in-the-middle, p |                          0.2  |                          0.42 |
| lattice      | other        |                 19 |                  8 |                   3 | lattice-reduction, quantum-algorithm, signature-leakage-lear |                          0.29 |                          0.36 |
| lattice      | symmetric    |                 19 |                  4 |                   1 | parameter-estimate-refinement                                |                          0.08 |                          0.03 |
| multivariate | other        |                 19 |                  8 |                   3 | algebraic-groebner-xl, lattice-reduction, trivial-trapdoor   |                          0.67 |                          0.22 |
| multivariate | symmetric    |                 19 |                  4 |                   3 | algebraic-groebner-xl, parameter-estimate-refinement, proof- |                          0.83 |                          0.13 |
| other        | symmetric    |                  8 |                  4 |                   2 | algebraic-groebner-xl, multi-target-attack                   |                          0.75 |                          0.14 |

## 3. Attacker clustering
Distinct attacker groups: 129; schemes broken: 153 scheme-attacker pairs; effective number of independent attackers (1/sum p_i^2) = 105.9. Top groups:
| attacker_group     |   scheme_id |
|:-------------------|------------:|
| Beullens2018       |           5 |
| Saarinen2023       |           4 |
| Briaud2023         |           3 |
| NIST2022           |           2 |
| AlperinSheriff2018 |           2 |
| Bernstein2023      |           2 |
| Beullens2024       |           2 |
| Bernstein2017      |           2 |
| Baena2021          |           2 |
| Gaborit2017        |           2 |
| Ding2019           |           2 |
| WangY2017          |           2 |

Cluster-robust (attacker-group bootstrap) 78-day rate ratios:

- NGCC/NIST-PQC: point 4.68, 95% CI [2.96, 16.66] (scheme-level CI in rate_ratios_78d.md)
- NGCC/NIST-ADDSIG: point 2.24, 95% CI [1.19, 8.21] (scheme-level CI in rate_ratios_78d.md)

## 4. Technique diffusion: first use per family (days after first appearance in the ledger)
| technique                     | families in order of first hit (lag)                                                    |
|:------------------------------|:----------------------------------------------------------------------------------------|
| algebraic-groebner-xl         | other (0 d), multivariate (2 d), code (499 d), symmetric (2030 d)                       |
| cca-transform-flaw            | multivariate (0 d), lattice (497 d), code (797 d)                                       |
| decryption-failure-reaction   | code (0 d), lattice (9 d)                                                               |
| generic-bound-cap             | code (0 d), braid (30 d), multivariate (2033 d)                                         |
| isd-decoding                  | code (0 d), symmetric (2045 d)                                                          |
| key-mismatch-oracle           | lattice (0 d), code (517 d)                                                             |
| lattice-reduction             | multivariate (0 d), other (3 d), lattice (14 d), code (2036 d)                          |
| meet-in-the-middle            | multivariate (0 d), lattice (1900 d), hash (2041 d)                                     |
| missing-validation            | code (0 d), multivariate (6 d)                                                          |
| multi-target-attack           | symmetric (0 d), hash (799 d), other (1904 d)                                           |
| other                         | braid (0 d), lattice (437 d)                                                            |
| parameter-estimate-refinement | lattice (0 d), multivariate (62 d), code (1545 d), isogeny (1545 d), symmetric (1969 d) |
| proof-soundness-forgery       | multivariate (0 d), code (2002 d), symmetric (2610 d)                                   |
| quantum-algorithm             | other (0 d), lattice (268 d)                                                            |
| signature-leakage-learning    | lattice (0 d), other (1940 d), code (1949 d)                                            |
| structural-key-recovery       | code (0 d), multivariate (292 d)                                                        |
| subfield-subring-structure    | lattice (0 d), multivariate (586 d)                                                     |
| trivial-trapdoor              | other (0 d), multivariate (8 d)                                                         |

## 5. Empirical common-mode parameter for hybrid pairings
rho(A->B) = share of A's ASSUMPTION-LEVEL severe events whose technique has also broken a scheme in B at the assumption level (bootstrap 95% CI over events). Design-level events (proof gaps, missing checks, undersized parameters, leaky signing) are scheme-specific and excluded; the last column repeats the statistic over all events for comparison. Use the larger direction as a conservative rho in the Monte Carlo.
| pairing              |   n_A (assumption-level events) |   n_B | rho(A->B)         | rho(B->A)         | all-events rho A->B / B->A   |
|:---------------------|--------------------------------:|------:|:------------------|:------------------|:-----------------------------|
| lattice+code         |                              18 |    19 | 0.56 [0.33, 0.78] | 0.32 [0.11, 0.53] | 0.72 / 0.28                  |
| lattice+multivariate |                              18 |    32 | 0.72 [0.50, 0.92] | 0.25 [0.12, 0.41] | 0.42 / 0.20                  |
| lattice+hash         |                              18 |     1 | 0.11 [0.00, 0.28] | 1.00 [1.00, 1.00] | 0.06 / 0.20                  |
| lattice+isogeny      |                              18 |     4 | 0.06 [0.00, 0.17] | 0.25 [0.00, 0.75] | 0.03 / 0.25                  |
| lattice+symmetric    |                              18 |    10 | 0.06 [0.00, 0.17] | 0.10 [0.00, 0.30] | 0.03 / 0.08                  |
| code+multivariate    |                              19 |    32 | 0.16 [0.00, 0.32] | 0.25 [0.12, 0.41] | 0.53 / 0.41                  |
| code+hash            |                              19 |     1 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 / 0.00                  |
| code+symmetric       |                              19 |    10 | 0.32 [0.11, 0.53] | 1.00 [1.00, 1.00] | 0.17 / 0.92                  |

- lattice & code shared assumption-level techniques: decryption-failure-reaction, lattice-reduction, parameter-estimate-refinement
- lattice & multivariate shared assumption-level techniques: lattice-reduction, meet-in-the-middle, parameter-estimate-refinement, subfield-subring-structure
- lattice & hash shared assumption-level techniques: meet-in-the-middle
- lattice & symmetric shared assumption-level techniques: parameter-estimate-refinement
