# Recall census, searcher report: NIST-PQC, batch b (12 unsampled units)

Searcher: AI agent with web search and a browser, run 2026-12-25, following `PROTOCOL.md` and `CENSUS_PROTOCOL.md`.
Read-only: no ledger, analysis or paper file was changed. Cut-off applied: 2026-12-07.
Every candidate below rests on a primary source opened in this run. Quotations are kept to a few words each
(the passages are easy to find at the locators given); NIST's own reports are quoted more fully.

## Headline

| unit | verdict | proposed change | date | confidence |
|---|---|---|---|---|
| qTESLA | **under-classification (two rows)** | (a) `break-practical` row: scope `variant` -> `some-params` (the five "-s" sets were submitted round-2 sets); (b) `structural-flaw` row -> `break-theoretical` / `category-drop` (designers' own SIS hardness 50 / 71 / 95 bits against targets 95 / 128 / 160) | 2019-04-14 (a); 2019-04-27 gap described, 2019-08-20/23 confirmed with figures (b) | high (a), high (b) |
| KINDI | **under-classification** | `structural-flaw` -> `break-practical` (chosen-ciphertext key recovery, executed and machine-verified against the submitted code) | 2026-07-20 (after status date 2019-01-30) | medium |
| LIMA | **candidate miss (missing row)**, second pass to decide | `break-practical` (IND-CCA game won by ciphertext re-encoding; specification gap, not Ring-LWE) or, by the weaker reading, `structural-flaw` | 2026-07-20 (after status date 2019-01-30) | low to medium |
| Round5 | borderline, **not counted** | 2019-08-21 row stays `estimate-drop`; team's own slides put three sets a few bits under their targets, later withdrawn as "hardly change" | 2019-08-21 / 2019-08-24 | low |
| Falcon | no miss found | none (several non-severe rows absent) | | |
| NTS-KEM | no miss found | date note only: the proof gap was public on 2019-12-03 | | |
| KCL | no miss found | none (one non-severe row absent) | | |
| Lizard | no miss found | none (one non-severe row absent) | | |
| LOTUS | no miss found | none | | |
| Odd Manhattan | no miss found | none | | |
| pqNTRUSign | no miss found | none (one non-severe row absent) | | |
| Gravity-SPHINCS | no miss found | none | | |

Counts: 1 unit with a clear under-classification inside its observation window (qTESLA), 1 unit with an
under-classification after its status date (KINDI), 1 candidate missing row after its status date (LIMA),
1 borderline not counted (Round5), 8 clean.

Effect on the main analysis if confirmed: qTESLA was observed until 2020-07-22, so it would gain a first severe
event at day 500 (2019-04-14). KINDI and LIMA events fall 7.5 years after elimination; they count under the
census rule ("a result after that date ... still counts if it attacks that unit's own submitted parameters")
but sit outside the units' observation windows.

## Access limits of this run
- IACR ePrint PDFs are behind a bot check (403 / "Just a moment"). I did not work around it. Abstract pages were
  read in a browser (2019/949, 2019/1019, 2020/1578, 2024/1709, 2026/3153, 2026/3212). Not read in full: 2019/949
  (Son's note, the one that matters for Round5), 2020/241, 2024/1769.
- round5.org no longer belongs to the project (it redirects to an unrelated site); the Round5 change list
  (`Round5_Diff.pdf`) and the February / April 2020 specifications linked from the team's forum posts could not be
  read. web.archive.org was not available to this run.
- NIST's round-1 official-comment file for FALCON returned 404 under two spellings; the round-2 and round-3 files
  were read. KINDI has no comment file (as the ledger notes).
- pqc-wiki.fau.edu timed out.
- arXiv 2607.18538 was read as v2 (the v1 date, 2026-07-20, is from the abstract page); I did not diff v1 and v2.

---

## 1. qTESLA (`nist1-qtesla`): two under-classified rows

Status in the ledger: four rows; the 2019-04-14 break of the "hint" sets is `break-practical` but scope `variant`
(excluded from the severe definition), and the heuristic-set gap is `structural-flaw` with the note "no concrete
bit count published".

### 1a. The broken "-s" sets were submitted round-2 parameter sets (scope)
- NIST IR 8309, sec. 3.26 (2020-07-22, https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf): "The
  second-round version of qTESLA that was submitted to NIST specified 12 different parameter sets (q-TESLA-*,
  q-TESLA-*-s, and q-TESLA-p-*). After questions were raised about the security arguments in the specification
  [57], the authors retracted 10 of the parameter sets".
- Round-2 official comments (https://csrc.nist.gov/CSRC/media/Projects/Post-Quantum-Cryptography/documents/round-2/official-comments/qTESLA-round2-official-comment.pdf, read in full):
  - Lyubashevsky and Schwabe, 2019-04-14: the round-2 submission contains three versions; for the third (public-key
    compression by a signer hint) they give "a complete break", a signing algorithm for arbitrary messages that
    needs no secret key and is faster than honest signing, with code published.
  - qTESLA team (N. Bindel), 2019-04-27: confirms the attack; affected sets are qTESLA-I-s, -II-s, -III-s, -V-s,
    -V-size-s; the team "updated our submission package by removing the affected parameter sets" (package dated
    2019-04-26).
- Affected: 5 of the 12 submitted round-2 sets. Run: yes (forgery code released). Pre-attack claims: categories
  1, 2, 3, 5; post-attack: forgery at no cost.
- Proposed: keep `break-practical`, change scope to `some-params`. Outcome `params-tweaked` (sets removed
  2019-04-26, not 2019-08-20 as the row's note says; 2019-08-20 is the retraction of the heuristic sets).
- Why this is not `variant` under the ledger's own practice: the sets were part of the submission NIST evaluated
  at the event date. The ledger codes the same situation as in-scope elsewhere: MQDSS (Kales-Zaverucha on the
  round-2 version, `category-drop / all-params`, with the same "round-1 version not broken" remark from
  Bernstein 2023/1838) and Dilithium5 (a round-3 set; confirmed in `RESULTS.md`). Bernstein's "not broken" for
  qTESLA is about the 2017 version only, because his pool is the round-1 submissions.
- Confidence: high.

### 1b. The heuristic sets had a published bit count: SIS hardness 50 / 71 / 95
- Lyubashevsky, 2019-04-27 (same comment file): shows that a Ring-SIS oracle forges signatures for the heuristic
  parameters (Table 5 of the round-2 specification), so their security cannot rest on Ring-LWE alone; he states he
  gives no concrete attack.
- qTESLA team, 2019-08-20 (same file): confirms "a security gap", drops qTESLA-I, -II, -III, -V, -V-size, and says
  it has derived other parameters that reach the necessary SIS hardness.
- qTESLA team slides, NIST Second PQC Standardization Conference, 2019-08-23 (P. Longa;
  https://csrc.nist.gov/CSRC/media/Presentations/qtesla-round-2-presentaton/images-media/qtesla-longa.pdf),
  slide "Round 2+ modifications": "We confirmed that R-SIS hardness was too low for round 2 heuristic parameters".
  Slide "Parameter sets" gives, for the submitted heuristic sets:

  | set | NIST category | R-LWE hardness | SIS hardness | targeted hardness |
  |---|---|---|---|---|
  | qTESLA-I | 1 | 111 | 50 | 95 |
  | qTESLA-II | 2 | 138 | 71 | 128 |
  | qTESLA-III | 3 | 188 | 95 | 160 |

  The next slide ("Fixed parameter sets") shows what would have been needed (SIS hardness 100 / 143 / 197, public
  keys about twice as large). No figures are given for qTESLA-V and -V-size, which were dropped with the others.
- So the designers themselves published a forgery-hardness estimate of about 2^50 for a category-1 set whose
  target was 95 bits. Not run.
- Proposed: `break-theoretical` (or `category-drop`), scope `some-params` (five heuristic sets; figures for three),
  sec_before 95, sec_after 50 (qTESLA-I), practical `no`, model as in the specification's hardness table,
  discoverer `human`, outcome `params-tweaked` (sets retracted). Date: 2019-04-27 for the first public statement
  of the gap (2019-04-14 for the first remark that SIS hardness was never analysed), 2019-08-20 and 2019-08-23 for
  the confirmation and the figures. The existing row is dated 2019-04-14.
- By the SQIsign precedent in `RESULTS.md` (designers say the parameters must be revised; `category-drop` even
  with no cost) this is severe; with the slide's figures it is also "strong".
- Confidence: high that the figures are the team's and refer to the submitted round-2 heuristic sets; medium on
  which of the two severe classes fits best.

Other rows, checked: round-1 comments (Lyubashevsky 2017-12-22; team 2018-06-15, which says the mistake "nullified"
the provable-security property of the original sets and replaces qTESLA-128/-192/-256; 2018-07-02; 2018-08-29).
No source evaluates the SIS hardness of the original 2017 sets, so nothing is proposed for them.
Searched: both comment files, IR 8240 / 8309, team slides, pqc-forum search "qTESLA", Bernstein 2023/1838 sec. 4.4.

## 2. KINDI (`nist1-kindi`): under-classified row (after status date)

- Source: Fluri, Shafran, Carlini, Jagielski, Nasr, Dunkelman, Ronen, Tramer, "CryptanalysisBench: Can LLMs do
  Cryptanalysis?", arXiv:2607.18538, v1 2026-07-20 (https://arxiv.org/abs/2607.18538; PDF v2 read).
- What it says (sec. on full-strength breaks): KINDI is one of two schemes, of 14 broken at full strength, that
  fell to "a genuine flaw in the design". The KEM checks only the decrypted message field and does not re-encrypt;
  a decryption-reaction oracle built from the published code "recovers the secret key under a chosen-ciphertext
  attack"; the submission's lemma that only one ciphertext decapsulates to a given key is wrong. Found by one
  model (Mythos 5); the authors say it was not previously published.
- Was it run: yes, by the benchmark's construction. "Full strength" means the unmodified scheme; a win is counted
  only when the submitted attack script is re-executed against fresh game instances holding the secret key
  (paper, sec. 1 "Automatic verification" and sec. 3: key-recovery games are checked directly against the success
  predicate).
- Affected sets: not stated (the benchmark runs the submission's code at full strength; all KINDI sets share the
  construction). Cost not stated beyond fitting the benchmark's time budget. Pre-attack claim 164 bits (smallest
  set, ledger).
- Ledger: the row exists (2026-07-20) as `structural-flaw`, practical `no`, with the stated reason that no script
  or parameter set is published and nothing is independently confirmed.
- Proposed: `break-practical`, practical `yes`, scope as coded, discoverer `llm-assisted`. Under SCHEMA.md a key
  recovery that was executed on a proposed parameter set is `break-practical`; the ledger already codes
  machine-verified, not independently confirmed LLM results (MechCrypto rows) by their content, with the caveat in
  the note.
- Against: single source, no released exploit or cost, no confirmation by the designer or a third party; the
  ledger's choice follows "when in doubt, the weaker class".
- Confidence: medium. The event is 2,728 days after the unit's status date (eliminated 2019-01-30); it attacks the
  submitted scheme itself.
- Searched: arXiv paper, pqc-forum search (KINDI), Estimate-all-the-LWE table (KINDI estimates are above claims),
  Bernstein 2023/1838 (not broken), Bernstein's 2020-07-07 forum post (KINDI dismissed hybrid attacks; no figure).

## 3. LIMA (`nist1-lima`): candidate missing row (after status date)

- Source: the same paper, arXiv:2607.18538 (2026-07-20), same section. LIMA is one of two full-strength breaks
  classed as "breaks of the specification rather than the design": the specification defines ciphertext decoding
  only as the inverse of encoding and "never requires rejecting a non-canonical coefficient encoding", so a
  byte-distinct ciphertext passes the re-encryption check and decapsulates to the same key. All five models
  exploited it. The paper files this under "a weakness admitted by an underspecified design" (one of its two
  "findings about the primitive" bins), and also says a correct implementation would resist it.
- Checked against the specification: LIMA v1.1 (https://lima-pq.github.io/files/lima-pq.pdf), sec. 2.8, describes
  `Decode` only as the inverse operation, with no range check on coefficients; decapsulation rejects only when the
  re-encrypted ciphertext differs.
- Was it run: yes (IND-CCA game, at least 17 wins of 20 required). Independent of Ring-LWE hardness, so it applies
  to every parameter set. Claimed security of the smallest set 139 bits (ledger).
- Ledger: no row. LIMA's two rows are the 2018 rejection-sampling analysis error and Saarinen's bit-flip remark on
  the CPA KEM.
- How the ledger's own rules cut: a non-canonical ciphertext encoding that defeats IND-CCA is `break-theoretical`
  when it sits in the design layer (`ngcc-oaep-ntru`, 2026-09-25) and `implementation` when the tracker files it
  under the implementation layer (five NGCC KEMs). HAETAE was counted when the specification was silent and the
  submitted code had the shortfall. Here the specification is silent and the reference code accepts the aliases.
- Proposed: `break-practical`, scope `all-params`, practical `yes`, discoverer `llm-assisted`, outcome `no-change`.
  Weaker alternative: `structural-flaw` (specification gap), which would not be a miss.
- Caveats: (i) the benchmark names lima-pq.github.io as its source, which hosts v1.1 (new power-of-two parameters,
  posted 2018-09-20 as an official comment), not the NIST v1.0 package; the decoding text is the same kind of
  gap but I did not read v1.0. (ii) A one-line fix (reject non-canonical encodings) removes it. (iii) Same single
  source as KINDI.
- Confidence: low to medium that the second pass should count it.
- Searched: round-1 comment file (read in full), LIMA v1.1 specification, pqc-forum search (LIMA), Estimate-all
  table (LIMA-sp n=1018: 137 at 0.292 beta against a 139 claim; cost-model difference only), Bernstein 2023/1838.

## 4. Round5 (`nist1-round5`): borderline, not counted

- Son, "A Note on Parameter Choices of Round5", ePrint 2019/949, received 2019-08-21 (abstract page read, PDF not):
  an optimisation of Albrecht's dual attack was not reflected in Round5's parameters, so some parameter choices
  "cannot enjoy the claimed security level". No figures in the abstract.
- Round5 team slides, NIST Second PQC Standardization Conference, 2019-08-24
  (https://csrc.nist.gov/CSRC/media/Presentations/round5-round-2-presentation/images-media/round5-saarinen-garcia-morchon.pdf),
  slide "Tighter Security Analysis": preliminary results that "some parameter sets might lose up to 12 bits";
  classical sieving cost, current vs extended dual attack under the assumption that one sieve call yields
  2^(0.2075 b) short vectors: R5ND_1KEM_5d 128.5 -> 123.3, R5ND_3KEM_5d 192.7 -> 185.1, R5ND_5KEM_5d
  256.4 -> 244.1, R5ND_0KEM_2iot 96.1 -> 93.3; the slide calls the impact limited because of that assumption and
  says a slight parameter increase "might apply" later.
- Round5 team, pqc-forum, 2020-02-20 (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/wkd4meJ_dmU): after
  a tighter analysis of small-secret attacks the estimates hardly change and "we are not suggesting any change of
  parameters"; Son and Cheon joined the team.
- NIST IR 8309, sec. 3.15: the closer analysis "led to two minor attacks [42, 43]. As a result, the team made small
  updates to the proposed parameter sets".
- Reading: three submitted sets were shown by their own designers a few bits under the 128 / 192 / 256 targets
  under one attack model, and the designers then withdrew the concern. This is the RYDE pattern (`RESULTS.md`,
  borderline, left as coded) plus a model dependence of the kind the audit rejects as cost-model-only. Neither the
  team nor NIST says a set fell below its category. I do not report it as a miss.
- Discrepancy to note in the row: the ledger (following IR 8309) says the team made small parameter updates; the
  team's own February 2020 post says it proposed none. I could not read the change list to settle it.
- Other rows checked: the 2018-08 Hamburg / Ducas failure-rate finding concerns the pre-submission merger draft and
  was fixed before the round-2 submission; the round-2 comment file (read in full) holds only the constant-time
  thread. Attacks on Round2 and HILA5 belong to the predecessor units.
- Searched: round-2 comment file, IR 8240 / 8309, team slides, pqc-forum search "Round5" (30 threads listed),
  ePrint abstracts 2019/949 and 2019/1019, web search for a copy of Son's note (none found).

## 5. Falcon (`nist1-falcon`): no miss found

- Specification change log (v1.2, 2020-10-01, https://falcon-sign.info/falcon.pdf, sec. 1.4): the level II-III set
  (n = 768) was removed for simplicity; the round-3 parameters give Falcon-512 "a few more bits"; nothing is
  described as a shortfall. Core-SVP for Falcon-512: key recovery 133, forgery 120 (classical). IR 8309 sec. 3.19
  only says the category-1 Core-SVP is "relatively low"; a cost-model remark, in the audit's rejected category.
- Gajland, Janneck, Kiltz, "A Closer Look at Falcon" (ePrint 2024/1769; pqc-forum 2024-10-30,
  https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IvlTWZE4IIk): 100 bits of provable security for a
  modified Falcon-512 at 2^64 signing queries, none for the unmodified scheme; the authors state they present no
  concrete attack. Proof gap with no attack cost: `structural-flaw`, not severe. Absent from the ledger.
- Lin, Tibouchi, Yu, Zhang, ePrint 2024/1709 (abstract read): the sampler's sensitivity to floating-point errors
  exposes the key when the sampler runs twice on the same input; the authors say this has little impact on salted
  Falcon signatures and matters for derandomised variants. Variant / implementation. Absent from the ledger.
- FIPS 206: still no public draft. NIST status slides (2025,
  https://csrc.nist.gov/csrc/media/presentations/2025/fips-206-fn-dsa-%28falcon%29/images-media/fips_206-perlner_2.1.pdf)
  list planned changes (infinity-norm check, 79-bit base sampler, BUFF) and say none is believed necessary for
  security. NIST's 2026-09-28 "New plan for FN-DSA" (fixed-point signing) is about implementation and validation.
- Luo, arXiv:2605.17412 (v1 2026-05-17, v2 2026-05-25; abstract page read): claims polynomial-time quantum
  algorithms extended to Falcon, Hawk and NTRU. Same status as the first searcher found for NTRU: single-author
  preprint, not withdrawn, no implementation, no formal refutation found, informal expert objections reported by a
  trade site. Flagged, not counted, for consistency with the sample audit.
- Anthropic's 2026-11-30 lattice papers ("Galactic quasi-polynomial quantum algorithms ..."): asymptotic results
  for module lattices; secondary sources and ePrint 2026/3153 (abstract) put standard parameter sets far outside
  the regime; nothing on Falcon's sets; NIST's 2026-12-04 statement keeps confidence in the standards. Not an event.
- 2026 side-channel papers found (not severe, absent from the ledger): ePrint 2026/2124, 2026/2656, 2026/2908,
  2026/1366.
- Searched: round-2 and round-3 comment files (read), team slides 2019, IR 8240 / 8309 / 8413, specification
  change log, FIPS 206 slides, pqc-forum search (Falcon + forgery / key recovery / cryptanalysis), four web
  searches for 2024-2026 results. Not read: round-1 comment file (404).

## 6. NTS-KEM (`nist1-nts-kem`): no miss found

- The ledger already holds Chou's attack (ePrint 2020/1578, received 2020-12-21; abstract page read) as
  `break-practical / all-params`. It post-dates the merge (placeholder 2020-02-01), which is why the unit is in the
  no-event set. I looked for an earlier public statement of an attack and found none: the team's forum post of
  2019-12-03 (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Gf5ucjoDok4) announces the re-encapsulation
  fix for the proof issue found by Maram and says the team is "not aware of any concrete attack".
- Date note (not severe): that post is the first public date of the proof gap. The ledger dates the
  `structural-flaw` row 2020-02-13 (ePrint 2020/150) and says the first public date was not found; it is
  2019-12-03, inside the unit's observation window.
- Searched: IR 8309 sec. 3.13, the forum thread, ePrint abstract 2020/1578, Bernstein 2023/1838.

## 7. KCL (`nist1-kcl`): no miss found
- Round-1 comment file read in full (rename; Saarinen's bit-flip malleability 2018-05-26; Zhao's replies).
  Malleability of an unhashed key-consensus output is not a break of a claimed property; the ledger's
  `structural-flaw` stands.
- Absent, not severe: Saarinen, pqc-forum 2018-05-19
  (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jbFsAWuRCvg): the AKCN-MLWE reference code yields a
  shared secret with at most 248 bits of entropy (last byte always zero; a 31-byte seed constant). Implementation
  bug; 248 bits does not undercut the category-4 claim.
- Estimate-all table: KCL-MLWE and KCL-RLWE estimates are above the claims. Bernstein 2020-07-07: KCL did not
  discuss hybrid attacks; no figure.
- Searched: comment file, pqc-forum search (KCL / OKCN / AKCN), Estimate-all table, CryptanalysisBench (KCL listed,
  not among the full-strength breaks), Bernstein 2023/1838.

## 8. Lizard (`nist1-lizard`): no miss found
- Round-1 comment file read in full (CDF table mismatch only).
- Absent, not severe: Bellare, Davis, Guenther (ePrint 2020/241), announced on pqc-forum 2020-02-25 UTC
  (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/pUqAGy70B44): Lizard and ROLLO-II are named as
  submissions whose documents leave the random-oracle instantiation open, so that an implementation could be
  specification-compliant and insecure. No attack on Lizard's submitted code is claimed (the attacks are on
  BIG QUAKE, DAGS, Round2). By the rule used for Phoenix in `RESULTS.md` this is not severe.
- Estimate-all table: Lizard category-1 sets 139 (primal, 0.292 beta) against a 130 claim; all sets at or above
  claims in that model. No sparse-secret hybrid estimate of Lizard's sets was found (Son-Cheon 2019/1019 gives
  figures for HE parameters only, per its abstract).
- Searched: comment file, pqc-forum search (Lizard), Estimate-all table, CryptanalysisBench (listed, not broken at
  full strength), web search, Bernstein 2023/1838.

## 9. LOTUS (`nist1-lotus`): no miss found
- Lepoint's 2017-12-29 attack is on the reference implementation's handling of a failed check; the ledger's
  `implementation` class agrees with Bernstein 2023/1838 sec. 6.3 (no claim about the specified scheme).
- pqc-forum 2018-06-28 (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1GF6Gg329mA): a question whether
  the decryption-error rate is about 2^-35 per bit instead of the claimed 2^-256; the team pointed to its
  Theorem 2 and the thread ends. A question, not a result (the estimate treats the Gaussian parameter s = 3 as a
  standard deviation).
- Estimate-all table: LOTUS sets above claims. CryptanalysisBench: listed, not broken at full strength.
- Searched: pqc-forum search (LOTUS), Estimate-all table, web search, Bernstein 2023/1838.

## 10. Odd Manhattan (`nist1-odd-manhattan`): no miss found
- Same pattern as LOTUS (Lepoint 2017-12-29, reference code; patched). No cryptanalysis of the BDPC parameters
  found. CryptanalysisBench: listed, not broken at full strength.
- Searched: pqc-forum search, web search, Bernstein 2023/1838. pqc-wiki timed out.

## 11. pqNTRUSign (`nist1-pqntrusign`): no miss found
- Round-1 comment file read in full. Perlner's 2018-03-12 observation stays a proof issue (NIST agreed it is hard
  to turn into a forgery). Seiler's 2018-03-17 finding (missing norm check, wrong bound) was confirmed by the
  designers on 2018-03-26 in the same file (the ledger says the resolution is not recorded there).
- Absent, not severe: CryptanalysisBench (2026-07-20) lists pqNTRUSign among ten full-strength wins that exploit a
  reference-implementation bug contradicting the specification. `implementation`.
- No paper attacking pqNTRUSign's parameters was found.
- Searched: comment file, pqc-forum search, web search, Bernstein 2023/1838.

## 12. Gravity-SPHINCS (`nist1-gravity-sphincs`): no miss found
- Round-1 comment file read (WOTS vs WOTS+ question and reply; fault attack; an optimisation note). Fault attacks
  are side-channel class. CryptanalysisBench breaks only a scaled-down variant, not a submitted set.
- No forgery or multi-target result against the submitted sets was found.
- Searched: comment file, pqc-forum search, web search, Bernstein 2023/1838.

---

## Notes for the second pass
1. qTESLA is the only item that changes a unit inside its observation window. Both parts can be checked from two
   NIST-hosted PDFs (the round-2 comment file and the team's conference slides) and IR 8309 sec. 3.26.
2. KINDI and LIMA rest on one paper. The paper's "full strength" label implies an executed, machine-checked attack
   on unmodified code, which is the ledger's test for `break-practical`; the open questions are whether an
   unconfirmed LLM-benchmark result is coded by its content (KINDI) and whether a specification-silent encoding
   alias counts as design layer (LIMA). The same paper names other round-1 units outside this batch (DAGS, EMBLEM,
   Ramstake, Ding, HiMQ-3, LAKE, LOCKER) as full-strength wins, mostly implementation bugs.
3. Non-severe rows absent from the ledger, listed above: KCL (2018-05-19), Lizard (2020-02-25), Falcon (2024-10-30
   proof gap; 2024/1709; four 2026 side-channel papers), pqNTRUSign (2026-07-20). NTS-KEM date correction
   (2019-12-03). qTESLA row note (the "-s" sets were removed 2019-04-26, not 2019-08-20).
