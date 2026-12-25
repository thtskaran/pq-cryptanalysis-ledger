# Recall audit, KpqC slice: searcher report (2026-12-25)

Scope: the 5 sampled KpqC units (FIBS, HAETAE, NCC-Sign, SMAUG round-1 unit, SOLMAE). Cut-off 2026-12-07.
Definition of a miss: `PROTOCOL.md`. Nothing in the ledger was modified.

## Result in one paragraph

One candidate miss (HAETAE: chosen-message forgery by a collision in the 256-bit message hash, levels 3 and 5,
kpqc-bulletin 2024-02-29, acknowledged by the designers; absent from `kpqc-haetae`, present only under
`addsig-haetae` as `structural-flaw`). One existing HAETAE row (eprint:2026/3100, class `implementation`) is flagged
for a class review but I do not assert it is severe. No miss found for FIBS, NCC-Sign, SMAUG, SOLMAE. Two sources
that could still hide something were not readable: the NCC-Sign v2.1 specification of 2024-10 and the ICISC 2023
lattice-estimator paper.

## What was and was not readable

- Both TU/e reports were read in full for these schemes. The ePrint PDFs are still blocked (HTTP 403), but the
  authors attached the same PDFs to their kpqc-bulletin posts:
  round 1 https://groups.google.com/g/kpqc-bulletin/c/yrfBll_hr14 (2023-12-02; title page dated 31 October 2023;
  = eprint:2023/1853), round 2 https://groups.google.com/g/kpqc-bulletin/c/LC9IpjasXac (2024-12-26;
  = eprint:2024/2077). This closes the first "KpqC coverage gap" of `kpqc_ngcc_SOURCES.md` for these five schemes.
- kpqc-bulletin: all 83 thread titles enumerated (three pages, 2022-12-26 to 2026-09-23); every thread naming one
  of the five schemes was opened and read. This closes the second coverage gap for these five schemes.
- Specifications read from kpqc.or.kr: HAETAE (round 1 and round 2 v2.1), NCC-Sign (round 1 and round 2),
  SMAUG (round 1), SMAUG-T v3.0 (changelog), SOLMAE, FIBS; SMAUG v1.0 from the designer's site.
- NOT readable: (a) NCC-Sign v2.1 specification of 2024-10-31 (the GitHub repository
  NIMS-Cryptography/NCC-Sign-MQ-Sign now returns 404; no mirror found); (b) Kim, Lee, Lee, Lee, Noh, "Security
  Evaluation on KpqC Round 1 Lattice-Based Algorithms Using Lattice Estimator", ICISC 2023, LNCS 14562,
  doi:10.1007/978-981-97-1238-0_14 (Springer returned HTTP 503 throughout; paywalled in any case). Search-engine
  summaries of its abstract say it finds "discrepancies between claimed and estimated security levels" for five
  LWE/LWR-based round-1 schemes; I could not confirm which schemes or by how much, so it is neither a miss nor
  cleared. It is the main residual risk for SMAUG, HAETAE and NCC-Sign; (c) eprint:2026/3100 full text (abstract
  page read only).

---

## 1. HAETAE (`kpqc-haetae`)

**Verdict: candidate miss** (plus one existing row flagged for class review, not asserted).

### 1a. Candidate miss: forgery by collision in the 256-bit message hash mu

- Source (opened): https://groups.google.com/g/kpqc-bulletin/c/N3PJvnFMPb8 , thread "Questionable use of symmetric
  primitives in Smaug-T and HAETAE".
- Date: 2024-02-29 (07:33 UTC; 16:33 KST). The TU/e report quotes the same message as "28 Feb 2024 23:33:45
  -0800", which is why the ledger's `addsig-haetae` row carries 2024-02-28. Designers' reply 2024-03-04.
- Author: Seongkwang Kim (AIMer team). Reply by Hyeongmin Choe for Team HAETAE.
- What it shows: the specification does not state the length of mu = H(pk-hash, M); the reference code uses
  32 bytes at every level. Kim: an attacker "can forge HAETAE with L3, L5 security by making a mu-collision in the
  EUF-CMA game". The team agreed ("We agree that the length of mu should be longer, which we made a mistake"),
  and said the fix is a 512-bit mu.
- Claimed level vs attack cost: HAETAE-180 and HAETAE-260 claim NIST levels 3 and 5 (round-2 spec Table 1,
  classical Core-SVP 180 / 256). A collision on a 256-bit digest costs about 2^128 hash evaluations classically
  (generic birthday bound; the number is implied by the mechanism, it is not written in the post), then one
  signing query gives a forgery. That is level-2 strength by NIST's own definition (collision search on a 256-bit
  hash), below both claimed categories. HAETAE-120 (level 2) is not affected.
- Parameter sets affected: HAETAE-180, HAETAE-260 as submitted to round 2 (v2.1, 2024-02-23). Whether the
  round-1 code (v0.9, 2022-10) had the same 32-byte mu was not checked.
- Second independent statement of the same finding: TU/e round-2 report, sec. 9.2 ("limited to 256 bits while it
  should be longer for the higher-security parameters. The submitters have acknowledged this issue").
- Proposed class: `break-theoretical`, scope `some-params`, sec_before 192 / 256, sec_after 128, practical no,
  classical, human, outcome fixed (version that shipped the 512-bit mu not verified; the v3.0 announcement of
  2024-07-18 does not list it). `category-drop` (3 -> 2, 5 -> 2) is an equally defensible label. Precedent in the
  ledger itself: `addsig-hppc` 2023-07-18 and `addsig-dme-sign` 2023-07-25 are hash-collision forgeries classed
  `break-theoretical`.
- Why it is not already covered: `kpqc-haetae` has two rows only (2026-06-30 side-channel, 2026-11-28
  implementation). The event exists in the ledger only under the other unit, `addsig-haetae` (2024-02-28,
  `structural-flaw`, "Not read at the primary source"). So it is a missing row for `kpqc-haetae`, and for
  `addsig-haetae` (outside this slice) the same reading would make that row an under-classification.
- Confidence: **medium**. For: explicit forgery claim, concrete generic cost, designers' agreement, independent
  restatement by TU/e, ledger precedent. Against: (i) the post gives no bit count; (ii) the spec is silent and the
  defect sits in the reference code, and the designers call it a mistake, so a strict reader could class it
  `implementation` (not a miss); (iii) the ledger rule "when in doubt pick the weaker class".

### 1b. Existing row flagged for class review (not asserted as under-classification)

- Row: `kpqc-haetae`, 2026-11-28, eprint:2026/3100, class `implementation`.
- Source (abstract page opened, PDF blocked): https://eprint.iacr.org/2026/3100 , Zhang, Jiang, Luo, Zhang,
  "Correct Sampling Is a Proof Hypothesis: Passive Key Recovery from HAETAE", received 2026-11-28.
- What the abstract says: complete secret vectors of four keys recovered from honest signatures only, about 2^40
  signatures at level 2 and 2^42 at level 5, "at most 2^-22 of the NIST call's 2^64 per-key budget"; three keys
  from code built on the KpqC round-2 code, one from official HAETAE 1.1.2. Cause: the Gaussian table stores
  interval masses where the test needs point masses, plus non-equivariant commitment quantisers.
- Why it might be severe: a demonstrated key recovery on the official code of every parameter set meets the
  wording of `break-practical`; the sampler construction (64-entry, 16-bit CDT plus exponential test) is written
  into the specification (round-2 spec sec. 5.1.1), and the designers' follow-up replaces the sampler design.
- Why the ledger's class is defensible: the abstract itself frames it as "the implemented sampler"; the ideal
  scheme is not attacked; the designers' follow-up (eprint:2026/3515, 2026-12-21, after the cut-off, read as
  context only) files it under "Implementation" and speaks of "the implementation's precision choices"; the
  protocol excludes implementation bugs; the spec text describes a correct discrete Gaussian and the wrong masses
  are table constants.
- My confidence that it should be severe: **low**. It does not "clearly" meet a severe definition. It needs the
  PDF to decide whether the table is normative.

### 1c. Seen, not misses (non-severe, absent from `kpqc-haetae`)

- 2024-05-14, Lee, Ryu, Lee, https://groups.google.com/g/kpqc-bulletin/c/W7hB6JNsh-o : HAETAE-120 violates
  B >= sqrt(B'^2 + t^2) of Lemma 5 (HVZK proof condition; rounding error). No attack cost. Held under
  `addsig-haetae` only.
- TU/e round 1, ch. 13: gaps in the UF-NMA and HVZK reasoning, asymptotic-only bounds, KAT mismatches, security
  script could not be run. Proof gaps, no cost. Round 2, ch. 9: gaps closed; script output did not reproduce
  Table 1 exactly; secret-dependent division (side channel).
- Round-2 spec sec. 8: hyperball-sampler initialisation bug ("may be exploitable cryptanalytically"), buffer
  overflow, rANS bit-flip, workshop side-channel talk. Implementation or side channel.

Searched: 83 bulletin thread titles and all HAETAE threads (v1.0, v2.0, v3.0 updates, "Parameter of HAETAE",
symmetric primitives, divisions, SUPERCOP); TU/e round-1 ch. 13 and round-2 ch. 9; round-1 and round-2 specs;
ePrint search "HAETAE" (25 results, 2023/624 to 2026/3515) and "KpqC"; KIISC review JAKO202321580219923; web search.

---

## 2. SMAUG (`kpqc-smaug`, round-1 unit)

**Verdict: no miss found.** Existing `estimate-drop` row is correctly classed.

- Existing row (2022-12-28, Bernstein): the 237.8-bit figure is called "a back-of-the-envelope calculation, not a
  serious attack analysis" in the post, and the team's computation of 2023-02-06 gives Meet-LWE time 2^167.2 /
  2^216.0 / 2^256.4 for SMAUG128 / 192 / 256 (claimed Core-SVP 120.0 / 180.2 / 260.3). Nothing falls below its
  category. Not an under-classification.
- TU/e round 1, sec. 8.2.2 (opened): "SMAUG could not successfully be attacked by this attack, however, the SMAUG
  team changed the parameters as well to allow for a larger security margin." General assessment: "seem solid".
  Table 8.1 lists estimator outputs (e.g. Core-Sieve primal 120 / 171 / 279) without drawing any conclusion, and
  its inputs are the updated v1.0 parameters with a repeated secret weight, so it is not a claim of a drop.
- Not in the ledger, non-severe: SMAUG v1.0 (2023-05-23,
  https://groups.google.com/g/kpqc-bulletin/c/8S0qef2mPSU and the changelog in the SMAUG-T v3.0 spec): the
  round-1 DFP script was wrong, "The parameter sets for NIST's security levels 3 and 5 had higher DFPs than they
  were reported", and q moved from 1024 to 2048 at those levels. Self-reported, corrected values not published, no
  attack cost: `structural-flaw` at most (same treatment as the TiGER DFR row). Not a miss.
- Boundary case for the second pass, excluded by the protocol as written: eprint:2024/824 (2024-05-27; bulletin
  2024-06-14, https://groups.google.com/g/kpqc-bulletin/c/OaGn3ATDTZI ) gives 147 / 182 / 231 bits for
  SMAUG-T128 / 192 / 256. The SMAUG-T v3.0 changelog says these are "the three SMAUG parameter sets (renamed)",
  that is, the SMAUG v1.0/v2.0 sets of 2023 (not the v0.9 sets of the submission). The result is dated after the
  merger and is already a `category-drop` row under `kpqc-smaug-t`, so it is not counted here.
- No Meet-LWE or combinatorial paper on round-1 SMAUG was found on ePrint, arXiv or koreascience (the Korean
  Meet-LWE paper JAKO202331137837639 is on TiGER). The KIISC review JAKO202321580222193 is a survey with no finding.

Searched: Bernstein thread in full; SMAUG v1.0 and v2.0 update threads; TU/e round-1 ch. 8; round-1 spec, v1.0 spec,
SMAUG-T v3.0 changelog; ePrint search "SMAUG" (15 results) and 2024/824 abstract; koreascience and web search for
SMAUG Meet-LWE / hybrid / DFP analyses. Residual risk: ICISC 2023 paper unread.

---

## 3. NCC-Sign (`kpqc-ncc-sign`)

**Verdict: no miss found** (one source unreadable, see below).

- "Advanced hybrid dual attack" (2024-10-31, https://groups.google.com/g/kpqc-bulletin/c/QwWe5JetTOc , opened):
  the whole public statement is one sentence, "We have updated new parameter sets for NCC-Sign-T at the security
  level 3 based on security analysis against the advanced hybrid dual attack." It is the designers' own update,
  no third-party result, no number. The v2.1 specification that would hold the number could not be opened
  (repository 404), so what changed in the set and the cost that motivated it are unknown. What can be read: the
  round-2 spec on kpqc.or.kr (PDF dated 2024-02-23, Table 5) gives the level-3 trinomial set (n = 1536,
  q = 8397313) an LWE Core-SVP of 190 and a lattice-estimator figure of 190.7 "(dual hybrid)" against a stated
  target of "exceed or close to 192"; TU/e round 2, Table 11.2, independently gets 191 / 185 / 212 / 208 (primal /
  dual Core-SVP / BDD / dual-hybrid) and comments "These results are quite close to the reported security levels".
  For comparison the spec quotes Dilithium level 3 at 182. On this evidence the pre-update set sat one to two bits
  under the designers' own 192 target and above the usual level-3 mark, which would be `estimate-drop` at most.
  Not a miss, with the caveat that the primary document was not read and a larger drop under the "advanced" attack
  cannot be excluded.
- TU/e round 1, ch. 15 (opened): "we did not identify any weakness"; proofs are sketches ("not convincing");
  estimator Core-Sieve primal 124 / 191 / 274 against claimed 147 / 211 / 291 for the round-1 "concrete" sets. The
  claimed figures are not Core-SVP figures (the Core-Sieve + O(1) row, 140 / 207 / 290, is the comparable one), the
  report states no drop, and all three stay at or above the usual Core-SVP marks for levels 1, 3, 5. Not a miss.
- TU/e round 2, ch. 11 (opened): proof still a sketch; general remark that self-target SIS and multi-target
  speed-ups (Wang et al. 2022) need "further analysis" with no cost; software bugs (ETA=1 sampler copies t0 four
  times, checksum mismatches, Fisher-Yates timing, secret divisions). Implementation and side channel; the ledger
  row already mentions them.
- v1.0 update (2023-07-31, https://groups.google.com/g/kpqc-bulletin/c/xlMUT_lD_gk ): Core-SVP analysis added and
  trinomial parameters modified, no attack cited.

Searched: all NCC-Sign bulletin threads (v1.0, v2.1 of 2024-07-17, update of 2024-10-31, division patches,
SUPERCOP threads); TU/e round-1 ch. 15 and round-2 ch. 11; round-1 and round-2 specs; ePrint search "NCC-Sign"
(2 results: 2025/1777 implementation, 2024/2077); KIISC review JAKO202321580219923; GitHub (jsk-NIMS/NCC-MQ-Sign,
last push 2024-07-16); web search for the v2.1 spec and for "hybrid dual attack" analyses naming NCC-Sign.

---

## 4. SOLMAE (`kpqc-solmae`)

**Verdict: no miss found.**

- TU/e round 1, ch. 17 (opened; this is the section the ledger notes as unread): "we have found no security
  concerns in the changed sampling of the secret key"; estimator Core-Sieve primal 134 / 273 against claimed
  127 / 256; no formal proof for the parameters used, "the same situation as for FALCON". Overall "solid design
  history". No finding.
- Bulletin: only announcements by the SOLMAE team (Python code 2023-07-25, keynote and book 2024-11-14) and the
  position statement of 2023-12-12 (https://groups.google.com/g/kpqc-bulletin/c/4VcWJPUAoIQ ), which says SOLMAE was
  dropped "without any public scientific explanation". No attack thread.
- No cryptanalysis of SOLMAE on ePrint (search returns only the designer's 2026/817 and 2026/3323, the second after
  the cut-off) or in the Antrag paper's abstract (eprint:2023/1335). KIISC review JAKO202321580217692 notes only
  that SOLMAE gives no key-recovery figure and that SOLMAE-1024 trades some security for the hybrid sampler; these
  are the designers' own numbers (127/115 and 256/232 bits, levels I and V).

Searched: 83 bulletin thread titles; TU/e round-1 ch. 17; round-1 spec; ePrint search "SOLMAE"; eprint:2023/1335
and 2026/817 abstract pages; KIISC review; web search for SOLMAE attack / forgery / key recovery.

---

## 5. FIBS (`kpqc-fibs`)

**Verdict: no miss found.**

- TU/e round 1, ch. 11 (opened): the objection is speed (signing 2 837 s against 46 ms for SPHINCS+-128f, "simply
  not practical") and KAT mismatches. Security: the SPHINCS+ round-1 proof that FIBS copies was later withdrawn,
  and it is open whether the CGL hash has the properties the fixed proof needs (undetectability, decisional second
  preimage resistance). Proof gap, no cost. The generic p^(1/2) endomorphism-ring result of Page and Wesolowski is
  mentioned as background, not as an attack on FIBS (FIBS uses p = 2^607 - 1).
- No FIBS thread on the bulletin, nothing on ePrint or arXiv, and the KIISC review JAKO202321580226703 only
  restates the designers' argument against the KLPT collision attack.

Searched: 83 bulletin thread titles; TU/e round-1 ch. 11; FIBS spec; KIISC review; web search for FIBS / CGL
collision or cryptanalysis results naming FIBS.

---

## Summary table

| scheme | verdict | source |
|---|---|---|
| FIBS | no miss found | TU/e round-1 ch. 11: only a proof gap and impractical speed |
| HAETAE | candidate miss (medium confidence): mu-collision forgery at levels 3 and 5, proposed `break-theoretical`; plus the 2026-11-28 `implementation` row flagged for class review (low confidence) | https://groups.google.com/g/kpqc-bulletin/c/N3PJvnFMPb8 (2024-02-29); https://eprint.iacr.org/2026/3100 |
| NCC-Sign | no miss found (v2.1 spec of 2024-10 not readable) | https://groups.google.com/g/kpqc-bulletin/c/QwWe5JetTOc ; TU/e round-2 Table 11.2 |
| SMAUG | no miss found; existing `estimate-drop` row correctly classed | https://groups.google.com/g/kpqc-bulletin/c/GejJ_lp3GLI ; TU/e round-1 sec. 8.2.2 |
| SOLMAE | no miss found | TU/e round-1 ch. 17: "no security concerns" |
