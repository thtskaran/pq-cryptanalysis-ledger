# Recall audit, searcher report: NIST-PQC (12 sampled units)

Searcher: AI agent with web search, run 2026-12-25, following `PROTOCOL.md`. Read-only: no ledger file was changed.
Cut-off applied: 2026-12-07. Every candidate below has a primary source that was opened and read in this run.

## Headline

| | count | schemes |
|---|---|---|
| Candidate miss (severe event absent from the ledger) | **1** | CRYSTALS-DILITHIUM |
| Candidate under-classification (existing row, weaker class) | **1**, low to medium confidence | NTRU (merged) |
| No miss found | 10 | the rest |

Other things the second pass should look at, none of which I count as a miss:
- two existing severe rows (BIG QUAKE, Round2; eprint 2020/241) are coded `break-theoretical / practical=no`, but the authors state the attacks were implemented: they are `break-practical`;
- the MATZOV rows of Dilithium and SABER (a deliberate, documented class choice; borderline);
- an unverified 2026 arXiv claim of a polynomial-time quantum break that names the NTRU-HPS/HRSS parameter sets (also ML-KEM and Falcon, outside this sample);
- Ouroboros-R: Bernstein 2023/1838 counts it as broken by extension from ROLLO-III; no primary result on a round-1 parameter set exists.

## Access limits of this run (stated so the second pass knows what was not read)
- IACR ePrint PDFs are behind a bot check. I did not work around it. ePrint abstract pages were read in a browser; full texts were read only where a copy exists elsewhere (arXiv, NIST, NSF PAR, author pages, the local copy `notes/sources/bernstein-qrcsp-2023.txt`).
- `NewHope-round2-official-comment.pdf` is over the fetch size limit; I read the pqc-forum thread list for NewHope instead.
- The MATZOV PDF on Zenodo and the Titanium project page (Monash) did not respond. `iacr.org/archive` PDFs returned 403.
- SAFEcrypto "PQC lounge" has an expired certificate; its round-1 notes were read second-hand through Bernstein 2023/1838 sec. 6.3, which goes through them scheme by scheme.

---

## 1. BIG QUAKE (`nist1-big-quake`)
**Verdict: no miss found.** One class correction inside the severe classes.

- Class correction (not a miss): the 2020-02-25 row (eprint:2020/241, Bellare, Davis, Günther) is `break-theoretical`, `practical=no`, with the note that no run was reported. The authors' pqc-forum announcement of the same day says the attacks on BIG QUAKE, DAGS and Round2 were all implemented against the reference implementations at the lowest-security parameter sets. Source: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/pUqAGy70B44/m/eJANp2c3AgAJ (Hannah Davis, 2020-02-25 UTC). Proposed: `break-practical`, `practical=yes`. The row is after the unit's status date (2019-01-30), so the main analysis is unaffected; any "practical only" variant is.
- Not in the ledger, not severe: a fault attack on Niederreiter with binary irreducible Goppa codes that names BIG QUAKE as vulnerable (arXiv:2002.01455, 2020). Side-channel class.
- Searched: NIST round-1 page (no comment file exists for BIG QUAKE), pqc-forum search "BIG QUAKE", Bernstein 2023/1838 sec. 4.2-4.4 and table, IR 8240, web search for structural attacks on quasi-cyclic Goppa codes after 2017.

## 2. CRYSTALS-DILITHIUM (`nist1-dilithium`)
**Verdict: candidate miss.**

**Candidate: Dilithium5 of the round-3 submission met only category 4, not its claimed category 5.**
- Sources (all opened):
  - pqc-forum, "ROUND 3 OFFICIAL COMMENT: CRYSTALS-DILITHIUM", Vadim Lyubashevsky for the Dilithium team: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BjfjRMIdnhM/m/W7kkVOFDBAAJ (also the second message in https://csrc.nist.gov/CSRC/media/Projects/post-quantum-cryptography/documents/round-3/official-comments/CRYSTALS-DILITHIUM-round3-official-comment.pdf).
  - FIPS 204 (2024-08-13), Appendix D.1: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf . NIST describes the change of the message representative from 384 to 512 bits as correcting a security flaw of the third-round submission, under which the category-5 parameters "could only meet category 4", and cites the forum post above as its reference [32].
  - Round-3 specification v3.0 (https://pq-crystals.org/dilithium/data/dilithium-specification-round3.pdf): CRH maps to 384 bits and line 10 of the signing algorithm sets mu = CRH(tr || M) in {0,1}^384, for all three sets including the level-5 one. Specification v3.1 of 2021-02-08 (https://pq-crystals.org/dilithium/data/dilithium-specification-round3-20210208.pdf) has mu in {0,1}^512.
- Date: 2021-02-08 (header of the message in NIST's comment file: Monday 8 February 2021, 4:35 PM; the post says NIST told the team the Friday before, 2021-02-05, which was not public).
- Authors: found by the NIST PQC team (the post names Dustin Moody and the NIST team); disclosed by Lyubashevsky for the Dilithium team.
- What it shows: a generic collision on the 384-bit message digest costs about 2^192 hash evaluations and gives a chosen-message forgery (have M signed, present the signature for the colliding M'). That is the effort level that defines category 4 (collision on a 384-bit hash), below category 5 (AES-256 key search). Affected: Dilithium5 only; Dilithium2 and Dilithium3 are unaffected. The team's post says 384 bits was enough for level 3, the round-2 maximum, and that level 5 needs 512; code, spec and KATs were changed the same day.
- Proposed coding: `category-drop`, scope `one-param`, sec_before 256, sec_after 192, practical `no`, model `classical`, discoverer `human`, outcome `fixed` (or `params-tweaked`), source the forum URL, days_after_submission 1166.
- Why it is not covered: none of the eight ledger rows for the unit mentions it (they are the 2018 randomness bug, two side-channel rows, two dual-attack estimate rows, the 2023 refutation, and the 2026-11-30 variant row).
- Confidence: **high** that the event is real, public, dated and correctly attributed. **Medium to high** that it is `category-drop` under SCHEMA.md: NIST's own wording is that a submitted parameter set claimed for category 5 met only category 4. Points the second pass may weigh against: (i) it is a hash-length flaw in the specification, fixed at once, not a new cryptanalytic technique (it is in the specification, though, so not an `implementation` event); (ii) the forum post itself gives no cost, the collision attack is named only in FIPS 204; (iii) Dilithium5 entered in round 3, so the affected set is not a round-1 set. It was the current submitted version of the same unit at the event date, so scope is not `variant`.
- Effect if confirmed: Dilithium is not censored before 2026-12-07, so this would give the unit a first severe event at day 1166 in the all-severe definition.

**Borderline, existing row, not reported as a clear under-classification:** the 2022-04-04 row (MATZOV, doi:10.5281/zenodo.6412487) is `estimate-drop / some-params`. The authors announced the result on pqc-forum as bringing Kyber, Saber and Dilithium below the required threshold (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Fm4cDfsx65s), and IR 8413 sec. 4.4.1 says two of the three Dilithium sets fall slightly below their targets when memory-access cost is not counted. The ledger's note gives the cost-model caveat as the reason for the weaker class, SCHEMA.md says to pick the weaker class when in doubt, the same rule is applied to Kyber and SABER, and the analysis was later partly refuted (eprint 2023/302, already a row). I read this as a documented judgment call, not a clear miss. Confidence that it should be severe: low.

Checked and rejected:
- eprint:2026/2258 (Cid, Elkouss, Goulão, 2026-09-29): key recovery on round-1 and round-2 Dilithium in the Q2 model (signer queried in superposition). Outside the claimed security model (classical signing queries), so not below a claimed level. Not in the ledger; would be a non-severe row.
- FIPS 204 Appendix D.2: the challenge hash was lengthened for ML-DSA-65/87 to secure "beyond unforgeability" properties, which the submission did not claim; the draft-standard hint-unpacking omission (2024) concerns the FIPS draft text, not a submitted parameter set.
- Bernstein, "Exploiting ML-DSA bugs" (2026-06-01, https://cr.yp.to/papers.html#mldsa): implementation-bug exploitation; title and secondary descriptions only, PDF not read. Implementation class.
- Luo, arXiv:2605.17412 (see NTRU below): ML-DSA is mentioned in one sentence, with no parameter table and no claimed break.
- IR 8309 sec. 3.18: Dilithium had the lowest Core-SVP of the lattice schemes still in the process; a remark, not a category finding.
- Searched: round-1, round-2 and round-3 official comment files (read in full), IR 8240/8309/8413, FIPS 204 App. D, both round-3 spec versions, Bernstein 2023/1838, ePrint abstracts 2023/302, 2023/1850, 2023/1508, 2026/279, web searches for 2024-2026 ML-DSA cryptanalysis.

## 3. DualModeMS (`nist1-dualmodems`)
**Verdict: no miss found.**
- The inner layer is HFEv-, and the Tao-Petzoldt-Ding key recovery (eprint:2020/1424, 2020-11-15; CRYPTO 2021) is generic for HFEv-. Neither the CRYPTO 2021 paper nor Baena et al., "Improving Support-Minors rank attacks: applications to GeMSS and Rainbow" (eprint:2021/1677; CRYPTO 2022) mentions DualModeMS (full texts read at https://par.nsf.gov/servlets/purl/10458460 and https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933540; no occurrence of the name).
- The only DualModeMS-specific statement found is Bernstein 2023/1838 sec. 4.4, which evaluates the Tao-Petzoldt-Ding cost quantity at the DualModeMS parameters (n = 266, v = 11, d = 8; about 2^40 before the linear-algebra exponent) and says it is not a clear break. So no public result shows a DualModeMS parameter set below its category. The ledger's scheme note already says this.
- Round-1 official comments (read in full): one question on public-key size and salt length (2018-08-21) and the team's reply; nothing on security. pqc-forum threads that name DualModeMS (Bernstein 2018-04-30 on quantum MQ exponents in the team's slides; Beullens-Perret 2018-12-19/20 on direct-attack estimates) make no claim against its parameters.
- Searched: comment file, pqc-forum search, Bernstein 2023/1838, the two HFEv- attack papers, web search.

## 4. Mersenne-756839 (`nist1-mersenne-756839`)
**Verdict: no miss found.**
- Claimed level: the submitters' NIST workshop slides (April 2018, https://csrc.nist.gov/CSRC/media/Presentations/Mersenne-756839/images-media/Mersenne-April2018.pdf) give n = 756839, h = 256, best known attacks worse than 2^(2h) classical and 2^h quantum, "consistent with targeted level 5". The slides also show that the meet-in-the-middle cost (square or cube root of binom(n-1, h-1)) is far above those figures, so the existing 2017-12-06 row (eprint:2017/1171) is correctly not severe. The ledger has `claimed_category` unknown for this unit; the slides support 5.
- Coron and Gini, eprint:2019/610 (received 2019-06-02; J. Math. Cryptol. 2020): a variant of the Beunardeau et al. lattice attack with cost O(2^(1.75h)) instead of O(2^(2h)), breaking ciphertext indistinguishability. At h = 256 that is about 2^448 classically, far above category 5, and the authors' own slides conclude the scheme remains a good candidate (https://agnesegini.github.io/mersenne_slides.pdf). It lowers the bits without leaving the category: `estimate-drop`, not severe. It is absent from the ledger (a missing non-severe row).
- eprint:2020/367 (Tiepelt, D'Anvers): the decryption-failure attack is on Ramstake. eprint:2024/2080 and eprint:2026/1705 (Zheng et al.): weak-key lattice attacks validated on small parameters; abstracts make no claim on n = 756839, h = 256.
- Searched: NIST round-1 page (no comment file), pqc-forum search, the slides above, ePrint abstracts 2017/1171, 2019/610, 2019/1027, 2020/367, 2024/2080, 2026/1705, Bernstein 2023/1838.

## 5. NewHope (`nist1-newhope`)
**Verdict: no miss found.**
- All key-recovery results found are key-reuse (misuse) attacks on the CPA KEM, already rows with scope `variant`. The round-1 comment file holds a single build report. pqc-forum threads on NewHope beyond those in the ledger: an error-dependency analysis that found the failure rate lower than estimated (Kim, Schanck), and the team's specification update adding domain separation, where the team says no attack appears possible. IR 8309 sec. 3.12 gives no security finding against NewHope512 or NewHope1024.
- Luo arXiv:2605.17412 does not mention NewHope.
- Not read: the round-2 official comment PDF (too large); the ledger already holds five rows from it and the forum thread list showed nothing further that is severe.
- Searched: round-1 comment file, pqc-forum subject search, IR 8240/8309, Bernstein 2023/1838, ePrint abstract 2020/241, web search on NewHope512 category disputes.

## 6. NTRU, merged unit from 2018-11-30 (`nist1-ntru`)
**Verdict: candidate under-classification (low to medium confidence).** Plus one unverified claim, flagged, not counted.

**Candidate under-classification: row 2020-07-22, `nist:IR8309`, `estimate-drop / one-param`.**
- Source: NIST IR 8309 sec. 3.3, https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf , 2020-07-22, NIST PQC team. It states that ntruhps2048509 does not meet category 1 under the non-local cost model. IR 8413 sec. 4.3.2 (https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf) then says the non-local assignment is the appropriate one and is what NIST used; its tables list ntruhps2048677 and ntruhrss701 at level 1 and omit ntruhps2048509 altogether. Bernstein 2023/1838 sec. 4.1 describes this as NIST discarding that parameter set.
- Reading in favour of `category-drop`: the submission proposed ntruhps2048509 as a category-1 set; the evaluating body says it does not meet category 1 in the model it adopts, and drops it from its level tables. That is a proposed parameter set placed below its claimed category.
- Reading against: no attack or new analysis is involved. The two cost models and the resulting split were in the NTRU specification itself, so the category-1 claim was conditional from the start; this is a choice of cost model. The ledger's note says exactly this, and SCHEMA.md says to take the weaker class when in doubt.
- Confidence: low to medium. My own reading leans to leaving it as it is, but it is the one existing row in this sample where an official report says in plain words that a submitted set misses its category, so it needs an explicit second-pass decision.
- Effect if reclassified: first severe event for `nist1-ntru` at day 600, before its status date.

**Flag, not counted: an unverified 2026 claim that names the NTRU parameter sets.**
- Ming-Xing Luo, "Module Lattice Security (Part IV): Probabilistic Polynomial Quantum Attack on Module-LWE over 2-Power Cyclotomics", arXiv:2605.17412, v1 2026-05-17, v2 2026-05-25, https://arxiv.org/abs/2605.17412 (PDF read). It claims a polynomial-time quantum key recovery for ML-KEM-512/768/1024 and Falcon-512/1024, discusses Hawk, and in Theorem 6.11 and Table 6 lists NTRU-HPS-2048-509, -2048-677, -4096-821 and NTRU-HRSS-701 as within the attack's threshold. The NTRU part rests on a "Part V" that is not on arXiv.
- Status: single-author preprint, not peer reviewed, no implementation, no pqc-forum thread (searched). A trade-press analysis dated 2026-05-25 (https://postquantum.com/security-pqc/luo-ml-kem-quantum-attack-analysis/) lists errors and reports informal objections by Daniel Apon and Thomas Espitau on LinkedIn (I did not open those posts). I found no formal refutation and no withdrawal.
- By the letter of SCHEMA.md a claimed attack is a row, with a `claim-refuted` row if it is retracted or refuted, as was done for Chen 2024 on Kyber. I do not recommend counting this as a confirmed miss: it is not credible as it stands and nothing citable refutes it yet. The second pass should decide whether to record it (for `nist1-ntru`, and outside this sample for Kyber and Falcon) and under what scope. It is dated after the NTRU unit's status date, so the main analysis would censor it for NTRU either way; that is not true for Kyber and Falcon.

Checked and rejected:
- Nguyen, "Boosting the Hybrid Attack on NTRU" (NIST 3rd PQC conference, June 2021, https://csrc.nist.gov/CSRC/media/Events/third-pqc-standardization-conference/documents/accepted-papers/nguyen-boosting-hybridboost-pqc2021.pdf): the submission's hybrid-attack figures mix over- and under-estimates (for ntruhps2048677 a revised 2^136 against 2^144 on one count, but a neglected success probability below 2^-46 on another). No category claim. Absent from the ledger; at most `estimate-drop`.
- May, eprint:2021/216, and Kirshanova-May, eprint:2021/1255: better meet-in-the-middle bounds; the first says in its abstract that the security claims are not invalidated. Bi et al., eprint:2022/1330: states no impact on NIST schemes.
- Round-2 and round-3 official comment files (read in full): implementation questions, a performance dispute, and the items already in the ledger.
- Searched: IR 8240/8309/8413, both comment files, pqc-forum searches, Bernstein 2023/1838, the papers above, web search for post-2022 NTRU cryptanalysis.

## 7. NTRU-HRSS-KEM, round-1 unit to 2018-11-30 (`nist1-ntru-hrss-kem`)
**Verdict: no miss found.**
- The round-1 comment file holds one message (Bernstein, 2019-01-13, key-generation speed). The merger thread on pqc-forum discusses domain separation and design choices, with no attack. Bernstein 2023/1838 lists it as not broken, in round 1 or later. Everything after the merger belongs to `nist1-ntru`.
- Searched: comment file, pqc-forum subject search, Bernstein 2023/1838, IR 8240, web search.

## 8. Ouroboros-R (`nist1-ouroboros-r`)
**Verdict: no miss found** under the protocol's merged-successor rule. One policy point.
- No round-1 comment file exists. The LAKE comment file (read in full) contains Perlner's 2018-03-28 note that minors-modelling attacks did not affect the claimed security of the published LAKE, LOCKER, Ouroboros-R or RQC parameters.
- The algebraic attacks (arXiv:1910.00810, 2019-10-02; arXiv:2002.08322, 2020-02-14) evaluate the round-2 ROLLO-III sets only. I read arXiv:2002.08322 v4: its table gives ROLLO-III-128/192/256 with (m, n, k, r) = (101, 94, 47, 5) and so on; the round-1 Ouroboros-R submission appears in the reference list only. These are rows of `nist1-rollo` already.
- Policy point: Bernstein 2023/1838 sec. 4.3 counts round-1 Ouroboros-R as broken after round 1, taking the 2^70 figure for ROLLO-III-128 "for simplicity" as the estimate for the smallest round-1 set (n = 53, m = 89). That is an extension by a secondary source, not a result on a submitted round-1 set, and the ledger's ROLLO-III row already records it. If the second pass wants the ledger to agree with Bernstein's count here (as it does for BIG QUAKE and Round2, where the attack paper targets the round-1 scheme itself), the same question arises for LAKE, LOCKER and RQC. Dated after the merger in any case.
- Searched: NIST round-1 page, LAKE comment file, pqc-forum search, IR 8240 sec. 3.15, Bernstein 2023/1838, arXiv:2002.08322 full text, web search on the 2018 rank-decoding improvement (Aragon et al., ISIT 2018; I found no statement that it put a round-1 set below its claim).

## 9. Post-quantum RSA-Signature (`nist1-pqrsa-sig`)
**Verdict: no miss found.**
- No comment file; pqc-forum threads that mention pqRSA are about benchmarks, key sizes and the merger note. Bernstein 2023/1838 lists both pqRSA submissions as not broken. I looked for any published application of Regev's 2023 factoring algorithm to the pqRSA parameters and found none.
- Searched: NIST round-1 page, pqc-forum search, Bernstein 2023/1838, web searches (pqRSA cryptanalysis; Regev and pqRSA).

## 10. Round2 (`nist1-round2`)
**Verdict: no miss found.** One class correction inside the severe classes.
- Class correction (not a miss): as for BIG QUAKE, the 2020-02-25 row (eprint:2020/241) should be `break-practical`, `practical=yes`. The authors' forum post says the Round2 attack was implemented, on the NTT-friendly variant only, as a proof of concept; scope `some-params` may fit a demonstrated break better than `all-params`. Source: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/pUqAGy70B44/m/eJANp2c3AgAJ . After the merger date.
- The 2018-01-12 `estimate-drop` row (Hamburg's question on the category claims) is correctly not severe: the thread (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IrptAazyrko, read) has no reply and no claim of an attack, and Bernstein 2023/1838 sec. 4.1 says the question is not a claimed break.
- The round-1 comment file (read in full) holds only what the ledger already has. Later results on sparse ternary secrets and on failure rates concern Round5.
- Searched: comment file, forum threads, Bernstein 2023/1838, IR 8240 sec. 3.7, web search.

## 11. SABER (`nist1-saber`)
**Verdict: no miss found.** One borderline existing row.
- Borderline, not reported as a clear under-classification: the 2022-04-04 MATZOV row, `estimate-drop / all-params`. Same reasoning as for Dilithium. IR 8413 sec. 4.3.4 says all three Saber sets fall slightly below their targets when memory-access cost is not counted. Confidence that it should be severe: low.
- D'Anvers and Batsleer, eprint:2021/193 (2021-02-24; PKC 2022): multi-target decryption-failure attack; Saber's quantum security could in theory go from 172 to 145 bits in specific circumstances, and the authors say the attack may not be practical. No category claim. Absent from the ledger; `estimate-drop` at most.
- Round-2 and round-3 comment files (read in full): the two items already in the ledger plus implementation announcements. No round-1 comment file exists.
- Luo arXiv:2605.17412 does not mention Saber.
- Searched: both comment files, pqc-forum subject search, IR 8309/8413, Bernstein 2023/1838, ePrint abstracts 2018/1089, 2019/1399, 2021/193, 2023/302, web search for 2023-2026 Module-LWR cryptanalysis.

## 12. Titanium (`nist1-titanium`)
**Verdict: no miss found.**
- The round-1 comment file is the single self-reported constant-time note already in the ledger. eprint:2019/1179 is the designers' journal paper; its abstract describes an optimised MP-LWE cryptanalysis used to set parameters, with no statement that a submitted set misses its level (abstract only; full text not read). Bernstein 2023/1838 lists Titanium as not broken. The only pqc-forum hit is NIST's note about a corrected submission file.
- Not read: the Titanium project page at Monash (server error).
- Searched: comment file, pqc-forum search, ePrint abstract 2019/1179, Bernstein 2023/1838, web search on MP-LWE attacks.

---

## Summary table

| scheme | verdict | source |
|---|---|---|
| BIG QUAKE | no miss found (existing 2020/241 row is break-practical, not break-theoretical) | pqc-forum pUqAGy70B44 |
| CRYSTALS-DILITHIUM | **candidate miss**: category-drop, Dilithium5, 2021-02-08 (category 5 claimed, category 4 met) | pqc-forum BjfjRMIdnhM; FIPS 204 App. D.1 |
| DualModeMS | no miss found | - |
| Mersenne-756839 | no miss found | - |
| NewHope | no miss found | - |
| NTRU (merged) | **candidate under-classification** (low to medium): IR 8309 row on ntruhps2048509; plus unverified claim arXiv:2605.17412, flagged, not counted | NIST IR 8309 sec. 3.3; IR 8413 sec. 4.3.2 |
| NTRU-HRSS-KEM | no miss found | - |
| Ouroboros-R | no miss found (Bernstein's extension from ROLLO-III noted) | - |
| Post-quantum RSA-Signature | no miss found | - |
| Round2 | no miss found (existing 2020/241 row is break-practical) | pqc-forum pUqAGy70B44 |
| SABER | no miss found (MATZOV row borderline, low) | - |
| Titanium | no miss found | - |
