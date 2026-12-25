# Recall audit, NGCC slice: searcher report (2026-12-25)

Scope: the 12 sampled NGCC units (Amoeba, BRQC, DOVE, DTRU, MAMBA-Frost, NEV, NEV-AKE, Octarine, Phoenix, PolarLAC,
Scloud+, YuanYang.DSA). Cut-off 2026-12-07. Definition of a miss: `PROTOCOL.md`. Nothing in the ledger was modified;
this file is the only file written.

## Result in one paragraph

One candidate miss: **Phoenix**. The below-level subset-resilience (ITSR) figures for Phoenix-128s, -256f and -512s
were posted on the ICCS PKC forum on 2026-09-30; the ledger holds the same result only as tracker finding sign-19-13,
dated 2026-12-12, class `category-drop`, in the after-cut-off file. By the ledger's own dating rule (first public
date) the event falls before the cut-off. Confidence medium; the reasons it may be rejected are listed in section 9.
One candidate under-classification, also Phoenix (rows sign-19-4 and sign-19-8, class `implementation`, both state a
forgery cost below the claimed level for named SM3 parameter sets whose hashing the specification never defines).
Two further rows of the same kind (Amoeba kem-02-8, YuanYang.DSA sign-34-5) are flagged for class review but not
asserted, because there the submitted code departs from a sounder specification. No miss found for the other nine
schemes. No design-scope Critical finding dated on or before 2026-12-07 exists on ngcc.dev for any of the 12.

## What was and was not readable

- ngcc.dev report pages for all 12 schemes: downloaded and parsed (page footer: updated 2026-12-24). Finding counts
  dated on or before 2026-12-07 equal the ledger's tracker rows for every scheme (9, 7, 4, 7, 7, 8, 6, 7, 9, 4, 2, 6
  in the order of the table below). ngcc.dev classification policy (https://ngcc.dev/report-classification.html) read
  in full; it matters twice below (finding Date = filing date, not first public date; attacks that exist only because
  of the contest's placeholder SM3 pseudohash / pseudoXOF are not filed).
- ICCS PKC forum archive (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/): READABLE. This closes,
  for these 12 schemes, the "forum posts were not read directly" gap of `kpqc_ngcc_SOURCES.md`. Archive search run for
  each scheme name; the Public Comment thread of each of the 12 was read with all replies, plus four cross-scheme
  threads (two batches of LLM-assisted evaluation reports with attachments, the Decoding Cost Lens thread, the
  timing-attack posts on Scloud+ / PolarLAC).
- MechCrypto repository https://github.com/MechMath/NGCC-results : README and all three `results.csv` read. The
  repository was reorganised on 2026-12-21: the file the ledger used is now `deepseek-2026-11-13/results.csv`, and two
  further full runs were added (`deepseek-2026-12-04`, `deepseek-2026-12-06`; report dates 4 to 8 December). Their
  first public date is the commit of 2026-12-21, after the cut-off.
- Xiong-Wang artifact https://github.com/acprk/ngcc-round1-cryptanalysis : top README and the three package READMEs
  that concern the sample (mamba-frost-spec-review, scloudplus-reencryption-timing with its dfr/ and estimator/ notes,
  yuanyang-dsa-sampler-constant summary line) read. There is no package for the other nine schemes.
- ePrint abstract pages read: 2026/2232, 2250, 2152, 2266, 2994, 3050, 2613, 2624, 2635, 2528, 3146, 3394, 1715, 1350,
  1924. ePrint full-text search run for every scheme name and for the underlying problem names. arXiv API search run
  for every scheme name: nothing relevant.
- Other primary sources found and read: ngcc-harness GitHub issues naming the 12 schemes (all 388 issues listed;
  issues 9, 11, 13, 64 read with replies); the PQC-X findings PDF attached to issue 64 (2026-12-02); M. Idrassi's
  Octarine report v1.0.1 (2026-09-23, https://github.com/amcrypto-jp/octarine-cryptanalysis); Y. Wang's survey of all
  83 public-key candidates (https://github.com/yonggewang/ClaudeAI/blob/main/NGCC/main.pdf, edition of 2026-11-23);
  the Decoding Cost Lens repository (https://github.com/ISYRHH/CodeBasedEstimator); the tracker's own
  specification-versus-code notes (ngcc-harness `<id>/pseudocode.md`) for Phoenix, YuanYang.DSA, Amoeba, BRQC.
- Press: postquantum.com (2026-09-23) and freenode.net (2026-09-29) read; they add nothing beyond the tracker.
- NOT readable: every ePrint PDF (HTTP 403, also through the fetch tool), so the bodies of 2026/2232 (Xiong-Wang),
  2026/2994 (Decoding Cost Lens) and 2026/2250 were not read. Consequences: (a) I could not check whether the
  Xiong-Wang paper itself contains the Phoenix figures or the Scloud+-512 note; both are taken from their forum posts
  and artifact; (b) BRQC's per-set numbers in 2026/2994 were not read; the abstract and the authors' forum post both
  name exactly four schemes below target and BRQC is not one of them. Earlier editions of the Wang survey
  (2026-11-01 to 11-09) were deleted from the repository and could not be opened.

## ngcc.dev check: design-scope Critical findings dated on or before 2026-12-07

None for any of the 12 schemes.

| scheme | tracker id | findings <= 2026-12-07 | design + Critical <= cut-off | design-scope findings <= cut-off (severity, status) | Critical findings <= cut-off (scope) |
|---|---|---|---|---|---|
| Amoeba | kem-02 | 9 | none | kem-02-3 (Medium, Confirmed) | kem-02-1, -6, -8 (implementation) |
| BRQC | kem-07 | 7 | none | none | kem-07-2 (implementation) |
| DOVE | sign-09 | 4 | none | sign-09-1 (Medium, Confirmed), -2, -4 (Medium, Proof gap) | none |
| DTRU | kem-14 | 7 | none | kem-14-4 (Medium, Proof gap) | none |
| MAMBA-Frost | kem-20 | 7 | none | none | none |
| NEV | kem-25 | 8 | none | kem-25-1 (Medium, Proof gap), -2, -4 (Low, Proof gap), -5 (Medium, Confirmed) | kem-25-8 (implementation, Probable) |
| NEV-AKE | kex-07 | 6 | none | kex-07-5 (Medium, Confirmed) | none |
| Octarine | sign-16 | 7 | none | sign-16-1, -2 (Medium, Proof gap) | none |
| Phoenix | sign-19 | 9 | none | none | sign-19-4, -8 (implementation) |
| PolarLAC | kem-30 | 4 | none | none | kem-30-1 (side-channel, Probable) |
| Scloud+ | kem-35 | 2 | none | none | none |
| YuanYang.DSA | sign-34 | 6 | none | none | sign-34-5 (implementation) |

The only design-scope Critical finding on these 12 pages is Phoenix sign-19-13, dated 2026-12-12, status Confirmed
(a verifier written from specification Algorithm 19 has no TFORS length bound and accepts subset-resilience forgeries
below the level). It is after the cut-off by the tracker's date; see section 9.

---

## 1. Amoeba (`ngcc-amoeba`)

**Verdict: no miss found** (one existing row flagged for class review, not asserted).

- Flagged row: kem-02-8, 2026-10-06, ledger class `implementation` (tracker: Critical, implementation, Confirmed).
  https://ngcc.dev/reports/kem-02.html . The tracker states a distinguisher of at most 2^256 work against Amoeba-1728
  and Amoeba-2304 (claimed 384 and 512 bits): the submitted code builds the 1024-bit hash G from four SM3-256 calls
  that share one 256-bit chaining state. The specification asks for a 1024-bit G with a different input order, so the
  tracker scopes it to the code, and Y. Wang's survey does the same. Under the ledger's rule (layer Implementation ->
  `implementation`) the row is classed as the rule says. I flag it only because the stated cost is below the claimed
  level for two submitted sets and the mechanism is the one the ledger records as `category-drop` for Rudraksh2
  (Xiong-Wang row). Confidence that it should be severe: low.
- Considered and not counted: kem-02-1 and kem-02-6 (full Amoeba-576 key recovery by chosen ciphertexts, run): both
  come from the code not doing what the specified FO transform requires (partial ciphertext comparison; decoder
  failure returned before the check). Implementation bugs; Xiong and Wang themselves removed this package from their
  design-level list. kem-02-3 (failure bound 2^-86 instead of 2^-130 at Amoeba-576): no attack cost, held as
  `structural-flaw`.
- Considered and rejected: an LLM-assisted report attached to a forum post of 2026-10-13
  (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/7GVGL2Z2NBJHFZNFP6MNHFWC35GPHMOP/ ,
  attachment Amoeba-Security-Evaluation-Report.md) prices the first three sets 4 to 7 bits under target in Core-SVP
  with dual-hybrid, above target under MATZOV, and says it does not claim any set can be broken. The tracker
  maintainer answered the same day (message 6ST3MPPL4PZYJ6A4ZIEJL7AQY42WESFD) that the re-estimate understated the
  sampler's noise variance and that all sets meet their targets. Not a miss; at most an `estimate-drop` /
  `claim-refuted` pair, neither severe.
- The Wang survey withdrew its own first-run claim that Amoeba-864 was 58 bits short (a level-mapping error).
- Searched: ngcc.dev kem-02; forum thread and search; MechCrypto x3; Xiong-Wang artifact (no package); ePrint and
  arXiv search; GitHub issues; Wang survey; press.

## 2. BRQC (`ngcc-brqc`)

**Verdict: no miss found.**

- Decoding Cost Lens (eprint:2026/2994, received 2026-11-23; forum post 2026-11-24, thread
  MJW5ZUNQTBEOZZALFR7ADNALFE23OUYP): BRQC is one of the 15 code-based schemes evaluated, and is not among the four the
  abstract and the post list as below target (BAG-Loong, BAG-Piglet, BRA, NSS-HQC). The block-transposition argument
  discussed in that thread is stated by its author to concern BRA's key relation only. PDF not read (see above).
- Wang survey: re-implements the blockwise MaxMinors cost and reproduces the designers' 181 / 295 / 566 bits; verdict
  standing specification.
- LLM-assisted BRQC report on the forum (2026-10-14, message Y67HQ4PHVTDH3MYS3YCNJRFNAW3VS45K): no estimate below
  target; the tracker filed nothing new from it.
- kem-07-2 and the MechCrypto row (one-query IND-CCA2 failure through ignored padding bits) are byte-encoding
  malleability in the submitted parser; the specification defines no byte parser. Held as `implementation`; not
  counted.
- Searched: ngcc.dev kem-07; forum threads and search; MechCrypto x3; DCLens abstract, post and repository;
  Xiong-Wang artifact (no package); ePrint (also blockwise rank) and arXiv; GitHub issues; Wang survey.

## 3. DOVE (`ngcc-dove`)

**Verdict: no miss found.**

- Considered and rejected: GitHub issue 9 (D. Porechna, 2026-09-22,
  https://github.com/ngcc-dev/ngcc-harness/issues/9) claims a chosen-message forgery at about 2^128 for DOVE-256 and
  DOVE-512 (claimed 263 and 522 bits) from a collision in the 256-bit SM3 state behind the unsalted target. The
  tracker first published it under a title saying the SM3 state caps forgery security at 128 bits, then re-scoped it
  within a day to sign-09-1 (Medium, design: the salt is not bound), because the attack uses the contest's
  placeholder pseudoXOF (ICCS `auxfunc.c`), which its policy treats as an ideal primitive. The ledger holds sign-09-1
  as `structural-flaw`. I do not count it: the cost comes from a hash that ICCS supplied to every candidate, not from
  DOVE. If the second pass decides placeholder-hash collisions count, this row and Octarine sign-16-1 move together
  (and so would most 256/512-bit candidates).
- Forum: two proof-gap posts (sign-09-2, -4), an exclusive-ownership question (2026-11-02), an LLM-assisted
  assessment (2026-10-15) whose only new items became sign-09-2 and -3. MechCrypto: Low (11-13 run), unrated and
  Medium proof gap (December runs). Wang survey: standing, clean.
- Searched: ngcc.dev sign-09; forum thread and search; MechCrypto x3; Xiong-Wang artifact (no package); ePrint and
  arXiv; GitHub issues; Wang survey; press (postquantum.com notes the downgrade).

## 4. DTRU (`ngcc-dtru`)

**Verdict: no miss found.**

- eprint:2026/2250 (abstract re-read): covariance-aware failure rates, first-failure costs 2^85 to 2^111, and an
  explicit statement that no attack in the paper recovers a key. Already held as `structural-flaw`; a failure-rate
  result without a key-recovery cost, so not severe under the protocol.
- Forum: designers' reply of 2026-10-11 defending the independence model; implementation reports. Wang survey:
  proves the correlation and moves DTRU to "lead" (no cost); its first-run shortfall claim for DTRU was withdrawn by
  the author. MechCrypto: Low, then Medium proof gap (covered by kem-14-4).
- Searched: ngcc.dev kem-14; forum thread and search; MechCrypto x3; ePrint (2026/2250, 1924, 1701) and arXiv;
  GitHub issues; Wang survey.

## 5. MAMBA-Frost (`ngcc-mamba-frost`)

**Verdict: no miss found.**

- Xiong-Wang package mamba-frost-spec-review (already a ledger row, `structural-flaw`): (1) the specified Encaps is
  unsalted, giving a multi-ciphertext cost of 2^lambda / T on one of T ciphertexts; the submitted code is salted and
  unaffected; (2) about 2^64 Grover iterations at Frost-128 against the 80-bit quantum target, with no gate-level
  cost. The authors label both certificational and say no level is lowered by a lattice attack. The tracker did not
  file either (its policy lists both patterns as informational). Not a single-target attack below the claimed level
  and not a costed quantum attack: the existing class stands.
- The designers' own Core-SVP column is below the nominal level at every set and the levels are claimed under MATZOV
  (Wang survey, which records it as a thin-margin caveat, not a shortfall). Designer-stated, not an event.
- eprint:2026/2613 (2026-10-23) is a hardness reduction for LWQ, not an attack. PQC-X finding 21 and kem-20-2 need a
  side-channel trace. Wang's earlier mispricing of Frost was withdrawn by the author.
- Searched: ngcc.dev kem-20; forum thread and search; MechCrypto x3; Xiong-Wang package; ePrint (also LWQ) and
  arXiv; GitHub issues; PQC-X PDF; Wang survey.

## 6. NEV (`ngcc-nev`)

**Verdict: no miss found.**

- kem-25-5 (2026-12-03, held as `structural-flaw`): PQC-X (GitHub issue 64, PDF of 2026-12-02) show that NEV-C2 as
  submitted has failure rate 2^-141.6 instead of 2^-162, and that the designers' own failure-boosting method then
  gives about 230 bits against 256. The same PDF costs the best explicit attack at 2^309.6 classical. The 230-bit
  figure prices one decryption failure, not key recovery, and the tracker did not re-derive it. Not severe; same
  treatment as the DTRU row.
- kem-25-8 (2026-12-07, Critical, implementation, Probable; key recovery from honest rejections at NEV-D3 through a
  16-bit overflow): an arithmetic bug in the code; held as `implementation`.
- Forum: Lemma 2 exchange of 2026-10-21 (the reporter states it is about the reduction, not an attack); designers'
  list of code corrections (2026-10-01). MechCrypto: Low in all three runs. Wang survey: standing.
- Searched: ngcc.dev kem-25; forum thread and search; MechCrypto x3; PQC-X PDF; ePrint (2026/1715 is a design paper)
  and arXiv; GitHub issues; Wang survey.

## 7. NEV-AKE (`ngcc-nev-ake`)

**Verdict: no miss found.**

- Tracker: zero identities in the wrapper (implementation), kex-07-5 (the NEV-C2 failure-bound issue inherited).
  MechCrypto: Medium proof gap in all three runs, no attack. LLM-assisted NEV-AKE report on the forum (2026-10-13):
  states it draws no conclusion that the scheme is below its claim; tracker filed nothing. eprint:2026/3394
  (reflection attacks on XOR-combined key exchange, received 2026-12-15) names TriQ-KEX, not NEV-AKE, and is after the
  cut-off. Wang survey: standing.
- Searched: ngcc.dev kex-07; forum thread and search; MechCrypto x3; ePrint and arXiv; GitHub issues; Wang survey.

## 8. Octarine (`ngcc-octarine`)

**Verdict: no miss found.**

- M. Idrassi, Security Analysis of ARCANE-Octarine v1.0.1, 2026-09-23 (read; GitHub issues 11, 12, 13). Four attack
  constructions: (a) signature transfer by an SM3 state collision at about 2^128 for the 256 and 512 sets, and a
  SHAKE256 capacity limit of 2^256 at the 512 set of the additional implementation; (b) a 344-bit descriptor of the
  SM3-expanded secret at the 512 set; (c) a secret-free challenge search costing 2^131.6 / 2^257.0 / 2^512.0
  classically (at or above every target) and 2^65.8 Grover queries at the 128 set, with no gate count; (d)
  polynomial-time solutions of the relaxed SIS instances used for the 512-level estimate, which the author says do
  not satisfy the real signature bound. The report itself says it establishes no practical forgery.
  Disposition: (a) and (b) rest on the contest placeholder SM3 pseudoXOF and the tracker folded them into sign-16-1
  (Medium, proof gap: the specification asks only lambda/2 bits of collision resistance); (c) is not below any
  classical target and is an uncosted query count on the quantum side; (d) is sign-16-2. Both are in the ledger as
  `structural-flaw`. Not counted, on the same ground as DOVE issue 9. The SHAKE-512 capacity point is the weakest part
  of this disposition: it concerns the additional (non-primary) implementation, the specification is said to
  acknowledge it, and the tracker did not file it.
- MechCrypto: Low, Medium proof gap (= sign-16-1), Info. Wang survey: standing, clean.
- Searched: ngcc.dev sign-16; forum thread and search; MechCrypto x3; Idrassi report; ePrint and arXiv; GitHub
  issues; Wang survey.

## 9. Phoenix (`ngcc-phoenix`)

**Verdict: candidate miss (9a) and candidate under-classification (9b).**

### 9a. Candidate miss: subset-resilience shortfall at 2^64 signatures, public on 2026-09-30

- Source (opened, HTTP 200):
  https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/BTLYN5WHC5XIH7IWI44Y6KBIQRCUWZYU/
  (reply in the thread Round1: Public Comment: Phoenix).
- Date: 2026-09-30 (archive time 06:04; sender's local time 14:04).
- Authors: Zhenyu Xiong, Mingsheng Wang; LLM-assisted (they name Opus 5.5).
- What it shows: for the transposed-FORS component, the interleaved-target subset-resilience bound at the design
  limit of 2^64 signatures is about 507.3 bits for 512s (claim 512), about 254 for 256f (claim 256), about 126 for
  128s (claim 128), about 191.5 for 192s (claim 192) and 255.6 to 256.3 for 256s; the other five sets clear their
  level. Computed two ways that agree within about a bit. The authors describe it as "a parameter-margin
  observation, not a claim that the scheme is broken."
- Why it is not already covered: the ledger holds this result only as tracker finding sign-19-13, dated 2026-12-12,
  class `category-drop` (128 -> 126.8), in `ngcc_tracker_after_cutoff.csv`, not merged. The tracker page names the
  forum post above as the original source of sign-19-13 and says its own figures (2^126.8, 2^254.2, 2^507.5) are
  close to the post's. The tracker's Date is by policy the day the finding was filed, not the day of the forum post.
  `SCHEMA.md` dates an event at its first public date and lists a forum post as one. No ledger row cites the forum
  message. Phoenix's merged rows are all `implementation`.
- Proposed class: `category-drop`, scope `some-params` (128s, 256f, 512s; 192s marginal), sec_before 128 / 256 / 512,
  sec_after about 126 / 254 / 507, practical no, llm-assisted, event date 2026-09-30. This is the class the ledger
  itself gave sign-19-13.
- Confidence: **medium**. Grounds for rejecting it, all real:
  1. The authors disclaim a break, and the shortfall is 1.2 to 4.7 bits of a generic bound at the full signature
     budget.
  2. The tracker's December analysis shows the forgery is below the level only against a verifier written from
     specification Algorithm 19; the submitted verifiers bound the TFORS length and the cost against them is about
     2^131.6 / 2^261.9 / 2^519.4, above the level. The September post does not make that distinction, so the part
     that makes the finding Critical on the tracker (the missing bound in Algorithm 19) was first stated in December.
  3. Every tracker-derived row in the ledger uses the tracker's filing date. Re-dating this one is a change of
     convention, and the same question then applies to the other after-cut-off severe rows in `NGCC_UPDATE.md`.
  If the second pass accepts sign-19-13 as severe (as `NGCC_UPDATE.md` does) and applies the first-public-date rule,
  Phoenix's first severe event is 2026-09-30. If it holds that the severe content dates from the December analysis,
  there is no miss here.

### 9b. Candidate under-classification: rows sign-19-4 (2026-10-06) and sign-19-8 (2026-11-23)

- Source: https://ngcc.dev/reports/sign-19.html (both Critical, implementation, Confirmed; author M.-J. O. Saarinen,
  AI-assisted). Ledger class of both rows: `implementation`.
- sign-19-4: in the SM3 sets every message-dependent bit of the signature passes through one 32-byte SM3 digest, so
  a fixed-target second preimage (about 2^256 work, one signing query) transfers a signature. Affects
  Phoenix-SM3-384s/f and -512s/f, claimed 384 and 512 bits. Not run.
- sign-19-8: SM3 fixed points let a forger extend any of q signed messages; about 2^256 / q work, 2^192 at the 2^64
  signatures a key supports, below the 256, 384 and 512-bit claims of Phoenix-SM3-256s/f, -384s/f, -512s/f; about
  2^172 with long signed messages, which is also below the 192-bit sets. Shown on a 20-bit model; full search not run.
  It cites eprint:2026/2624 and 2026/2635.
- Why these may be severe although the tracker's layer is Implementation: (i) the tracker's own
  specification-versus-code note for Phoenix (ngcc-harness `sign-19/pseudocode.md`) records that the specification
  never gives a concrete instantiation of H_msg or of any other hash, so the ten Phoenix-SM3-* parameter sets are
  defined only by the submitted code; there is no sounder specification for the code to depart from; (ii) the
  mechanism is candidate-specific, not a placeholder-hash artifact (the 32-byte digest is Phoenix's own construction);
  (iii) the ledger classes the same mechanism on SPHINCS+ as `category-drop`: the rows for the pqc-forum posts of
  2021-02-11 and 2021-02-16, of 2022-04-20, and eprint:2022/1061, all about the SHA-256 H_msg of the category-5 sets.
- Against: the tracker and the Wang survey both scope these to the code, and the ledger's NGCC rule maps that layer
  to `implementation` for every scheme, so the rows are classed as the rule says. The question is whether the rule is
  right for parameter sets whose only definition is the code.
- Proposed class: `category-drop`, `some-params`, earliest date 2026-10-06. Confidence: **medium**.

- Other items: MechCrypto Low (11-13), Medium proof gap (December runs, published 12-21). sign-19-10 (proof gap) is
  after the cut-off. Wang survey: specification standing, submission broken by 19-4.
- Searched: ngcc.dev sign-19 and harness notes; forum thread (4 replies) and searches (also TFORS, ITSR, subset
  resilience); MechCrypto x3; Xiong-Wang artifact (no Phoenix package); ePrint (also hash-based + SM3, TFORS) and
  arXiv; GitHub issues; Wang survey.

## 10. PolarLAC (`ngcc-polarlac`)

**Verdict: no miss found.**

- kem-30-1 (full key recovery on PolarLAC-Light from physical decapsulation timings; forum post of 2026-10-04 by Weng
  et al.) is a side channel; held as `side-channel`.
- Forum post of 2026-11-22 (Hao Yan et al., message IZOBU627BINPYTDVY6FOYDE6TKNKUFLL): in the optional SHAKE build of
  the optimized x86 code, PolarLAC-512 key material derives from a 32-byte random root, so at most 2^256 candidates
  against a 512-bit target. Not in the default build; an RNG wrapper in one optional implementation. The tracker
  filed only the second half of that post (kem-30-4). Implementation; not counted.
- MechCrypto: Low, then Medium proof gap. Wang survey: standing.
- Searched: ngcc.dev kem-30; forum thread and search; MechCrypto x3; Xiong-Wang artifact (no package); ePrint and
  arXiv; GitHub issues; Wang survey.

## 11. Scloud+ (`ngcc-scloud-plus`)

**Verdict: no miss found.**

- Considered and rejected: the Xiong-Wang forum post of 2026-09-30 (message 4CQU6FWGGX4KK7XBHMBM6535CHEYX7HF) and
  their artifact note `scloudplus-reencryption-timing/estimator/README.md` add, beside the timing channel the ledger
  already holds, a "light-key" estimate for Scloud+-512: a cost-over-advantage adversary that targets unusually sparse
  keys reaches 2^487.6 to 2^490.8 in Core-SVP (2^501 to 2^504.5 under MATZOV), 21 to 24 bits under 512. The authors
  state that the scheme is not broken, that under the standard metric (a typical key, success near 1) no level falls
  below its claim, that the primal hybrid with the same trick stays at 2^555.8, and that it is a level-overestimate
  note. The tracker did not file it. At most `estimate-drop`; the ledger has no row for it, which is a non-severe
  omission. Their DFR note (the certificate no longer shows 2^-512 with margin) is a proof gap, later filed by the
  tracker as kem-35-3 (2026-12-12).
- kem-35-1 and the Weng et al. timing recovery (97.8 percent of coefficients) are side channels.
- MechCrypto: Low, then Medium proof gap. eprint:2026/1350 (June 2026) moves the DFR bound by one bit. Wang survey:
  standing.
- Searched: ngcc.dev kem-35; forum thread and search; MechCrypto x3; Xiong-Wang package with dfr/ and estimator/;
  ePrint and arXiv; GitHub issues; Wang survey.

## 12. YuanYang.DSA (`ngcc-yuanyang-dsa`)

**Verdict: no miss found** (one existing row flagged for class review, not asserted).

- Flagged row: sign-34-5, 2026-10-06, ledger class `implementation` (tracker: Critical, implementation, Confirmed).
  https://ngcc.dev/reports/sign-34.html . The -1024 and -2048 code computes an unsalted 256-bit SM3 prehash of the
  message and public key before the salt is chosen, so a birthday collision (about 2^128.24 SM3 evaluations) plus one
  signing query gives a fresh-message forgery, below the 256 and 512-bit claims. Not run. Here the specification
  hashes the salt first in a single hash, so the code departs from a sounder specification; that is the tracker's
  definition of an implementation finding and I do not assert it is severe. Confidence that it should be: low.
- sign-34-1, -3 and the Xiong-Wang sampler-constant package: wrong constants in the code that leak the secret basis;
  key recovery only projected (about 2^35 signatures by simulation). Implementation; held as such.
- MechCrypto: Critical / Lead / Implementation (unseeded export API; already a row); December runs Medium and Low
  proof gaps. Wang survey: specification standing, no design-level finding.
- Searched: ngcc.dev sign-34 and harness notes; forum thread and search; MechCrypto x3; Xiong-Wang package; ePrint
  and arXiv; GitHub issues; Wang survey; press.

---

## Borderline items in one table (for the second pass)

| scheme | item | date | stated cost vs claim | why not counted here | would move if |
|---|---|---|---|---|---|
| Phoenix | forum post = sign-19-13 | 2026-09-30 (tracker 2026-12-12) | about 126 / 254 / 507 vs 128 / 256 / 512 | counted as candidate miss | first-public-date rule applied |
| Phoenix | sign-19-4, sign-19-8 | 2026-10-06, 2026-11-23 | 2^256 vs 384/512; 2^192 vs 256/384/512 | counted as candidate under-classification | code-defined parameter sets count |
| Amoeba | kem-02-8 | 2026-10-06 | 2^256 vs 384/512 | code departs from specification | any below-level cost on a submitted set counts |
| YuanYang.DSA | sign-34-5 | 2026-10-06 | 2^128 vs 256/512 | code departs from specification | same |
| DOVE | GitHub issue 9 (now sign-09-1) | 2026-09-22 | 2^128 vs 263/522 | contest placeholder hash | placeholder-hash attacks count |
| Octarine | Idrassi report (now sign-16-1) | 2026-09-23 | 2^128 vs 256/512 | contest placeholder hash | same |
| Scloud+ | Xiong-Wang light-key note | 2026-09-30 | 2^488 to 2^491 (Core-SVP, cost/advantage) vs 512 | authors: no level below claim in the standard metric | weak-key cost/advantage metric counts |
| Amoeba | forum LLM report, Core-SVP dual-hybrid | 2026-10-13 | 124 / 186 / 249 vs 128 / 192 / 256 | rebutted the same day by the tracker maintainer | never, unless the rebuttal is wrong |
| NEV, NEV-AKE | kem-25-5, kex-07-5 | 2026-12-03, 12-05 | about 230 bits to one failure vs 256 | failure cost, not key recovery; explicit attack 2^309.6 | first-failure cost counts |
| DTRU | eprint:2026/2250 | 2026-09-28 | first failure 2^85 to 2^111 | no key recovery (paper's own words) | first-failure cost counts |
| Amoeba, BRQC, NEV | kem-02-1, kem-02-6, kem-07-2, kem-25-8 | Sept to Dec | practical or near-practical | bugs in the submitted code | implementation breaks count |

## Observations outside the sample (not verified beyond what is stated)

1. eprint:2026/3146 (received 2026-12-01; Yang, Zheng, Jiao): attack on the full Pylon one-way function of GreatWall
   at 2^121.45, 2^186.57, 2^249.55, 2^507.38 against the claimed 128 / 192 / 256 / 512. Abstract page read. No ledger
   file cites it. GreatWall already has severe rows from 2026-09-30, so its first event does not move; an event row
   is missing.
2. Dating: the tracker's Date is the filing date by its own policy. Phoenix shows a 73-day gap to the first public
   statement. The other after-cut-off severe rows listed in `NGCC_UPDATE.md` have not been checked for an earlier
   forum post or GitHub issue.
3. Rule-level: a rough wording match over `ngcc_attacks.csv` and `ngcc_update_attacks.csv` finds about 17 rows in 13
   schemes with tracker severity Critical, layer Implementation and a hash-width or seed-width cap in the title
   (100 Critical-Implementation rows in all). Not checked one by one. Whatever is decided for Phoenix sign-19-4
   applies to them.
4. The ledger's Xiong-Wang row for Rudraksh2 (2026-09-27, `category-drop`, 512 -> 256) is a cap through an SM3-based
   XOF with a 256-bit chaining value. The tracker never filed it, and Xiong and Wang decline to score the same
   property for Scloud+ as a contest placeholder. I did not check whether Rudraksh2's XOF is the placeholder; if it
   is, that row is inconsistent with how DOVE and Octarine are held, and Rudraksh2's first severe event would be
   kem-34-5 (2026-10-31).
5. The KpqC searcher counted a 256-bit message-hash collision forgery on HAETAE as a candidate miss. The Phoenix
   rows in 9b are the NGCC counterpart; the two should be decided the same way.

## Summary

| scheme | verdict | source |
|---|---|---|
| Amoeba | no miss found (row kem-02-8 flagged for class review, not asserted) | https://ngcc.dev/reports/kem-02.html |
| BRQC | no miss found | n/a |
| DOVE | no miss found (placeholder-hash forgery claim rejected) | https://github.com/ngcc-dev/ngcc-harness/issues/9 |
| DTRU | no miss found | n/a |
| MAMBA-Frost | no miss found | n/a |
| NEV | no miss found | n/a |
| NEV-AKE | no miss found | n/a |
| Octarine | no miss found (placeholder-hash claims rejected) | https://github.com/amcrypto-jp/octarine-cryptanalysis |
| Phoenix | candidate miss (2026-09-30, category-drop, medium) + candidate under-classification (sign-19-4, sign-19-8, medium) | https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/BTLYN5WHC5XIH7IWI44Y6KBIQRCUWZYU/ ; https://ngcc.dev/reports/sign-19.html |
| PolarLAC | no miss found | n/a |
| Scloud+ | no miss found (Scloud+-512 light-key estimate is at most estimate-drop) | https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/4CQU6FWGGX4KK7XBHMBM6535CHEYX7HF/ |
| YuanYang.DSA | no miss found (row sign-34-5 flagged for class review, not asserted) | https://ngcc.dev/reports/sign-34.html |
