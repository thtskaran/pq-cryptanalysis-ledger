# Recall census, searcher report: NIST additional signatures (7 unsampled units) and the RYDE evidence

Searcher: AI agent with web search, run 2026-12-25, following `PROTOCOL.md` and `CENSUS_PROTOCOL.md`.
Read-only: no ledger, analysis or paper file was changed. Cut-off applied: 2026-12-07.
Nothing here has had the second-pass check. Every candidate rests on a primary source opened in this run.
Quotations are kept to a few words each; the locators given (file, section, table, message date) are enough
to find the passages.

## Headline

| unit | verdict | proposed change | date | confidence |
|---|---|---|---|---|
| LESS | **candidate miss (missing row)** | `category-drop`, scope `some-params` (the round-1 sets with s > 2: LESS-1i, LESS-1s, LESS-3s, LESS-5s): forgery through non-monomial response matrices, the same finding the ledger holds as `category-drop` for MEDS | 2023-07-21 (day 50) | high that the event exists and is absent; medium on the class, because the source gives no cost figure |
| LESS | **candidate miss (missing row), weaker** | ePrint 2026/550: authors put LESS-1 at 120 bits, from 127. `category-drop` if the 128-bit design bound is the yardstick, else `estimate-drop` like the 2025/227 row. Second pass to decide; paper body not read | 2026-03-19 | low to medium |
| QR-UOV | no miss found | none (six non-severe results absent) | | |
| Wave | no miss found | none | | |
| SQUIRRELS | no miss found | none | | |
| MIRA | no miss found | none | | |
| MiRitH | no miss found | none | | |
| Preon | no miss found | none (one caveat on the conjectures its A and B sets rest on) | | |

Counts: 1 unit of 7 with a candidate miss (LESS, two separate candidates), 6 clean.

Effect if the first LESS candidate is confirmed: LESS (observed to 2026-05-14) gains a first severe event at
day 50 after submission, inside the 78-day window. Not strong: the implied cost is far above anything that
could be run.

## Access limits of this run

- IACR ePrint PDFs sit behind a bot check ("Just a moment", HTTP 403). I did not work around it. Abstract
  pages and the ePrint search listing load normally and were read. Not read in full: 2025/227, 2026/268,
  2026/550 (the three that matter for LESS), 2025/1788, 2026/1122, 2026/1054, 2026/2181, 2026/2444
  (QR-UOV), 2023/1263 (Wave), 2024/2070 (RYDE). Where a number below does not come from an abstract, the
  source is named.
- ePrint search covers titles, abstracts and keywords only.
- pqc-forum was reached through web search and direct reads of the threads named below; there is no
  full-text search of the list in this pass.
- The Springer page of the PKC 2026 version of 2025/227 returned HTTP 503.
- wave-sign.org no longer belongs to the Wave project (it now serves an unrelated gambling page).
- web.archive.org was not used.

---

## 1. LESS: two candidates

### 1a. Forgery through non-monomial response matrices (2023-07-21): candidate miss

**Source (opened):** pqc-forum, "OFFICIAL COMMENT: LESS", Edoardo Persichetti for the LESS team,
2023-07-21, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Z36SPZJI8Ok ; the same message is the
first item of NIST's round-1 comment file
https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/LESS-sign-round1-dig-sig-official-comment.pdf
(three messages: 2023-07-21, 2023-08-18, 2024-02-20).

**What it says.** The team reports that the technique used against ALTEQ and MEDS carries over to LESS,
confirmed with Tung Chou: the scheme is vulnerable when the transmitted matrices are not monomial. The check
"is not currently enforced in the specification document". The message adds that the cost is "non-trivial" and
that the attack does not work when s = 2. Fix: validate that each response is a monomial matrix. Follow-up of
2023-08-18: the update is done, and it also covers seed length and randomness generation.

**Checked against the specifications (opened).**
- Round-1 specification (NIST copy, https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/spec-files/less-spec-web.pdf),
  Algorithm 11 `LESS-Verify`: the response is expanded and applied with no validity test; the ephemeral
  monomial comes from `CSPRNG(seed[i])`.
- Specification v1.1 (https://www.less-project.com/LESS-2023-08-18.pdf), Algorithm 11: a `ValidateMonom` step is
  added (distinct column indexes, non-zero coefficients), and the ephemeral monomial now comes from
  `CSPRNG(seed[i]||salt||i)`.

**Affected sets.** The round-1 sets with more than two public-key codes: LESS-1i (s=4, t=244, w=20), LESS-1s
(s=8, t=198, w=17), LESS-3s (s=3, t=895, w=26), LESS-5s (s=3, t=907, w=37). Not LESS-1b, 3b, 5b (s=2).
(Parameters from the round-1 table, also on slide 10 of the team's 2025 NIST talk.)

**Cost.** The source states none. For the second pass, my own arithmetic, not in any source: in the ALTEQ and
MEDS versions the forger no longer has to guess which key each non-zero challenge names, so the challenge space
shrinks from C(t,w)(s-1)^w to C(t,w). That formula reproduces the MEDS team's two published figures exactly
(C(1152,14) = 2^105.9, C(192,20) = 2^89.1). With the LESS round-1 parameters it gives 2^96.4 (LESS-1i),
2^80.3 (LESS-1s), 2^166.0 (LESS-3s), 2^219.1 (LESS-5s) against targets 128 / 128 / 192 / 256, and no gain at
s = 2, which matches the team's remark. Whether the LESS variant costs exactly this is not confirmed by a
source.

**How the ledger treats the same finding elsewhere.**
- MEDS, 2023-07-19: `category-drop`, `some-params`, 128 -> 89 (team's own figures).
- ALTEQ, 2023-07-18: `implementation` (forgery run against the reference code; described there as an
  input-validation bug).
- LESS: no row. `addsig_SOURCES.md` records this as a gap ("not located as a dated post") and says LESS has no
  round-1 comment file. The file exists under the name `LESS-sign-round1-...`.

**Proposed row.** `addsig-less, 2023-07-21, pqc-forum:.../Z36SPZJI8Ok, LESS team (with Tung Chou; after
Saarinen and Beullens on ALTEQ/MEDS), category-drop, some-params, 128, unknown, practical=no, classical,
human, fixed`. Pre-attack 128 bits; post-attack not stated (see arithmetic above). Not run.

**Why the class is only medium confidence.** The source gives no number, and the protocol excludes flaws "with
no concrete cost". Against that: the team itself calls the scheme vulnerable, places the gap in the
specification and not only the code, and changed the specification because of it; and the finding is the one
the ledger already classes severe for MEDS. If the second pass holds that a stated cost is required, the row is
`structural-flaw` and LESS stays without a severe event from this item. If it holds that the layer decides
(as for ALTEQ), note that here the team names the specification.

### 1b. ePrint 2026/550, "from 127 to 120 bits" for LESS-1 (2026-03-19): weaker candidate

**Source (abstract page opened):** https://eprint.iacr.org/2026/550 , "Solving the Linear Code Equivalence
Problem from Single Codeword Matching", Bardet, Brion, Otmani, Saeed, Sendrier. Received 2026-03-19, revised
2026-06-17; the record says CRYPTO 2026. The abstract reports a single-pair match test built on a Schur product
and gives one figure for LESS: "reducing the security of LESS-1 from 127 to 120 bits".

**Related, also absent from the ledger (abstract page opened):** https://eprint.iacr.org/2026/268 , "One Pair
to Rule Them All", Budroni and Esser, received 2026-02-16 (CRYPTO 2026). It reaches the lower bound of the
codeword-search framework with a single pair and lowers the estimate for the LESS sets "by up to 15 bits".

**The claimed level.** LESS round-2 specification (https://less-project.com/LESS-2025-02-07.pdf, section 5.1,
Criteria 1 and 2): parameters are chosen so that finding even one colliding pair of low-weight codewords takes
more than 2^lambda; the changelog says the code parameters (n, k, q) are those of round 1. Appendix B.3 uses
143 / 207 / 272 for the classical category floors. The sets concerned are the three category-1 sets
(LESS-252-192, -68, -45; the round-1 LESS-1b/1i/1s share the same code).

**Why it may be severe.** 120 is below the 128-bit design bound and below 143. Both dates fall before the
unit's status date (2026-05-14).

**Why confidence is low to medium.**
- I read abstracts only. The unit of "127" and "120" (bit operations, field operations, with or without
  memory cost) is not stated there, and the abstract does not say that LESS misses its category.
- The ledger already holds the predecessor, ePrint 2025/227 (2025-02-14, up to 24 bits), as `estimate-drop`
  with a cost-model note, following NIST IR 8610 section 3.2: the sets "may fail to meet their security
  targets" if memory access is free. The same caveat plausibly applies here. The ledger's MAYO row of
  2024-04-30 (143 -> 131, `estimate-drop`, cost model disputed) is the same kind of choice.
- The LESS team's public position, slide 5 of its talk at NIST's sixth PQC conference, 2025-09-26
  (https://csrc.nist.gov/csrc/media/presentations/2025/less/less-persichetti_3.2.pdf): the recent results
  improve attacks but "do not affect our chosen parameters". That talk predates both 2026 papers. LESS v2.1.1
  (2026-07-13, GitHub release implementing ePrint 2025/1424) leaves the parameter sets unchanged according to
  PQShield's timeline entry; I did not check the package itself.
- PQShield's signature zoo shows no security flag on any LESS set
  (https://pqshield.github.io/nist-sigs-zoo/schemes/less/).

**Proposed handling.** At the least, two missing non-severe rows (2026-02-16 and 2026-03-19, `estimate-drop`,
127 -> 120 for LESS-1 on the second). The second pass should read the body of 2026/550 for the cost model
before deciding whether the 2026-03-19 row is a `category-drop`. I do not re-report the 2025/227 row: nothing
I read changes the cost-model caveat the ledger recorded, and RESULTS.md rejects cost-model-only shortfalls.

### Other LESS items, not misses

- ePrint 2024/244 and 2024/1757 (relaxed code equivalence with several samples under one secret): they break
  advanced constructions that reuse a secret, not LESS, whose public-key codes use independent secrets.
- Beullens, pqc-forum 2024-02-21 (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/tjhrrmv837w): says the
  updated LESS and MEDS already prevent the seed-collision attack he describes for ALTEQ. That implies the
  unsalted round-1 LESS was exposed to it, but no source states this with a cost, and by then v1.0 was
  superseded.
- ePrint 2025/1838 and 2026/1313, and the 2024 forum thread on fault analysis of LESS and CROSS: fault attacks.
- ePrint 2024/1272, 2025/1017: held by the ledger; IR 8610 says no immediate effect.

Searched: IR 8528 section 3.2, IR 8610 sections 2 and 3.2; NIST round-1 comment file; LESS specifications
v1.0, v1.1, v1.2 (grep only), v2.0; less-project.com; the team's 2025 NIST slides; GitHub releases; ePrint
listings "LESS code equivalence" and "linear code equivalence" (titles 2023-2026, 14 abstracts); pqc-forum
threads Z36SPZJI8Ok and tjhrrmv837w; web search for a round-2 LESS official comment (none found); arXiv
2607.12870 (survey) and 2603.09869, which give no concrete LESS figures.

---

## 2. QR-UOV: no miss found

- **Round-3 specification** (2026-08, https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/qruov_specifications.pdf),
  changelog: the q = 127, l = 3 sets are kept, q = 127, l = 10 sets are added, the q = 7 and q = 31 sets move to
  an appendix unchanged. No parameter is changed because of an attack. The team added analyses of the wedge,
  symmetric-algebra and truncated-ring attacks and says the sets "maintain the claimed security levels".
  Table 11: level-I main set, best classical attack 2^150 gates against the 2^143 floor.
- **Round-2 specification** changelog: the round-1 sets are unchanged; one main set per level is singled out.
- **ePrint 2025/1788 ("Just Guess"), held as `estimate-drop`:** the team's reply of 2026-01-20
  (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W3ru3lmBTok) gives, for the q = 127 sets, costs
  above Hashimoto's method at every level, classical and quantum, and notes the paper did not cover those
  sets. I could not read the paper's table for the q = 7 and q = 31 sets, so whether any of those falls under
  its quantum floor (2^61 / 2^125 / 2^189 gates in the specification) is not established either way. IR 8610
  section 3.13 says this work has not diminished the security profile.
- **Absent from the ledger, none severe on what I could read:** ePrint 2026/1122 (Ostuzzi, 2026-06-01; direct
  attack on the level-I set lower by 8 bits in the current abstract, which leaves it above 143 on the team's
  158 or 160 baseline);
  2026/1054 (2026-05-26; generalized partitioning, taken into the round-3 analysis); 2026/2181 (Merz and Ran,
  2026-09-23; applies to all but one round-2 set of the four UOV-type schemes, shortfalls reported for MAYO and
  SNOVA only); 2026/2272 (2026-09-30; "No improvement" for QR-UOV); 2026/2444 (2026-10-11; improves on the
  wedge attack for some QR-UOV sets, shortfall reported for MAYO only); 2026/3056 (2026-11-26; at most 2.44
  bits). PQShield's timeline (26 Sep and 19 Nov 2026 entries) also records QR-UOV as not affected.
- **SUF-CMA:** the round-3 changelog fixes a trivial strong-forgery (s and -s both verify) present in earlier
  versions. QR-UOV claimed EUF-CMA; not a break of a claimed level.

Searched: IR 8528 3.11, IR 8610 3.13; QR-UOV specifications of rounds 1, 2, 3 (changelogs, parameter and
attack tables); ePrint listing "QR-UOV" (13 abstracts); pqc-forum thread W3ru3lmBTok; NIST round-1 comment
index (no QR-UOV file); PQShield timeline.

## 3. Wave: no miss found

- ePrint 2023/1263 (Loyer, a Wave submitter), held as `estimate-drop`: the round-1 specification (section 8,
  security table) claims 128 / 192 classical and 77 / 117 quantum bits for Wave822 / Wave1249; a web-search
  summary of the paper's table gives 129 classical and 78 quantum for the level-I forgery attack. I did not
  read the table myself. On those numbers the paper matches the submission's claims and is not a drop at all.
- ePrint 2026/1947 (2026-09-09; generalized ISD for large-weight decoding): its Wave estimates "remain above
  the claimed security levels". Absent from the ledger, non-severe.
- No official comment file exists for Wave (HTTP 404 on the NIST pattern; not in the round-1 index).

Searched: IR 8528; Wave round-1 specification; ePrint listings "Wave signature", "generalized (U|U+V) codes",
"large weight syndrome decoding", "ternary syndrome decoding" (3 abstracts); two web searches for attacks and
forum comments.

## 4. SQUIRRELS: no miss found

The NIST comment file
(https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/SQUIRRELS-round1-dig-sig-official-comment.pdf)
holds one question on Hermite-normal-form shapes (2023-07-20) and the team's answer; no cost, no change.
ePrint names SQUIRRELS in two abstracts only (2024/591 on BUFF properties, 2025/1576 on verification).
squirrels-pqc.org lists v1.0 only.

Searched: IR 8528; comment file; ePrint listings "SQUIRRELS" and "co-cyclic lattices"; project site; one web
search.

## 5. MIRA: no miss found

No official comment file (404). ePrint 2024/2070 treats MIRA and MiRitH only under key leakage (57 to 60% of
the key, per the abstract). The Mirath round-2 specification changelog attributes the new design to shorter
signatures and the merger, not to an attack. ePrint 2026/2733 gives its 3 to 6 bit kernel-search gain for the
Mirath sets and the Courtois challenges; by the census rule a result that evaluates only the successor does
not count, and I found no source that evaluates the round-1 MIRA sets.

Searched: IR 8528 3.4, IR 8610 3.6; ePrint listings "MIRA MinRank", "MinRank", "MinRank attack", "MinRank
kernel search" (6 abstracts); Mirath round-2 specification (changelog); one web search.

## 6. MiRitH: no miss found

The comment file holds one message (2023-10-27, an implementation release). ePrint 2024/1069 shows missing
BUFF properties, not unforgeability. Otherwise as for MIRA.

Searched: as for MIRA, plus the MiRitH comment file and ePrint listing "MiRitH" (4 hits).

## 7. Preon: no miss found

No official comment file (404), no ePrint abstract that names Preon, nothing in IR 8528.

One caveat for the record, not a miss. The round-1 specification (section 6.2) rests the balanced (B) sets on
its Conjecture 4.3 and the aggressive (A) sets also on Conjecture 6.1, both of which take FRI soundness at
proximity 1 - rho, that is, up to capacity. Since 2025 several results refute up-to-capacity conjectures for
Reed-Solomon proximity gaps (ePrint 2025/2046, 2025-11-05; 2026/782, 2026-04-20). None evaluates Preon or
gives a cost for its parameter sets, and I cannot tell whether the counterexamples apply at Preon's field
size. Under the schema this is at most a `structural-flaw` with unclear cost. The specification also says of
Preon128A that the proven bound is slightly under 128 bits (above 125); that is a statement made at
submission, not an event.

Searched: IR 8528; Preon round-1 specification (sections 4 and 6); ePrint listings "Preon", "proximity gaps
conjecture", "FRI soundness conjecture", "Aurora FRI attack" (2 abstracts); two web searches.

---

## Part 2. RYDE: evidence on the 2024-12-24 row (not decided here)

The row: ePrint 2024/2070, `estimate-drop`, all-params.

### What the attack's authors say
- Abstract (https://eprint.iacr.org/2024/2070 , received 2024-12-24, revised 2026-01-08): the attacks improve
  the best generic attack on RYDE without leakage, "reducing security levels by up to 9 bits". No category, no
  threshold, no statement that a set falls short.
- Slides (Gangemi, CrypTO Conference, 2025-05-29,
  https://crypto.polito.it/content/download/2807/14366/file/01%20-%20Gangemi.pdf ), slide "RYDE (Round I)
  bounds": bit security, "RYDE submission" against "This work": NIST I 147 -> 138, NIST III 216 -> 210,
  NIST V 283 -> 283. The preceding slide speaks of a reduction of 9 and 6 bits for the round-1 NIST-I and
  NIST-III parameters. The slides do not mention 143 or a category either.

### What the RYDE team says
- Round-1 specification (https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/spec-files/ryde-spec-web.pdf):
  levels 1, 3, 5 "correspond respectively to the security of AES-128, AES-192 and AES-256". Table 6 gives the
  best attack on (q,m,n,k,r) = (2,31,33,15,10) as 148, in log2 bit operations (the slides' 147 is one less).
  No 143-bit threshold is stated anywhere in the document.
- Round-2 specification (https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-2/spec-files/ryde-spec-round2-web.pdf),
  changelog "Version 2.0 (05/02/2025)": two items, the move to TCitH (or VOLEitH) with the Dual Support
  Modeling, which shrinks signatures, and a new team member. Nothing about an attack. The RSD parameters are
  new (RYDE-1: (2,53,53,45,4)), estimated with CryptographicEstimators v2.0.0. Section 8.2 lists the attack
  as "Guessing-enhanced GRS" and says it improves GRS "for some types of parameters". Nowhere does the
  document say that the round-1 sets fell below a category or below a gate count.
- The Dual Support Modeling that drives the new parameters is ePrint 2024/541, received 2024-04-07, eight
  months before the attack.
- Specification v2.1.0 (https://pqc-ryde.org/assets/downloads/ryde_specification_v2.1.0.pdf), changelog of
  23/09/2025: parameters updated to adjust performance and size trade-offs. The team's NIST talk of 2025-09-25
  (https://csrc.nist.gov/csrc/media/presentations/2025/ryde/ryde-bidoux_2.7.pdf) says the NIST-5 parameters
  were updated "based on performance considerations".
- pqc-forum: I found no thread on 2024/2070. "RYDE v2.1 Release"
  (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jkooTbyNBMw) is about speed only. "New hybrid attack
  on RYDE round 2" (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Im-WnlR78d0) concerns ePrint
  2025/1303, whose authors took back their cost claims on 2025-08-04; it does not mention 2024/2070. No
  official comment file exists for RYDE.

### What NIST says
- IR 8528 (2024-10) predates the attack.
- IR 8610 section 3.9 (RYDE) names no attack and gives performance overlap among MPCitH schemes as the reason
  RYDE did not advance. The work appears only in section 3.6 (Mirath), as reference [47] (cited there under
  the number 2024/1628), described as refining the understanding of margins under key leakage.

### The comparable SDitH row and whether the evidence is of the same kind
Ledger row: `addsig-sdith, 2023-07-31, category-drop, all-params, 143 -> 134.6, params-tweaked`. Its source
(opened: https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/SDitH-round1-dig-sig-official-comment.pdf):
- Carrier and Tillich list, per set, "(i) the target bit security", the submission's own estimate and their
  attack: L1 143 against 134.6 and 133.9; L3 207 against 206.2 and 205.0; L5 272 against 271.3 and 269.8. They
  open by saying the security level "has been underestimated".
- The team answered on 2023-08-04 that its parameter script missed a factor and that it would propose updated
  parameters; v1.1 changed them.

So the SDitH row rests on (a) a target stated in the source and in the submission, (b) an attack cost below it
stated by the attackers in the same unit, (c) the team's acknowledgement, (d) a parameter change made for that
reason. For RYDE only a weaker form of (b) is present: a post-attack figure of 138 in the authors' slides, with
no target named. (a) is the reader's step (reading AES-128 equivalence as 143 and bit operations as gates), and
(c) and (d) are absent: the team lists the attack among known attacks, attributes its new parameters to a new
modeling published before the attack, and neither it nor NIST says a set fell short. The evidence is therefore
not of the same kind as SDitH's. The closest existing precedent in the ledger is the MAYO row of 2024-04-30
(143 -> 131, kept `estimate-drop` because the cost model was disputed), although there the team did promise
new parameters. One point in the other direction: if the ledger's rule is purely numeric (any published
post-attack figure under 143 for a category-1 set), 138 meets it for RYDE-128F/S, the sets current on
2024-12-24.

---

## Notes for the ledger's source file (no analysis effect)

- `addsig_SOURCES.md` lists no round-1 comment file for LESS; it exists as `LESS-sign-round1-dig-sig-official-comment.pdf`.
- The Wave row of 2023-08-21 may not be a drop (see section 3).
- wave-sign.org is no longer the project's site.
