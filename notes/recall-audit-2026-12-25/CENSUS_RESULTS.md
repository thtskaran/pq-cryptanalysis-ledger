# Recall census: results (2026-12-25)

Protocol: `CENSUS_PROTOCOL.md` (written before any census search), under the rules of `PROTOCOL.md`. Units: the 49
candidates with no severe event that the sample audit did not draw (`census_unsampled.json`): NIST PQC 2017 (24),
NIST additional signatures (7), NGCC (18). Searcher reports: `census_searcher_nist-pqc-a.md`,
`census_searcher_nist-pqc-b.md`, `census_searcher_addsig.md`, `census_searcher_ngcc.md`. Every candidate miss was
then read at its primary source in a second pass; the passage read is quoted.

## Result

| process | searched | confirmed misses | of which change an analysis | rate of confirmed misses [exact 95% CI] |
|---|---:|---:|---:|---|
| NIST PQC 2017 | 24 | 2 | 1 | 0.08 [0.01, 0.27] |
| NIST add. signatures 2023 | 7 | 0 | 0 | 0.00 [0.00, 0.41] |
| NGCC 2026 | 18 | 0 | 0 | 0.00 [0.00, 0.19] |
| All | 49 | 2 | 1 | 0.04 [0.00, 0.14] |

Two of the 49 had a severe result the ledger lacked or held out of scope. One (qTESLA) is a practical break of
submitted parameter sets inside the unit's observation window and gives it a first severe event. The other
(NTRUEncrypt) falls after the unit had merged, so the row is added but no survival figure changes. With the sample
audit (4 of 39), the whole no-event set of the v2.1 ledger has now been searched once: 6 of 88 candidates had a
miss (0.07 [0.03, 0.14]), 5 of them inside the observation window. The sample's estimate for the unsampled
candidates ("about five") was too high: the census found two.

The ledger's set of candidates with no severe event is now 83 of 215. That set has been searched once in full by
AI-assisted searchers; it has not been searched by a human.

## Confirmed misses (2)

**1. qTESLA (NIST PQC 2017): a practical break held out of scope, and a shortfall held under a weaker class.**
- *Scope.* The ledger held Lyubashevsky and Schwabe's break of the "-s" parameter sets (2019-04-14) as
  `break-practical` with scope `variant`, which the analyses exclude. The sets were submitted round-2 sets.
  - Read: NIST IR 8309, section 3.26: "The second-round version of qTESLA that was submitted to NIST specified 12
    different parameter sets (q-TESLA-*, q-TESLA-*-s, and q-TESLA-p-*)."
  - Read: round-2 official comments (NIST file `qTESLA-round2-official-comment.pdf`). Lyubashevsky, 2019-04-14:
    "We (Peter Schwabe and I) give a complete break of (3) - in particular, a signing algorithm for arbitrary
    messages". qTESLA team, 2019-04-27: the affected sets "are qTESLA-I-s, qTESLA-II-s, qTESLA-III-s, ..."; "we
    have updated our submission package by removing the affected parameter sets".
  - Change: scope `variant` -> `some-params`. qTESLA gains a first severe event at age 1.31 years (it was eliminated
    on 2020-07-22). It is a structured-lattice signature and the event is a run break, so it counts under every
    definition.
- *Class.* The ledger held the gap in the heuristic sets as `structural-flaw` with the note that no bit count was
  published. One was.
  - Read: qTESLA team slides, NIST second PQC conference, 2019-08-23 (`qtesla-longa.pdf`): "We confirmed that R-SIS
    hardness was too low for round 2 heuristic parameters"; table "Parameter sets": SIS hardness 50 / 71 / 95 for
    qTESLA-I / II / III against targeted hardness 95 / 128 / 160.
  - Read: the same comment file, team post of 2019-08-20, which confirms "a security gap in the analysis of the
    heuristic parameter sets".
  - Change: `structural-flaw` -> `category-drop`, 95 -> 50 bits, not run, dated 2019-08-20 (the team's
    confirmation), which is later than the first event and so changes no survival figure.

**2. NTRUEncrypt (NIST PQC 2017): missing row. `break-theoretical`, 2019-01-18, the ss-ntru-pke category-5 set.**
- Read: the merged PKC 2019 paper (D'Anvers, Guo, Johansson, Nilsson, Vercauteren, Verbauwhede) as Paper II of
  A. Nilsson's thesis (Lund University, 2023): an attack "in detail on the NIST Post-Quantum Proposal -
  ss-ntru-pke - with complexity below the claimed security level"; ss-ntru-pke "is the version of NTRUEncrypt
  targeting the highest security level, being 256 bits"; "The overall complexity is thus approximately 2^217".
  First public as ePrint 2019/043 (2019-01-18; the ePrint page itself was not read by the second pass).
- It needs up to 2^64 public keys and about 2^63 chosen ciphertexts each, and was not run in full. Not strong
  (2^217).
- The unit merged into NTRU on 2018-11-30 and the merged scheme dropped the ss-ntru sets, so the event is 49 days
  after the unit's observation ended. The row is added; the unit stays censored at its merge date in every
  analysis. ePrint 2019/1399 improves the attack (reported by the searcher, not re-read, not added).

## Borderline: reported, not counted

- **LESS (additional signatures), 2023-07-21.** The LESS team's official comment says the forgery used on ALTEQ and
  MEDS "can be used in the LESS setting as well", that the monomial check "is not currently enforced in the
  specification document", that "the cost of the attack is non-trivial" and that it does not work for s = 2 (read
  in the NIST comment file). No source states a cost. The same attack is a `category-drop` for MEDS, where the team
  gave 2^89.1 and 2^105.9. With no stated cost, no LESS parameter set is *shown* below its category, so the row is
  added as `structural-flaw` ("when in doubt, the weaker class"). The searcher's own arithmetic with the MEDS
  formula gives about 2^96 and 2^80 for two level-1 sets; that is not a source. If it were counted, LESS would
  have a first severe event at day 50 and the additional-signature cohort 27 events instead of 26.
- **Round5 (NIST PQC 2017).** The team's slides of 2019-08-24 put three sets a few bits under target in one attack
  model; its forum post of 2020-02-20 says estimates hardly change and proposes no parameter change. The same kind
  of evidence as RYDE; stays `estimate-drop`.
- **KINDI and LIMA (NIST PQC 2017), 2026-07-20.** An AI benchmark paper (arXiv 2607.18538) reports an executed
  chosen-ciphertext key recovery on KINDI and an IND-CCA win on LIMA through non-canonical ciphertext encodings.
  Single source, no released exploit, no independent confirmation; both units were eliminated in January 2019, so
  nothing in the analyses depends on it. KINDI's row stays `structural-flaw`; no LIMA row is added.
- **Kyber, ePrint 2022/1750.** Absent from the ledger. Its abstract puts the three Kyber sets 3.5 to 12.3 bits
  below the gate thresholds in the submission's cost model. This is the kind of result the ledger codes
  `estimate-drop` by the documented MATZOV choice; the paper's Table 3 already reports the alternative coding for
  the module-LWE units. Not added (the second pass could not read the ePrint page).
- **NGCC, four rows flagged for a class decision** (TriQ-KEX kex-09-6, CEDRUS-alpha sign-04-4, SQIsign2D-push1/2
  sign-26-1, a forum claim on QIMEN-PIKE). The searcher asserts none as a miss and rates each low. All four carry
  the class the ledger's rule gives: a self-session only, a forgery that needs more signatures than the 2^64 the
  parameters allow, a general algorithm with no designer statement or candidate-specific cost, and a claim the
  tracker did not accept.

## The two borderline cases of the sample audit, decided

- **RYDE: stays `estimate-drop`.** The census searcher read the RYDE round-2 specification and change log, the
  pqc-forum and NIST IR 8610. The team attributes its round-2 redesign to other work, lists the attack among known
  attacks, and nowhere says a round-1 set fell short; NIST names no attack for RYDE; the 143-bit comparison is the
  reader's. The ledger's comparable rows: SDitH (`category-drop`: the source lists the target next to the cost and
  the team changed parameters for that reason) and MAYO (143 -> 131, `estimate-drop`: no such statement). RYDE is
  the MAYO kind.
- **Phoenix: stays dated at the tracker's date, after the cut-off.** The tracker's record puts the shortfall at
  1.2 to 4.5 bits, after the full 2^64 signatures, against a verifier written from the specification only (the
  submitted verifiers stand at about 2^131.6), and the forgery was not run. Every NGCC tracker row in the ledger
  carries the tracker's date. If it were dated at the forum post (2026-09-30), the NGCC cohort would have 55
  first events instead of 54.
- **Does tracker dating lag first disclosure in general?** Checked for all 25 design-layer findings rated Critical
  or High that the tracker dated after the cut-off: for one (Phoenix) the same finding on the same candidate was
  public before the cut-off; for 22 the tracker's date is within one day of the first public source found; the
  other two have no earlier candidate-specific source. The lag is an exception. Lag among findings dated on or
  before the cut-off was not measured.

## Noted by the searchers, outside the census question

- Non-severe results absent from the ledger are listed in the searcher reports (LESS: ePrint 2026/268 and
  2026/550; QR-UOV: six 2026 papers; KCL, Lizard, Three Bears: one each). None affects an analysis; none is added.
- NTS-KEM: Maram's proof gap was first public on 2019-12-03 (team forum post), not 2020-02-13. Not changed (the
  row is not severe).
- `ngcc-sqisigntriangle` sign-27-2 is Critical / design / Lead on the tracker and `structural-flaw` in the ledger
  (one of the three v2.1 rows the rule does not reproduce; the tracker's own text says the estimate straddles the
  target). The unit has a run break four days later. Not changed.

## Limits

Both passes were AI-assisted. IACR ePrint pages and PDFs were behind a bot check for every searcher and for the
second pass and were not read except where another copy exists; an ePrint-only result with no forum thread, no
other copy and no trace in a specification change log would not have been found. The census shows what this kind
of searcher finds in the remaining candidates; it cannot show that nothing else is missing.
