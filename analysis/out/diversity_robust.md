# Revised common-mode analysis (after review)

Severe technique rows after removing 7 retracted claims and duplicate/derivative rows: 269 on 134 KEM/SIG schemes. Link threshold: technique broke >= 2 distinct schemes in B at assumption level. Window for co-failure: +/-365 days. Joint scheme-cluster bootstrap, 2000 replicates.

## C1: decryption failures assumption-level (as in diversity.py)

Assumption-level scheme-technique pairs by family: {'code': 24, 'multivariate': 17, 'lattice': 15, 'other': 9, 'symmetric': 3, 'isogeny': 2, 'hash': 1, 'braid': 1}

| pairing | n_A | rho_any(A->B) [95% CI] | rho_win(A->B) [95% CI] | n_B | rho_any(B->A) [95% CI] | rho_win(B->A) [95% CI] | linking techniques |
|---|---:|---|---|---:|---|---|---|
| lattice+code | 15 | 0.20 [0.00, 0.39] | 0.20 [0.00, 0.36] | 24 | 0.29 [0.00, 0.44] | 0.21 [0.00, 0.33] | decryption-failure-reaction |
| lattice+multivariate | 15 | 0.20 [0.00, 0.36] | 0.00 [0.00, 0.00] | 17 | 0.24 [0.00, 0.40] | 0.06 [0.00, 0.19] | lattice-reduction, meet-in-the-middle, subfield-subring-structure |
| lattice+hash | 15 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1 | 1.00 [0.00, 1.00] | 1.00 [0.00, 1.00] | meet-in-the-middle |
| lattice+isogeny | 15 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| lattice+symmetric | 15 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 3 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| code+multivariate | 24 | 0.04 [0.00, 0.14] | 0.00 [0.00, 0.00] | 17 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | algebraic-groebner-xl |

## C2: decryption failures design-level

Assumption-level scheme-technique pairs by family: {'multivariate': 17, 'code': 17, 'lattice': 12, 'other': 9, 'symmetric': 3, 'isogeny': 2, 'hash': 1, 'braid': 1}

| pairing | n_A | rho_any(A->B) [95% CI] | rho_win(A->B) [95% CI] | n_B | rho_any(B->A) [95% CI] | rho_win(B->A) [95% CI] | linking techniques |
|---|---:|---|---|---:|---|---|---|
| lattice+code | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 17 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| lattice+multivariate | 12 | 0.25 [0.00, 0.43] | 0.00 [0.00, 0.00] | 17 | 0.24 [0.00, 0.38] | 0.06 [0.00, 0.18] | lattice-reduction, meet-in-the-middle, subfield-subring-structure |
| lattice+hash | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1 | 1.00 [0.00, 1.00] | 1.00 [0.00, 1.00] | meet-in-the-middle |
| lattice+isogeny | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| lattice+symmetric | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 3 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| code+multivariate | 17 | 0.06 [0.00, 0.19] | 0.00 [0.00, 0.00] | 17 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | algebraic-groebner-xl |

## C3: C2 + Giophantus moved to 'other'

Assumption-level scheme-technique pairs by family: {'code': 17, 'multivariate': 16, 'lattice': 12, 'other': 10, 'symmetric': 3, 'isogeny': 2, 'hash': 1, 'braid': 1}

| pairing | n_A | rho_any(A->B) [95% CI] | rho_win(A->B) [95% CI] | n_B | rho_any(B->A) [95% CI] | rho_win(B->A) [95% CI] | linking techniques |
|---|---:|---|---|---:|---|---|---|
| lattice+code | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 17 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| lattice+multivariate | 12 | 0.25 [0.00, 0.45] | 0.00 [0.00, 0.00] | 16 | 0.19 [0.00, 0.31] | 0.00 [0.00, 0.00] | meet-in-the-middle, subfield-subring-structure |
| lattice+hash | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1 | 1.00 [0.00, 1.00] | 1.00 [0.00, 1.00] | meet-in-the-middle |
| lattice+isogeny | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| lattice+symmetric | 12 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 3 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | none |
| code+multivariate | 17 | 0.06 [0.00, 0.20] | 0.00 [0.00, 0.00] | 16 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | algebraic-groebner-xl |

Lattice-side scheme-technique pairs that link to multivariate under C2:
| scheme_id       | technique                  | event_date   |
|:----------------|:---------------------------|:-------------|
| addsig-hawk     | subfield-subring-structure | 2026-07-28   |
| ngcc-cheetahkem | subfield-subring-structure | 2026-09-27   |
| ngcc-loongkem   | subfield-subring-structure | 2026-09-27   |

Multivariate-side schemes carrying those techniques:
| scheme_id   | name   | technique                  | event_date   |
|:------------|:-------|:---------------------------|:-------------|
| addsig-vox  | VOX    | subfield-subring-structure | 2024-02-09   |
| nist1-luov  | LUOV   | subfield-subring-structure | 2019-08-23   |
