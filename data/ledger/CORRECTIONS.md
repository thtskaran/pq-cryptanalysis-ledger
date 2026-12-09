# Corrections applied after independent verification (2026-12-07)

- addsig_schemes.csv: 1 row(s) where {'scheme_id': 'addsig-preon'} -> {'family': 'symmetric', 'structure': 'na'}
- nist1_sig_attacks.csv: 1 row(s) where {'scheme_id': 'nist1-walnutdsa', 'event_date': '2018-01-22'} -> {'event_class': 'break-theoretical', 'scope': 'some-params', 'sec_before_bits': '256', 'sec_after_bits': '168'}
- ngcc_attacks.csv: 1 row(s) where {'notes': '[hash-21-2]'} -> {'event_class': 'break-practical', 'practical': 'yes'}
- ngcc_attacks.csv: 1 row(s) where {'notes': '[sign-27-2]'} -> {'event_class': 'structural-flaw', 'discoverer': 'human', 'scope': 'one-param'}
- ngcc_attacks.csv: 0 row(s) where {'notes': '[sign-41-'} -> {}

Verification summary (n=52 attack rows, 15 scheme rows; seed 42): existence 52/52; date ±7d 49/52; scope 47/52; discoverer 51/52; verdict agree 41 (79%), minor 7, disagree 4; Cohen's kappa on event_class 0.67 (8 classes), 0.89 with break-theoretical and category-drop merged (the 'severe' set used in analysis). Schemes 14/15. Full report: VERIFICATION.md.

## Corrections from the simulated external review, 2026-12-07 (late)

1. **Merged successor units added.** Section 3.1 of the paper promised a row per merged scheme, dated at the merge; none existed. Added `nist1-ntru` (2018-11-30), `nist1-round5` (2018-08-04), `nist1-ledacrypt` (2018-11-15) and `nist1-rollo` (2018-11-30) to `nist1_kem_schemes.csv`, and re-pointed 41 post-merge event rows from the round-1 components to them (scope `variant` → `some-params`, or `all-params` where the event covers every parameter set). This adds the ROLLO algebraic breaks (2019-10-02 onwards) and the LEDAcrypt weak-key attack (2020-04-20) to the main event set, and NTRU's event-free finalist years to structured-lattice exposure. The list of moved rows is in the review notes.
2. **FuLeeca row (attacks.csv row 37) recoded** from `lattice-reduction` to `signature-leakage-learning`: the attack exploits the sublattice spanned by leaked signatures; BKZ is only the cost metric (codebook rule 1). Its sibling row 38 was already coded this way.
3. **Row added for the 2026-11-30 Module-LWE quantum-algorithm papers** (`nist1-dilithium`, appended at the end of `nist1_sig_attacks.csv` so that existing row indices are unchanged), class `break-theoretical`, scope `variant`, coded like Chen 2024 (`nist1-kyber`, 2024-04-10). It does not enter the severe event set.
4. Known but not changed in the data (handled as analysis sensitivities instead): NIST IR 8413 re-estimates are coded `category-drop` for Classic McEliece (row 1017) and SIKE (row 952) but `estimate-drop` for the MATZOV dual-attack finding on Kyber, Saber and Dilithium (rows 814, 825, 1046); the paper reports both harmonised codings. Several NGCC category-drops cap 384/512-bit claims at 256 bits, which no NIST-era scheme could register; the paper's harmonised event set excludes category-drops whose post-attack cost is at or above 2^256 or at or above the claimed level.
5. **Mirath clock origin (2026-12-08, second-round review).** `addsig-mirath` (the round-2 merger of MIRA and MiRitH) carried the round-1 submission date; it is now dated at the merge (2024-07-03, the components' `status_date`), consistent with the other merged units. SMAUG-T (KpqC) was already dated at its merge.
