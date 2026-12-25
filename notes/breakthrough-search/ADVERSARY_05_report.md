# Adversarial review: "a claimed full security proof goes with fewer core breaks"

Reviewer's own code and outputs: this directory (`base.py`, `fastcox.py`, `a2.py`, `b1.py` to `b5.py`, `c0.py`, `c2.py`, `c3.py`, `d1.py`, `triage.py`, `*.out`; fetched specifications under `dl/`). The repository was not modified. From `analysis/` only `survival.py` was imported (clocks, `drop_refuted`). Nothing under `analysis/out/`, `notes/` (other than the one file allowed in step D), `paper/`, `article/` or `data/ledger/proof_recode/` was read.

Cox fits: my own stratified Newton solver with Efron ties, checked against lifelines and statsmodels on the primary model (identical to six decimals). Bootstraps resample whole attacker clusters, 600 to 2,000 replicates.

## A. Reproduction

Population 215 KEM/SIG candidates, 200 coded (121 yes, 51 partial, 28 no), 15 uncoded (11 NGCC `unknown`, 4 merged NIST units with no feature row). 256 severe rows in window: 157 core, 99 glue.

| quantity | claimed | mine |
|---|---|---|
| core events, yes / rest | 35 / 46 | 35 of 121 / 46 of 79 |
| PRIMARY hazard ratio | 0.34 | 0.338 |
| 95% cluster bootstrap | 0.19 to 0.52 | 0.18 to 0.51 (seed 11); 0.19 to 0.52 (pre-registered seed 20261230) |
| 99% cluster bootstrap | 0.15 to 0.58 | 0.15 to 0.60 (seed 11); 0.16 to 0.58 (seed 20261230) |
| (a) NGCC alone | about 0.43, includes 1 | 0.429 (0.14 to 1.03), 16 of 60 against 7 of 13 |
| (a) three earlier processes | about 0.31 | 0.309 (0.14 to 0.53) |
| (b) without lattices | about 0.35 | 0.347 (0.15 to 0.58) |
| (b) + `assumption_novel` | about 0.41 | 0.411 (0.23 to 0.66) |
| (c) + family group | about 0.60 (0.35 to 1.00) | 0.600; Wald 0.355 to 1.014; bootstrap 0.30 to 0.94 |
| (d) first glue row | about 0.94 (0.44 to 1.73) | 0.936 (0.43 to 1.72), 40 of 121 against 21 of 79 |

No material discrepancy. One minor point on (c): the claimed interval is the model-based (Wald) interval, not a bootstrap one. A plain cluster bootstrap of that model fails to converge in about 15% of replicates (sparse family dummies); with a small ridge every replicate converges and the interval is 0.30 to 0.94 (99%: 0.26 to 1.16; 1.3% of replicates at or above 1).

Also computed, because the pre-registration lists them: any severe row 0.545 (0.32 to 0.83); ratio of core to glue hazard ratios 0.36 (95% 0.16 to 0.79, 99% 0.10 to 1.11); feature confidence high or medium only 0.374 (0.18 to 0.61).

## B. Attacks

### B1. Model specification (none hurt it, except family)
| specification | HR for proof | interval |
|---|---|---|
| Breslow ties | 0.340 | boot 95% 0.19 to 0.53 |
| no stratification | 0.419 | 0.23 to 0.67; 99% 0.18 to 0.76 |
| competition as dummies | 0.329 | 0.18 to 0.50 |
| proof only | 0.345 | 0.20 to 0.52 |
| strata competition x type | 0.343 | 0.18 to 0.53 |
| **strata family group (no competition)** | **0.743** | Wald 0.45 to 1.24; boot 0.36 to 1.21 |
| strata competition x family group | 0.503 | Wald 0.28 to 0.92; boot 99% 0.15 to 0.96 |
| logistic, event within 78 d | OR 0.155 | 0.07 to 0.37 |
| logistic, within 365 d (three earlier) | OR 0.203 | 0.09 to 0.48 |
| logistic, within 730 d | OR 0.135 | 0.05 to 0.38 |
| discrete-time cloglog | 0.325 | 0.20 to 0.52 |
| truncation at 78 / 365 / 730 / 1095 d | 0.26 / 0.31 / 0.31 / 0.32 | all 99% below 0.56 |
| time windows 0-30 / 30-365 / >365 d | 0.25 / 0.37 / 0.48 | last one 0.15 to 1.56 (12 events) |

Permutation of the proof label within competition (5,000): two-sided p = 0.0002. Within competition x type: p = 0.0002. **Within competition x family group: p = 0.034, and the median permuted hazard ratio is 0.47**, so the spread of proof claims over families already produces a ratio of about 0.47 with no information in the label; the observed 0.34 adds to that only at the 3% level.

### B2. Is the bootstrap honest? Yes.
Robust sandwich clustered by attacker group: 95% 0.215 to 0.533, 99% 0.186 to 0.615. By candidate: 0.217 to 0.528, 99% 0.189 to 0.607. Model-based: 99% 0.183 to 0.624. Bootstrap by author with the year stripped (142 clusters): 99% 0.14 to 0.60. By candidate: 0.16 to 0.61. By competition x family blocks (31): 99% 0.20 to 0.67. By name stem (AIMer, pqsigRM, HAETAE entered twice): 99% 0.15 to 0.60.

### B3. Influence (did not hurt it)
- Leave one candidate out: 0.320 to 0.350.
- Leave one attacker group out: 0.31 to 0.35. Leave one author out: 0.31 to 0.36 (largest: Beullens).
- Leave one family out: 0.32 to 0.38. Leave one family group out: 0.315 to 0.38.
- Leave one competition out: without ADDSIG 0.32, without KpqC 0.31, without NGCC 0.31, **without NIST 2017 0.45 (Wald 0.25 to 0.82; boot 99% 0.17 to 0.92)**. By process alone: NIST 2017 0.19 (0.08 to 0.46), ADDSIG 0.39 (0.16 to 0.96), NGCC 0.43 (0.18 to 1.05), KpqC 0.75 (0.16 to 3.4).
- Tipping point, worst-first re-coding: 9 non-yes candidates with a core event re-coded as yes bring the 99% bound to 1 (12 for the 95% bound); or 10 yes candidates without a core event re-coded as not yes (13 to 14 for 95%); mixing both, 8 to 9. That is 4 to 5% of the 200, if every error falls the wrong way.

### B4. No proof at all against partial (this is what hurts)
Core events: no 24 of 28, partial 22 of 51, yes 35 of 121.
- Three-level model, reference yes: partial 1.82 (1.05 to 3.16; boot 99% 0.82 to 4.2), no 10.9 (5.8 to 20.6).
- **Yes against partial, the 28 "no" candidates dropped: 0.550; boot 95% 0.29 to 0.99; 99% 0.25 to 1.23; permutation p = 0.046.** By process: NIST 2017 0.26 (0.10 to 0.67), NGCC 0.47 (0.18 to 1.21), ADDSIG 1.71 (0.37 to 8.0), KpqC 1.50 (0.23 to 9.7). **With family group added: 0.94 (0.51 to 1.76).** With novelty added: 0.61 (0.34 to 1.09).
- Yes against no: 0.08. Any proof (yes or partial) against none: 0.12. Any stated proof model against none: 0.10.
- The 28 "no" candidates: 20 have a novel assumption; 18 are multivariate or "other" designs; 15 come from NIST 2017, 9 from the 2023 signatures, 3 from KpqC and one from NGCC.
On the log scale the primary estimate is -1.08; yes against partial is -0.60. The pre-registered 99% criterion is met only because the comparison group contains the no-proof designs.

### B5. Confounders in `scheme_features.csv`
Added one at a time: prior PQ designer 0.354; novelty 0.411; industry author 0.361; feature confidence 0.341; log authors 0.392; log spec pages 0.384; assumption age 0.343. All together 0.464 (0.28 to 0.78; boot 99% 0.17 to 0.83). **All together plus family group: 0.78 (0.45 to 1.36).** Family group plus novelty: 0.68 (0.40 to 1.16).
Subsets: confidence high 0.40 (boot 0.10 to 0.96), low 0.35; novel = no 0.31 (0.13 to 0.55); **novel = yes 0.77 (0.34 to 1.73)**; KEM 0.35; SIG 0.33; prior designer yes 0.31, otherwise 0.41.

### B6. Core/glue assignment and event definition (did not hurt it)
Each debatable code moved alone: 0.32 to 0.40 (structural-key-recovery to glue 0.400, 99% 0.15 to 0.75). All five debatable core codes to glue: 0.394 (99% 0.14 to 0.90). Those plus signature-leakage-learning to core: 0.415 (99% 0.19 to 0.77). Any single one of the 31 codes moved: 0.30 to 0.42. Family-specific codes only: 0.23.
Without category-drop rows 0.255; run breaks only 0.226; human-found only 0.296; all-params scope 0.312; high-confidence technique rows 0.408 (99% 0.14 to 0.75); stated cost below 2^128 or run 0.274; NGCC Lead/Probable rows removed 0.335.
Counting the 2022 MATZOV dual-attack re-estimate as a core category-drop for Kyber, Saber and Dilithium (the ledger codes it estimate-drop, but codes the IR 8413 re-estimates of Classic McEliece and SIKE as category-drop): 0.375 (99% 0.18 to 0.67).

### B7. Follow-up and censoring
Proof claimers are stopped later, not earlier (hazard ratio of elimination/withdrawal 0.52), so they had more time to be broken; this works against the claim, not for it. Censoring at an earlier glue event: 0.323. Extreme bound, every yes candidate eliminated without a core event counted as core-broken on that day: 0.76 (0.51 to 1.12).

### B8. The 15 uncoded
Worst case (yes exactly when it had a core event): 0.479 (boot 99% 0.23 to 0.90). All yes 0.339; all not yes 0.413. They cannot overturn it.

### B9. Definition of the exposure
`FEATURES.md` codes "new/own assumption with no reduction to a standard one" as partial; the claim as put to me says yes = "states a reduction from its security notion to its hardness assumption". The coding follows neither consistently (27 yes candidates have `assumption_novel = yes`). Mechanical variants: yes and not novel 0.283 (99% 0.13 to 0.49); yes, or partial with a proof model and a novel assumption 0.259. The estimate does not depend on which rule is applied mechanically.

## C. Coding check

All 12 finished. Selection: the eight non-yes candidates with a core event and the largest effect of a re-code, and four yes candidates with the earliest core event. Specifications read from NIST round-1 packages, NIST additional-signature spec PDFs and the Tongsuo NGCC mirror; first core row read in the NIST official-comment PDF or, for NGCC, the tracker snapshot in the ledger.

| candidate | coded | what the specification says | my code | first core row | core? |
|---|---|---|---|---|---|
| nist1-guess-again | partial | "Proposition 3. Our encryption scheme is IND-CCA2 secure", with proof; claimed unconditional | **yes** (a full proof is claimed; model `none` with `partial` is incoherent) | Panny, message recovery from ciphertext statistics | yes |
| ngcc-flextree | partial | Sec. 3.1: known SPHINCS+ reductions "carry over"; no new proof | **yes** (the other SPHINCS-type candidates are coded yes); debatable | PORS counter grinding, 2^134 to 2^489 after 2^64 queries | debatable, left as core |
| nist1-hk17 | no | security "conjectured" | no | Bernstein, p+1 operations | yes |
| nist1-rvb | no | "Theorems" that only the secret values compute the shared secret; "the proof is purely mathematical"; no notion, no reduction | no (debatable) | Panny, LLL key recovery | yes |
| addsig-3wise | no | heuristic argument only | no | Smith-Tone, MinRank | yes |
| addsig-xifrat1-sign.i | no | assumptions called "arcane and poorly studied" | no | Panny, linear algebra | yes |
| addsig-kaz-sign | no | correctness proofs only | no | Bernstein, universal forgery | yes |
| nist1-dme | no | none | no | Beullens, decomposition about 2^74 | yes |
| ngcc-facto-dsa | yes | Theorem 1, EUF-CMA from "Facto-DSA inversion with signing leakage" (family-specific) | yes (partial under the `FEATURES.md` rule) | public key yields signing trapdoor | yes |
| ngcc-origami | yes | Theorem 14, EUF-CMA under own Assumptions 5, 7, 8, 9 | yes (partial under `FEATURES.md`) | public-key-only forgery | yes |
| addsig-biscuit | yes | "Theorem 6. Assuming the hardness of PowAff2, Biscuit is EUF-CMA-secure"; calls PowAff2 non-standard | yes (partial under `FEATURES.md`) | Bouillaguet, crossbred-style | yes |
| ngcc-niike | yes | Theorem 9.1.7, random-oracle model (coded `standard`) | yes | raw j-invariant distinguishable; tracker: "no shared-key recovery" | **no: glue** (key derivation; the proof is for the hashed key) |

**I would code 3 of 12 differently** (two exposures, one outcome level), and a fourth (RVB) is arguable. Effect: Guess Again and FlexTree to yes 0.378 (99% 0.17 to 0.66); plus NIIKE to glue 0.368; plus RVB to yes 0.389 (99% 0.17 to 0.68). **The conclusion does not change.**

### C2. Because 2 of the 8 non-yes codings were wrong, I read all 79 non-yes specifications
Keyword-led read of every theorem and proof statement, one reader, no second pass. Rule: yes if the document asserts, as a theorem or explicit claim, that the submitted scheme meets its notion under named problems.

Clear cases, 29 of 79 (37%):
- with a core event (15 of 46): Guess Again; Lepton (Theorem 4, Corollary 2); **pqsigRM, coded "no"** (Appendix A, "Theorem 7 ... is EUF-CMA secure"); **HiMQ-3, coded "no"** (Theorem 4); RankSign (Corollary 4.2); CFPKM (Theorem 2); Giophantus (Theorems 9, 10); BIKE (Theorem 2); Enhanced pqsigRM 2023, coded "no" (Theorem 1); MAYO (Theorem 1); REDOG (Theorem 2); BIKE-MLThre; TRIKE; TRINE; HARE.
- without one (14 of 33): **RaCoSS, coded "no"** ("proved ... SEUF-CMA", "security proof reduced to standard hardness assumption"); BIG QUAKE; Ding Key Exchange; Mersenne-756839; EagleSign; QR-UOV; SQIsign (Theorem 9.1.14); FIBS; GCKSign; NCC-Sign; Galas; HEP-QC; PolarLAC; Weaver.

By citation or carry-over, 11 more: SRTPI (coded "no"), RLCE, FlexTree, MQ-Sign (coded "no"), DAGS, TriQ-KEM; CEDRUS-alpha, CEDRUS+C, NTRU Prime, QC-MDPC KEM, PALOMA.

The error rate does not differ by outcome (33% against 42%, Fisher p = 0.48; with the citation cases 46% against 58%, p = 0.36). Results:

| re-code | yes | rest | HR | boot 95% | boot 99% |
|---|---|---|---|---|---|
| original | 35 of 121 | 46 of 79 | 0.338 | 0.18 to 0.53 | 0.14 to 0.61 |
| clear cases, event arm only (one-sided, not legitimate) | 50 of 136 | 31 of 64 | 0.565 | 0.32 to 0.92 | 0.27 to 1.06 |
| **clear cases, both arms** | 50 of 150 | 31 of 50 | **0.309** | 0.16 to 0.50 | 0.13 to 0.56 |
| clear + citation, both arms | 56 of 161 | 25 of 39 | 0.279 | 0.14 to 0.47 | 0.11 to 0.56 |

Under the re-read: with family group 0.48 (0.28 to 0.82); without NIST 2017 0.27; three earlier processes 0.31. Yes against the candidates still partial: 0.67 (0.33 to 1.37). Candidates still "no": 8.5 times the yes hazard. **In NGCC only 5 non-yes candidates remain (1 with the citation cases)**, so the NGCC process can no longer test the claim.

Reading: the yes/partial line in `has_security_proof` is not reproducible (I disagree with 37 to 51% of the non-yes codings), but the disagreement is not tied to the outcome, and a uniform re-read leaves the primary estimate where it was. What the re-read removes is the partial group as a meaningful class.

## D. Pre-registration
`PREREG_05_proof_claims_by_level.md` was committed in 34d0220 at 2026-12-25 22:55:10 and has one commit. `analysis/proof_by_level.py` first appears in 2a6c507 at 23:11:03 (file time 23:10:37). `scheme_features.csv` was last committed on 2026-12-09. The four ledger files do not differ from commit 1e90b07, which the pre-registration names. So the test was fixed before the script existed, and the exposure coding is older than both.
The primary test, clusters, covariates, strata and decision rule (99% interval below 1) match the claim. Differences:
1. Without lattices and with family group are not in the pre-registration; they are post hoc, and the claim presents them as qualifications, which is the right place.
2. Three pre-registered secondaries are missing from the claim as put to me: the ratio of the core and glue hazard ratios (mine 0.36, 99% interval 0.10 to 1.11, so the core/glue contrast itself is not established at 99%); low-confidence rows left out (0.374); any severe event (0.545).
3. The author's stated expectation was "about 0.6 for core"; the pre-registration names AI coding of the feature as a threat.
The same log lists later commits whose subjects say a blind re-coding gave kappa 0.40 and that the result was logged as not established (e2a92e0, be0d847). I saw those subjects only at this step and did not open the files; they agree with section C2.

## VERDICT

WEAKENED

The primary result reproduces (hazard ratio 0.34; my 99% interval 0.15 to 0.60) and survived every specification, influence and outcome-definition attack. But it is not a contrast between full and partial proofs. It is carried by 28 candidates with no proof at all, 24 of them core-broken: yes against partial alone is 0.55 (99% interval 0.25 to 1.23), and 0.94 once family is adjusted. The yes/partial line is also not reproducible: reading all 79 non-yes specifications, I found 29 to 40 that state a full reduction. That miscoding is not outcome-dependent and the estimate holds under my re-read (0.31), but the NGCC replication disappears: one to five comparison candidates remain.

Qualification to add to (2): the association is between having any stated proof and having none; "full" against "partial" is not supported at the 99% level, is absent within families, and reverses in the 2023 signature and KpqC processes; and the NGCC figure in (2a) depends on 13 non-yes codings of which I would change 8 to 12.

What I could not check:
- The 121 yes codings were not re-read, so over-coding (yes that should be partial) is untested. My re-read can only move candidates into yes.
- My re-read of the 79 is one reader's keyword-led pass, with no second coder and no blinding to outcome (I knew which candidates had events).
- IACR ePrint was not opened (2026/3132, 2026/2232, 2026/2390 and others). For NGCC first core rows I used the tracker snapshot CSV in the ledger, not ngcc.dev or the reports; the web fetch tool reached a usage limit before I could open ngcc.dev.
- pqc-forum threads were read as the NIST official-comment PDFs, not on Google Groups.
- The KpqC IPCC specification gave no extractable text. The KpqC Enhanced pqsigRM document was only searched for theorem statements.
- `PREREG_01` (the level coding "S") was not read, so I did not confirm that the core list given to me is the pre-registered one.
- Hindsight in the coding of the three earlier processes cannot be excluded or shown from these data; pqsigRM and HiMQ-3 (both broken, both with an explicit theorem) are coded "no", but so is RaCoSS (not core-broken).
- Heuristic decryption-failure analyses, which `FEATURES.md` treats as grounds for partial, were not assessed.
