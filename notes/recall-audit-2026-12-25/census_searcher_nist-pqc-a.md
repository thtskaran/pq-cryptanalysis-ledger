# Census searcher report: NIST PQC 2017, group A (12 units)

Run 2026-12-25. Cut-off 2026-12-07. Rules: `PROTOCOL.md`, `CENSUS_PROTOCOL.md`, `data/ledger/SCHEMA.md`; the
categories `RESULTS.md` rejected were not re-reported as misses (they are listed where they came up, so the
second pass can see they were looked at).

## Headline

| # | Unit | Verdict | Candidate | Proposed class | Confidence |
|---|---|---|---|---|---|
| 1 | `nist1-ntruencrypt` | **Candidate miss (missing rows)** | Decryption-failure key recovery on ss-ntru-pke (the 1024, category-5 set): ePrint 2019/043 (2019-01-18), improved by ePrint 2019/1399 (2019-12-04) | `break-theoretical`, one-param | High that the result exists and is below the claim; the event is 49 days after the unit's merge date |
| 2 | `nist1-kyber` | No miss under the audit's rules; **one decision for the second pass** | ePrint 2022/1750 (CRYPTO 2025): all three Kyber sets below the NIST gate thresholds; not in the ledger at all | `estimate-drop` under the documented MATZOV choice; `category-drop` on a literal reading | High that the row is missing; low that it counts as a miss |
| 3 | `nist1-ntru-prime` | No miss; one borderline noted | Round-3 specification moves 653 / 761 / 857 down one category each from round 2, no attack involved | none (cost-model / category-definition shortfall, a rejected category) | High on the facts |
| 4 | `nist1-frodokem` | No miss found | - | - | Medium-high |
| 5 | `nist1-three-bears` | No miss found | - | - | Medium-high |
| 6 | `nist1-ledakem` | No miss found | Only by extension from LEDAcrypt (rejected category) | - | High |
| 7 | `nist1-lake` | No miss found | Only by extension from ROLLO-I (rejected category) | - | High |
| 8 | `nist1-locker` | No miss found | Only by extension from ROLLO-II (rejected category) | - | High |
| 9 | `nist1-qc-mdpc-kem` | No miss found | - | - | Medium |
| 10 | `nist1-pqrsa-enc` | No miss found | - | - | Medium |
| 11 | `nist1-ramstake` | No miss found | One lead that no primary source carries through (see section) | - | Medium |
| 12 | `nist1-ding-key-exchange` | No miss found | - | - | Medium |

One candidate miss in twelve units. Everything else is clean or falls in a category the sample audit already
rejected.

A note on quotations: passages are quoted only from sources that are public-domain (NIST reports and FIPS) or
carry a CC BY licence (ePrint abstract pages, the ePrint paper 2019/1399). Forum posts, specifications, a thesis
and news analyses are paraphrased with a locator precise enough to find the sentence.

## Access limits of this run

- IACR ePrint: abstract pages were read in a browser. PDFs and the "all versions" pages are behind a bot check,
  which I did not work around. Full texts were read only where another copy exists (arXiv, NIST, Royal Holloway,
  Lund University).
- `ntruprime.cr.yp.to` and `blog.cr.yp.to` cannot be fetched as text (server header error). The NTRU Prime round-3
  specification (pp. 80-84) and "modifications for round 3" were read as rendered pages in a browser. The round-1
  and round-2 NTRU Prime specifications and the cr.yp.to blog post of 2026-06-30 were not read.
- `pqc-wiki.fau.edu` did not answer. The De Gruyter copy of Coron-Gini returned an error; I read the ePrint
  abstract and the author's slides instead.
- LinkedIn posts (cited second-hand for the Luo refutation) and the `anthropics/formal-math` repository were not
  opened; both are reported through a secondary analysis and say so below.
- Not re-read: the round-1 NIST official-comment PDFs for these units (the ledger's source list already covers
  them; I searched the pqc-forum instead), the NTRUEncrypt round-1 specification (its claims are taken from two
  papers that restate them), and the Kyber round-2 / round-3 change logs (IR 8309 and IR 8413 passages were read
  instead).

---

## 1. NTRUEncrypt (`nist1-ntruencrypt`)

**Verdict: candidate miss. Two missing rows, both `break-theoretical`, on the ss-ntru-pke / ss-ntru-kem 1024
parameter set.**

The ledger holds two `implementation` rows for this unit and nothing else. The string "ss-ntru" appears in the
ledger only in the scheme description; neither ePrint number below appears anywhere in `data/ledger/`.

### Row A: Guo, Johansson, Nilsson, 2019-01-18

- Source: IACR ePrint 2019/043, "A Generic Attack on Lattice-based Schemes using Decryption Errors with
  Application to ss-ntru-pke", https://eprint.iacr.org/2019/043 (abstract page opened; history line: received
  2019-01-18; licence CC BY). Later merged with ePrint 2018/1089 into the PKC 2019 paper "Decryption Failure
  Attacks on IND-CCA Secure Lattice-Based Schemes"; I read that merged text as Paper II in A. Nilsson's thesis
  (Lund 2023, https://lup.lub.lu.se/search/files/143742917/thesis.pdf, section 7 "A weak-key attack on
  ss-ntru-pke").
- Quoted passage (abstract, CC BY): "The attack is demonstrated in detail on one NIST Post-Quantum Proposal,
  ss-ntru-pke, that is attacked with complexity below the claimed security level."
- Affected set: ss-ntru-pke with N = 1024, q = 2^30 + 2^13 + 1, sigma = 724, the submission's category-5 set
  (thesis copy, Table 2 and section 7.1: the version "targeting the highest security level", 256 bits, NIST-V;
  decryption-failure probability below 2^-80 per the submission). ss-ntru-kem uses the same set. The 443 and 743
  sets are not attacked.
- What it shows (thesis copy, sections 7.2-7.4, paraphrased): an adaptive chosen-ciphertext key recovery that
  uses decryption failures. About 2^63 chosen ciphertexts are sent to each of up to 2^64 public keys; a key with
  two large same-sign coefficients (probability about 2^-64) reveals itself by failing; a second precomputation
  of about 2^216 then yields about 2^10 failures for that key, and lattice reduction recovers it. Stated overall
  cost about 2^217 against the claimed 256-bit classical level (section 7.4). The final lattice-reduction step
  is costed at about 2^181 time with 2^128 memory, or 2^223 with 2^117 memory, which the paper notes is still
  under the claimed level; it is not the bottleneck.
- Security before / after: 256 -> about 217 bits classical (multi-key setting, at most 2^64 queries per key).
  In quantum terms the later paper below restates it as 2^198 claimed -> 2^139.5.
- Run: no. The paper simulates parts of the attack (a simulation repository is named in the thesis copy);
  the full attack is an estimate.
- Proposed row: `nist1-ntruencrypt, 2019-01-18, eprint:2019/043, "Qian Guo, Thomas Johansson, Alexander
  Nilsson", break-theoretical, one-param, 256, 217, no, classical, human, no-change`. Days after submission: 414.
- Why this class: it is an attack below the claimed level that was not run, on a submitted parameter set. The
  setting (one weak key among many, 2^64 queries) is the same kind the ledger already codes `break-theoretical`
  for LEDAcrypt (ePrint 2020/455) and BIKE (ePrint 2023/659).

### Row B: D'Anvers, Rossi, Virdia, 2019-12-04

- Source: IACR ePrint 2019/1399, "(One) failure is not an option: Bootstrapping the search for failures in
  lattice-based encryption schemes" (EUROCRYPT 2020), https://eprint.iacr.org/2019/1399 (abstract page opened:
  received 2019-12-04, licence CC BY). Full text read at
  https://pure.royalholloway.ac.uk/ws/files/37336118/main.pdf, section 7.3 and Tables 5-6.
- Quoted passage (introduction): "it improves over the multitarget attack of Guo et al. [28] on ss-ntru-pke,
  lowering the attack's quantum complexity from 2^139.5 to 2^96.6."
- Table 5 gives the claimed security of ss-ntru-pke as 2^198; Table 6 gives 2^139.5 (Guo et al., multi-target),
  2^139.6 (this paper, single target) and 2^96.6 (this paper, multi-target). Section 7.3 restates the Guo et al.
  attack as at most 2^64 queries on at most 2^64 targets, classical cost 2^216, quantum cost 2^140.
- Run: no (work/query estimates, Figure 9).
- Proposed row: `nist1-ntruencrypt, 2019-12-04, eprint:2019/1399, "Jan-Pieter D'Anvers, Melissa Rossi, Fernando
  Virdia", break-theoretical, one-param, 198, 96.6, no, quantum, human, no-change` (single-target figure 139.6 in
  the note). Days after submission: 734.

### Points the second pass should weigh

- **Timing.** The unit's status date is the merge, 2018-11-30. Row A is 49 days later, Row B about a year later.
  Both attack NTRUEncrypt's own submitted set, which the merged NTRU did not carry over, so they cannot be filed
  under `nist1-ntru`. The task brief says such results count; how the survival table treats an event after a
  merged unit's status date is for the second pass.
- **Not attack-forced.** The merged submission had already dropped the sets with decryption failures and the
  ss-ntru constructions (per the ledger's scheme note; I did not re-open the merger thread). J. Schanck for the NTRU team (pqc-forum, "OFFICIAL COMMENT:
  NTRUEncrypt & NTRU", 2019-05-29, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/j2yEYU_isxo) explains
  the removal by correctness and compactness and does not mention the attack. I found no reply from the
  NTRUEncrypt authors that accepts or disputes it, and no later paper that refutes it. Outcome is `no-change`.
- **Strength.** Row A leaves about 2^217 classical work, far above 2^128; under the ledger's "strong" definition
  neither row is strong on the classical figure. Bernstein's ePrint 2023/1838 does not list NTRUEncrypt as
  broken for the same reason (his test is "below AES-128"). The ledger's test is the claimed level.
- Searched: pqc-forum for "ss-ntru" and "NTRUEncrypt" (16 threads; none reports another attack on the 443 / 743
  / 1024 sets; the 2020-05-05 thread on key reuse concerns round-2 NTRU), IR 8240 section 3.5, Bernstein
  2023/1838 table and section 4.1, web search for decryption-failure and lattice attacks on NTRUEncrypt.
  arXiv 2311.17022 (2023, message recovery with an approximation oracle) is conditional and not a break.

---

## 2. CRYSTALS-Kyber (`nist1-kyber`)

**Verdict: no miss under the audit's rules. One item needs a decision because it is the MATZOV question again,
with a stronger source; three other 2025-2026 items are absent from the ledger and are not severe.**

### 2a. Decision item: Carrier, Meyer-Hilfiger, Shen, Tillich (ePrint 2022/1750, CRYPTO 2025)

- Source: https://eprint.iacr.org/2022/1750, "Assessing the Impact of a Variant of MATZOV's Dual Attack on
  Kyber" (abstract page opened: received 2022-12-20, last of 3 revisions 2025-06-11, "Published by the IACR in
  CRYPTO 2025", licence CC BY). Authors' announcement on the pqc-forum, 2025-04-15, with a reply by L. Ducas the
  same day: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/RsQbm_AQfzs (opened).
- Quoted passage (abstract): "the security levels for Kyber-512/768/1024 are 3.5/11.9/12.3 bits below the NIST
  requirements (143/207/272 bits) in the same nearest-neighbor cost model as in the Kyber submission."
- The abstract also says the analysis does not use the independence assumptions that Ducas and Pulles
  (ePrint 2023/302, the ledger's `claim-refuted` row of 2023-02-28) showed to be flawed, and that it is backed
  by experiments. Not run against Kyber (an estimate).
- Reception (forum thread, paraphrased): Ducas agrees dual attacks should not be dismissed and calls primal and
  dual about level, but argues the costing omits several bits (lattice-reduction slope, sieving overheads, FFT
  precision) and that a few more bits are needed before the levels are convincingly crossed. No reply from NIST
  or from the Kyber team as such appears in the thread.
- Ledger status: no row. Not held under `nist1-dilithium` or Saber either ("1750" does not occur in the ledger).
- Dating: the paper was first received 2022-12-20 and revised three times; the abstract page notes only that
  the current version differs in its title. I could not read the version history (bot check), so I cannot say
  when the "below the NIST requirements" wording first appeared. The first public date of that claim that I
  could verify is the authors' forum post, 2025-04-15.
- Class: under the ledger's documented choice for MATZOV (gate-count shortfall, NIST's position rests on memory
  access cost) this is `estimate-drop`, all-params, and therefore **not a miss**. For Kyber-512 the figure is 143 - 3.5 =
  139.5 bits, against the 151.5 the ledger's MATZOV note takes from the specification. Read literally, "a proposed parameter set shown to fall below its claimed category" fits, and two of
  the reasons recorded for coding MATZOV down do not apply here: the claim is the paper's headline, not a
  sensitivity table, and it does not rest on the refuted heuristic. I recommend adding the row as
  `estimate-drop` for consistency and recording the choice; I do not count it as a miss.

### 2b. Absent from the ledger, not severe

- **M.-X. Luo, arXiv 2605.17412** (v1 2026-05-17, v2 2026-05-25), "Module Lattice Security (Part IV)": claims a
  polynomial-time quantum attack on ML-KEM at the standardized sets (abstract page opened). A published
  analysis (postquantum.com, 2026-05-25, opened) lists errors and reports that D. Apon and T. Espitau confirmed
  fatal flaws the same day on LinkedIn; I could not open those posts. No withdrawal by the author. Under the
  ledger's rule this is a claim row plus a `claim-refuted` row, which cancel in `drop_refuted`. The refutation
  is informal (no paper, no forum thread found). Not a miss; if the second pass does not accept an informal
  refutation, this would stand as an unrefuted claim against all three sets, so it should be looked at.
- **Anthropic, 2026-11-30**, quasi-polynomial quantum algorithms for Module-LWE: the ledger holds this only
  under `nist1-dilithium` (`break-theoretical`, scope `variant`), with a note that it applies equally to
  ML-KEM. There is no matching Kyber row. Scope `variant` either way, so no effect on the analysis.
- **Li, Wang, Wang, ePrint 2026/2166 and 2026/2186** (received 2026-09-23): provable dual-attack costs of 210 /
  300 / 410 bits for ML-KEM-512 / 768 / 1024 (abstract of 2026/2166). Far above the claims. Not an event.
- **NoMod, arXiv 2510.02162** (2025-10-02): recovers sparse secrets in reduced Kyber-like settings. Not the
  submitted sets.

### 2c. Checked, nothing hidden

- FIPS 203 Appendix C (opened): four differences from the round-3 submission (fixed 256-bit shared secret,
  a different Fujisaki-Okamoto variant, the dropped hash of the encapsulation randomness, input checks) and the
  domain separation added after the draft. None is described as correcting a security shortfall.
- IR 8309 section 3.2 and IR 8413 section 4.1.1 (opened): the round-3 increase of the Kyber-512 noise parameter
  "was partly due to a suggestion from the NIST PQC team"; IR 8413 says that in the worst case some sets "may
  fall below their targeted security level in the gate-count model". This is the estimate dispute the ledger
  already holds as `estimate-drop` rows of 2020-05-30 and 2020-12-01; no source shows round-2 Kyber-512 below
  category 1.
- Searched: pqc-forum and web for 2025-2026 claims that ML-KEM-512 misses category 1; IETF TLS list
  (Bernstein, 2025-08-29, restates 2022/1750); CSA research note of 2026-12-02 (no ML-KEM set below category).

---

## 3. NTRU Prime (`nist1-ntru-prime`)

**Verdict: no miss. One borderline, which I recommend rejecting under the "cost-model-only" rule.**

- Borderline: the same parameter sets were given lower categories by the submitters in each round. Round 1:
  the 761 set at category 5 (ledger row of 2018-04-23, `estimate-drop`). Round 2: 653 / 761 / 857 at categories
  2 / 3 / 4 (IR 8309 section 3.8: the sets "target security strength categories 2, 3, and 4" and "whether they
  actually meet their claimed security categories will need to be determined"). Round 3: sntrup653 category 1,
  sntrup761 category 2, sntrup857 category 3 or 2 (round-3 specification of 2020-10-07, section 8, pp. 83-84,
  read as rendered pages at https://ntruprime.cr.yp.to/nist/ntruprime-20201007.pdf; IR 8413 footnote 5 confirms
  that the 857 sets "may belong in either security category 2 or 3").
- No attack is involved. The round-3 specification (section 7.2, p. 80, paraphrased) says the team felt forced
  to put its Core-SVP 2^129 set in category 1 to protect against complaints, while pointing out that round-2
  Kyber was allowed in category 1 with 2^111. It is a dispute about how categories map to Core-SVP, which is
  the category `RESULTS.md` rejected for the NTRU row of IR 8309.
- The round-3 relabelling is not in the ledger's scheme note (which stops at the round-2 labels). Worth a
  sentence there; not a row that changes any analysis.
- Searched: IR 8309 section 3.8, IR 8413 section 4.3.3 (elimination not for a security result), NTRU Prime
  security page (Core-SVP 129 / 153 / 175 for 653 / 761 / 857), pqc-forum, web search for 2023-2026 attacks on
  sntrup. arXiv 2311.17022 (oracle-assisted message recovery, experiments on sntrup sets) is conditional and not
  a break. Nothing found against a submitted set.

---

## 4. FrodoKEM (`nist1-frodokem`)

**Verdict: no miss found.**

- The two rows a reader might want upgraded are Bernstein's multi-ciphertext results (ePrint 2021/912 and
  2022/1580, both `estimate-drop`). They give about 2^88 guesses to break one of 2^40 FrodoKEM-640 ciphertexts;
  AES-128 degrades the same way with 2^40 targets, and Bernstein's own survey (2023/1838, section 4.4, local
  copy) says this does not bring FrodoKEM below AES-128. Correctly not severe.
- The 2020-12-10 comparison bug that left FrodoKEM-976 / 1344 without effective ciphertext checking is an
  implementation finding; excluded by rule.
- Searched: IR 8309 section 3.6 and IR 8413 section 4.3.1 (cryptanalysis history "largely positive", removed
  for performance), pqc-forum thread on decryption failures of 2018-12-20 (about 2^100 queries needed for
  Frodo), web search for 2024-2026 results (only a side-channel paper, arXiv 2409.16107). A Cloud Security Alliance note of 2026-12-02 on the Anthropic
  lattice papers reports no attack on FrodoKEM.

## 5. Three Bears (`nist1-three-bears`)

**Verdict: no miss found.**

- Absent from the ledger, not severe: Vacek and Vaclavek, "Key Mismatch Attack on ThreeBears, Frodo and Round5"
  (ICISC 2020): full key recovery in about 2^11 queries when a key pair of the CPA scheme is reused and the
  attacker learns whether shared keys match. That is misuse of the ephemeral variant, the same kind the ledger
  codes `structural-flaw` for BIKE (2018-07-25), and it is after the unit's status date. Read from a search
  summary and the proceedings listing only.
- pqc-forum (30 threads read as titles and snippets): Bernstein's Galois-group comment (held, 2019-07-04);
  Hamburg, 2018-12-21, in the decryption-failure thread: no feasible failure attack within the claimed class
  below about 2^77 queries. No parameter-level shortfall anywhere.
- Searched also: IR 8240 section 3.9, IR 8309 section 3.17, Bernstein 2023/1838 (pre-quantum Core-SVP 157 for
  the smallest set), web search for attacks on I-MLWE.

## 6. LEDAkem (`nist1-ledakem`)

**Verdict: no miss found.** Bernstein 2023/1838 (section 4.3) counts LEDAkem as broken at about 2^97 by
extension from the LEDAcrypt weak-key attack (ePrint 2020/455). I read the NIST copy of that paper
(https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930254): a text search finds no mention of LEDAkem
or of the round-1 sets; it evaluates LEDAcrypt parameter sets only. Same case as Ouroboros-R in `RESULTS.md`: rejected. The
Xagawa row is a chosen-ciphertext attack on a scheme that claimed only IND-CPA and is correctly not severe.
Searched: the arXiv version of the LEDAkem paper, web search for round-1 parameter attacks, the ledger's
source list for the official comments.

## 7. LAKE (`nist1-lake`) and 8. LOCKER (`nist1-locker`)

**Verdict: no miss found for either.**

- Bernstein 2023/1838 counts both as broken (71 and 93 bits) by taking the ROLLO-I-128 and ROLLO-II-128 figures
  of arXiv 2002.08322 and noting that the smallest round-1 sets are smaller versions of those. I read both
  attack papers as text (arXiv 1910.00810 v1 and 2002.08322 v1): LAKE, LOCKER and Ouroboros-R occur only in the
  bibliographies; every table row is a ROLLO or RQC set. Rejected category (merged successor only).
- A hidden category-drop at the merge was checked and not found: the ROLLO specification of 2020-04-21,
  section 1.2 "Updates between Round 1 and Round 2" (read as text, https://pqc-rollo.org/doc/rollo-specification_2020-04-21.pdf),
  says the round-2 parameters were changed so that the error weight grows with the level, and that for ROLLO-II
  only sets with failure rate below 2^-128 were kept. No attack is given as the reason.
- LOCKER's round-1 sets with higher failure rates: IR 8240 raised failure attacks as an open question; the two
  reaction-attack papers (WCC 2019; ePrint 2019/845, whose abstract names McNie as its case study) do not
  evaluate a LOCKER set. Held in the ledger under ROLLO as `structural-flaw`. Nothing to add.

## 9. QC-MDPC KEM (`nist1-qc-mdpc-kem`)

**Verdict: no miss found.** The submitters' slides (NIST, 2018-04-13, read as text) give three sets with 80 /
128 / 256-bit classical and 58 / 86 / 154-bit quantum claims; no NIST category is stated there. pqc-forum search
for "QC-MDPC KEM" returns three threads, none about security. No paper found that evaluates these sets. (My own comparison,
not sourced: the 128-bit set is close in size to round-1 BIKE level 1.)
The key-reuse (GJS) attack does not apply to the claimed ephemeral use. Medium confidence only because the
submission drew almost no public analysis.

## 10. Post-quantum RSA-Encryption (`nist1-pqrsa-enc`)

**Verdict: no miss found.** pqc-forum search (9 threads). The only technical one is "Time to standardize
PQRSA20?" (2026-10-01, opened): participants trade Toffoli and qubit estimates for Regev-style factoring with
later improvements against a modified pqrsa20; nobody states a cost below a claimed level for a submitted set.
ePrint 2026/2131 (cited in that thread; abstract opened) forges 1024-bit RSA signatures given a raw signing
oracle; it does not concern the encryption submission. Web search found no cryptanalysis of the pqRSA sets.

## 11. Ramstake (`nist1-ramstake`)

**Verdict: no miss found.** One lead, reported so the second pass does not have to rediscover it.

- Lead: Coron and Gini, ePrint 2019/610 (received 2019-06-02; abstract opened; author's slides read as text)
  lower the Beunardeau et al. lattice attack on the AJPS Mersenne problem from O(2^(2h)) to O(2^(1.75h)).
  Ramstake's larger set uses weight w = 128 (M. Tiepelt's thesis, KIT 2018, chapter 4) for a 256-bit classical
  target (project README), which matches 2^(2w). If the improvement carried over unchanged it would give about
  2^224 there, and about 2^112 for the 128-bit set if that set uses w = 64 (my inference, not verified). Neither the
  abstract nor the slides mention Ramstake; the slides describe the attack as against AJPS-2 ciphertext
  indistinguishability. No source evaluates a Ramstake set, and the O-constant is not given. By extension only:
  not a miss.
- Tiepelt's thesis (abstract, paraphrased): decoding-failure attacks work on a weakened variant and do not seem
  to carry over to Ramstake itself. Tiepelt and Szepieniec, ePrint 2019/1027: the Groverized lattice attack
  needs very large quantum memory; no drop.
- pqc-forum (9 threads): the timing attack of 2019-01-06 (held, `side-channel`), a crash on all-zero input
  (2018-06-03, implementation). Nothing else.

## 12. Ding Key Exchange (`nist1-ding-key-exchange`)

**Verdict: no miss found.**

- ePrint 2019/030 (abstract page opened): marked withdrawn 2019-01-21; it targets the reusable-key variant.
  Rejected category twice over (withdrawn; variant).
- Bernstein 2023/1838 section 4.1 (local copy) quotes a pre-quantum Core-SVP of 2^99 for the smallest Ding set
  from the 2018 "estimate all the schemes" table, lower than Kyber's, and does not count it as broken. A
  cost-model shortfall with no attack: rejected category. The ledger has no row for it; an `estimate-drop` row
  dated 2018 would match how NTRU Prime's is held, and would change nothing.
- pqc-forum (5 threads): patents, benchmarks, and Bernstein's 2020-07-07 remark that the submission did not
  consider hybrid attacks (no cost given). Bernstein, 2018-12-20, cites a failure rate of 2^-60 for the scheme;
  the scheme is ephemeral-only and nobody builds an attack on it.
- Key-reuse attacks on Ding-style exchanges (Ding, Fluhrer, Saraswathy, ePrint 2017/1185, and later work)
  concern reused keys, which the submission excludes.

---

## Rows the ledger lacks that are not severe (for completeness)

| Unit | Date | Source | What | Class it would take |
|---|---|---|---|---|
| Kyber | 2025-04-15 | ePrint 2022/1750 (rev.), pqc-forum RsQbm_AQfzs | Dual attack, 3.5 / 11.9 / 12.3 bits under the gate thresholds | `estimate-drop` (see 2a) |
| Kyber | 2026-05-17 / 2026-05-25 | arXiv 2605.17412; postquantum.com analysis | Claimed polynomial quantum attack; informally refuted | claim + `claim-refuted` |
| Kyber | 2026-11-30 | Anthropic formal-math papers | Held under Dilithium only | `break-theoretical`, variant |
| NTRU Prime | 2020-10-07 | Round-3 specification, section 8 | Categories lowered by one for 653 / 761 / 857 | note only |
| Three Bears | 2020-12 | Vacek, Vaclavek, ICISC 2020 | Key-mismatch attack under key reuse | `structural-flaw` |
| Ding Key Exchange | 2018 | "Estimate all the schemes" table via Bernstein 2023/1838 | Core-SVP 2^99 for the category-1 set | `estimate-drop` |
