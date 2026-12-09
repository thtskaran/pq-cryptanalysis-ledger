# Attack-technique taxonomy for the PQ Cryptanalysis Ledger

Generated 2026-12-07 alongside `attack_techniques.csv`. Scope: the 325 rows of `attacks.csv` with event_class in break-practical, break-theoretical, category-drop. `row_index` is the 0-based index into `attacks.csv` (header excluded). `attacks.csv` is not modified.

## Coding rules

- One primary technique per row, chosen by what the attack *exploits*, not by its cost metric (a BKZ cost on a leaked sublattice is coded by the leak only if the source frames it that way; see low-confidence rows).
- `technique_family_agnostic` is a property of the technique code, applied uniformly: yes if the algorithmic idea is in principle applicable across the family boundary (documented or obvious transfer), no if it presupposes one family's object (code metric, oil-vinegar map, isogeny). Exception to flag: `structural-key-recovery` is coded **no** because each instance exploits scheme-specific structure, even though the pattern recurs in every family. Treat it as a catch-all when testing cross-family clustering.
- `isd-decoding` is coded no even when the scheme sits in the symmetric family (SDitH), because the assumption is code-based.
- `attacker_group` = first-author surname (initial added where surnames collide, e.g. LiuF, LiuG, WangL, WangY) + event year. To cluster by author across years, strip the trailing 4 digits. NGCC rows with AI assistance use the human first author; autonomous agents are keyed `MechCrypto2026`.
- Notes beginning `DUP-OF:n` mark a row that reports the same paper/finding as row n on a sibling scheme or duplicate row; `DERIV:` marks NIST/team responses that restate an earlier attack (technique and group are those of the original). Drop these when counting independent discoveries.
- `confidence`: high = mechanism stated in the ledger note or abstract; medium = mechanism inferred from a terse note or the attack mixes two techniques; low = guess or unverified claim.
- NGCC rows with status Lead/Probable (unverified) are coded on the claimed mechanism.

## Vocabulary (31 codes)

| code | family-agnostic | definition | examples |
|---|---|---|---|
| `lattice-reduction` | yes | LLL/BKZ/SVP/CVP/embedding used to recover keys, messages or forgeries (also leaked-sublattice reduction). | EHT approx-CVP forgery; Compact-LWE ciphertext-only BKZ; EMLE scaled-ISIS embedding |
| `dual-attack` | yes | Dual / dual-hybrid distinguishing attack on LWE-type or decoding problems. | Rudraksh2 dual-hybrid estimate |
| `meet-in-the-middle` | yes | Meet-in-the-middle / claw finding that trades memory for time on a split secret or structured map. | Meet-LWE on TiGER/SMAUG-T; Ascon-Sign MitM second preimage |
| `subfield-subring-structure` | yes | Exploits factorisation, subfield, subring or automorphism of the underlying ring/field to shrink the problem. | LAC x^n+1 split; VOX subfield; LUOV subfield differential; HAWK trace/involution descent; Loong sub-ring projection |
| `quantum-algorithm` | yes | Dedicated quantum algorithm (Shor-type or claimed LWE algorithm). | Chen 2024 claim; Shor on KAZ 2-DLP |
| `algebraic-groebner-xl` | yes | Polynomial-system solving: Groebner/F4/F5, XL, Crossbred, linearisation, resultants, functional decomposition, applied to a (usually MQ) model of the scheme. | AIM algebraic attacks; Biscuit Crossbred; DAGS Groebner; DME Weil descent |
| `minrank` | yes | MinRank / support-minors / rectangular-MinRank key recovery. | Rainbow rectangular MinRank; GeMSS support-minors; VOX padded MinRank; HPPC |
| `rank-decoding` | no | Attacks on the rank-metric syndrome-decoding problem or on low-rank-weight ciphertext/key structure (algebraic or combinatorial), rank-code schemes only. | ROLLO/RQC Groebner and MaxMinors; REDOG Pad Thai; Layered-ROLLO |
| `isd-decoding` | no | Information-set decoding and variants (multi-instance/DOOM, weak-key ISD) on Hamming-metric decoding; assumption is code-based even if the scheme is MPCitH. | Lepton ISD; same-key multi-instance decoding rows; SDitH Peters-ISD; LEDA weak keys |
| `structural-key-recovery` | no | Hidden algebraic structure in the public key (code, central map, exposed trapdoor, equivalent keys) yields an equivalent secret key. Method is scheme-specific: this bucket groups different exploits that share only the pattern public-key-reveals-structure. | RLCE square-code; DAGS quasi-dyadic; pqsigRM Reed-Muller; Origami exposed central map; MQ-Sign sparse map |
| `uov-oil-space` | no | Oil-vinegar-specific key recovery: reconciliation, intersection, Kipnis-Shamir, wedge/exterior algebra, one-vector, singular points. | SNOVA wedge; MAYO wedge; PROV one-vector; VOX singular points |
| `equivalence-problem-solver` | no | Algorithms for code/tensor equivalence problems (MCE, ATFE) via invariants. | MEDS birthday-type MCE invariants |
| `torsion-point-isogeny` | no | Torsion-point images plus Kani gluing / higher-dimensional isogenies. | Castryck-Decru; Maino et al.; Robert |
| `decryption-failure-reaction` | yes | Exploits decryption/decoding failures (weak ciphertexts, failure statistics, DFR lower bounds) to recover secrets; applies to any noisy-decryption KEM. | LAC, HQC, LEDApkc, TRIKE, BIKE weak keys |
| `key-mismatch-oracle` | yes | Key-reuse / plaintext-checking / mismatch oracle with a static key; applies to any KEM misused with static keys. | NewHope key-mismatch; Lepton PCA; MAMBA-NIKE static reconciliation |
| `cca-transform-flaw` | yes | Flaw in the CCA transform, rejection handling, domain separation, encoding canonicity or padding. | Bellare et al. oracle cloning; PALOMA; NTS-KEM; OAEP-NTRU |
| `signature-leakage-learning` | yes | Key or trapdoor recovered from signature transcripts via statistical learning or leaked rejection/sign/mask structure. | Peregrine, DRS, EHT, FuLeeca, EagleSign, pqsigRM, BiT |
| `proof-soundness-forgery` | yes | Forgery from a soundness/binding gap in a Fiat-Shamir, MPCitH or witness-encoding argument. | MQDSS, CROSS, AIMer null-branch, Lynxer QuickSilver witness |
| `missing-validation` | yes | Specified verifier/decapsulator/key checks omit a required validity test. | MEDS invertibility; FlexTree OTS encoding; NIIKE public-key validation |
| `protocol-binding-flaw` | yes | Key-exchange/protocol-level binding failure (transcript, KDF, impersonation). | CreTake signatures omitted from KDF; AFS-KEX |
| `multi-target-attack` | yes | Generic multi-target/multi-key speedup due to missing salts, tweaks or indexing. | Picnic ZKB++; ALTEQ seed; GreatWall/Lynxer unindexed nodes; SPHINCS+ H_msg SPR |
| `hash-construction-flaw` | yes | Flaw in a hash/sponge/Merkle-Damgard-style construction: long-message second preimage, narrow pipe, chaining claws, multicollisions. | SPHINCS+ SHA-256 category 5; uHash narrow pipe; QSH truncated chaining |
| `symmetric-primitive-structure` | no | Internal-structure weakness of a hash/cipher primitive (round-key cancellation, state mergers, Cayley palindromes, invariants, differential trails). | MoFang; Neulaser; CHAMP; CHIME; ZC trails |
| `generic-bound-cap` | yes | Undersized digest, seed, challenge space, key space or capacity gives a generic birthday/brute-force bound below the claimed level. | Many NGCC prehash/seed caps; HPPC 128-bit hash; RaCoSS challenge space |
| `drbg-randomness` | yes | Weak or low-entropy random-generation state. | Qing Luan random-generation state |
| `statistical-distinguisher` | yes | Ciphertext-only/distinguishing attack using statistical bias without key. | Guess Again; IPCC sparse ciphertexts; NIIKE j-invariant |
| `trivial-trapdoor` | yes | No hardness assumption survives: scheme is affine/low-dimensional so key, plaintext or signature falls to linear algebra or direct computation. | HK17; SRTPI; Xifrat; CFPKM; KAZ-SIGN forgery |
| `weak-key-class` | yes | A non-negligible class of weak keys whose security is far below the generic level. | ALTEQ Bermuda triangles |
| `parameter-estimate-refinement` | yes | Lower security from re-estimation, changed assumptions (e.g. memory) or soundness arithmetic with no new attack algorithm. | SIKE memory assumption; Classic McEliece estimate; EMBLEM; SYDO grinding bits |
| `braid-conjugacy-cloaking` | no | Braid-group/E-multiplication cloaking attacks specific to WalnutDSA. | WalnutDSA key/forgery attacks |
| `other` | no | Mechanism unknown or does not fit another code (use with low confidence). | GCKSign placeholder; qTESLA hint-variant break |

## Summary: technique x family (number of distinct schemes hit)

Family is the scheme-level `family` from `schemes.csv`. "rows" counts attack rows (includes DUP/DERIV); "schemes" counts distinct schemes; "#fam" is the number of families hit.

| technique | agn. | lattice | code | multivariate | isogeny | hash | symmetric | braid | other | schemes | rows | #fam |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lattice-reduction | yes | 3 | 1 | 1 | . | . | . | . | 2 | 7 | 13 | 4 |
| dual-attack | yes | 1 | . | . | . | . | . | . | . | 1 | 1 | 1 |
| meet-in-the-middle | yes | 2 | . | 1 | . | 1 | . | . | . | 4 | 4 | 3 |
| subfield-subring-structure | yes | 4 | . | 2 | . | . | . | . | . | 6 | 10 | 2 |
| quantum-algorithm | yes | 1 | . | . | . | . | . | . | 1 | 2 | 2 | 2 |
| algebraic-groebner-xl | yes | . | 1 | 3 | . | . | 3 | . | 2 | 9 | 16 | 4 |
| minrank | yes | . | . | 5 | . | . | . | . | . | 5 | 12 | 1 |
| rank-decoding | no | . | 7 | . | . | . | . | . | . | 7 | 22 | 1 |
| isd-decoding | no | . | 11 | . | . | . | 1 | . | . | 12 | 15 | 2 |
| structural-key-recovery | no | 2 | 11 | 6 | . | . | . | . | . | 19 | 32 | 3 |
| uov-oil-space | no | . | . | 5 | . | . | . | . | . | 5 | 9 | 1 |
| equivalence-problem-solver | no | . | 1 | . | . | . | . | . | . | 1 | 1 | 1 |
| torsion-point-isogeny | no | . | . | . | 1 | . | . | . | . | 1 | 4 | 1 |
| decryption-failure-reaction | yes | 3 | 7 | . | . | . | . | . | . | 10 | 12 | 2 |
| key-mismatch-oracle | yes | 6 | 1 | . | . | . | . | . | . | 7 | 10 | 2 |
| cca-transform-flaw | yes | 3 | 4 | 1 | . | . | . | . | . | 8 | 8 | 3 |
| signature-leakage-learning | yes | 12 | 5 | 1 | . | . | . | . | 1 | 19 | 26 | 4 |
| proof-soundness-forgery | yes | . | 1 | 1 | 2 | . | 4 | . | . | 8 | 11 | 4 |
| missing-validation | yes | 2 | 1 | 1 | 1 | 1 | . | . | . | 6 | 6 | 5 |
| protocol-binding-flaw | yes | 2 | . | . | . | . | . | . | . | 2 | 2 | 1 |
| multi-target-attack | yes | . | 1 | . | . | 1 | 3 | . | 1 | 6 | 9 | 4 |
| hash-construction-flaw | yes | . | 1 | . | . | 1 | 7 | . | . | 9 | 14 | 3 |
| symmetric-primitive-structure | no | . | . | . | . | . | 7 | . | 1 | 8 | 27 | 2 |
| generic-bound-cap | yes | 10 | 3 | 4 | . | . | 1 | 1 | 1 | 20 | 27 | 6 |
| drbg-randomness | yes | . | 1 | . | . | . | . | . | . | 1 | 1 | 1 |
| statistical-distinguisher | yes | . | . | . | 1 | . | . | . | 2 | 3 | 3 | 2 |
| trivial-trapdoor | yes | 2 | . | 2 | . | . | . | . | 4 | 8 | 14 | 3 |
| weak-key-class | yes | . | . | . | . | . | . | . | 1 | 1 | 1 | 1 |
| parameter-estimate-refinement | yes | 1 | 2 | 1 | 1 | 1 | 1 | . | . | 7 | 7 | 6 |
| braid-conjugacy-cloaking | no | . | . | . | . | . | . | 1 | . | 1 | 3 | 1 |
| other | no | 2 | . | . | . | . | . | 1 | . | 3 | 3 | 2 |
| *schemes in scope per family* | | 40 | 43 | 24 | 4 | 3 | 21 | 1 | 9 | 145 | 325 | |

Row split by agnosticism: no=116, yes=209. Confidence: high=203, medium=110, low=12.

## Caveats for the common-mode test

- NGCC (2026) rows are 134 of the 325 and are dominated by `generic-bound-cap`, `symmetric-primitive-structure`, `isd-decoding` and `signature-leakage-learning`; several authors (Saarinen, Xiong, Feussner, Wang) contribute dozens of rows, so attacker clustering is strongly confounded with the NGCC review process. Consider analysing NIST-era rows separately.
- Sibling-scheme duplicates (ROLLO/RQC, AIMer in two competitions, ZC hashes) inflate counts; use DUP-OF/DERIV flags.
- The `other` and `structural-key-recovery` codes are the weakest for cross-family claims.
