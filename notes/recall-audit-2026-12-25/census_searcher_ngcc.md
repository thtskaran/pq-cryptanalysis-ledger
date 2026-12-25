# Recall census, NGCC slice: searcher report (2026-12-25)

Scope: the 18 NGCC units of `census_unsampled.json` (CEDRUS-alpha, COMPASS-SIG, Galas, SQIsign2D-push1/2, Aigis-Enc+,
BW-KEM, C-Multi-UR-AG, DKEM, FLIT, Mithril, Mito, MORNING-Scabbard, NTRE, QIMEN-PIKE, Weaver, YuanYang.KEM, ADKEX,
TriQ-KEX), and, for Part 2, the 25 Critical/High design-layer findings of `ngcc_tracker_after_cutoff.csv` across the
whole cohort. Cut-off 2026-12-07. Definition of a miss: `PROTOCOL.md`, with the rejected categories of `RESULTS.md`.
Nothing in the ledger, analysis or paper was modified; this file is the only file written.

## Result in one paragraph

**No miss found for any of the 18 units.** For every unit, each tracker finding dated on or before 2026-12-07 is in the
ledger (127 of 127) and carries the class the rule in `ngcc_tracker_update.py` gives it (0 mismatches). No unit has a
design-layer Critical finding dated on or before the cut-off. No source outside the tracker (PKC forum, MechCrypto
blind run, Xiong-Wang artifact, Wang survey, Decoding Cost Lens, GitHub issues, arXiv) holds an uncontested
below-level result against a submitted specification of any of the 18 dated on or before the cut-off. Four rows are
reported for a class decision by the second pass; **none is asserted as a miss**, all four are classed as the rule
says, and for each I state why it may be rejected: TriQ-KEX kex-09-6 (a session-key computation that was run, but only
in self-sessions), CEDRUS-alpha sign-04-4 (a forgery below every level that needs 2^71 to 2^77.5 signatures, more than
the 2^64 the parameters were chosen for), SQIsign2D-push1/2 sign-26-1 (the same p^(1/3) result the audit reclassified
for NIST SQIsign), and QIMEN-PIKE (a forum claim of a 2 to 5 bit shortfall that the tracker did not accept). Two units
(Galas, TriQ-KEX) receive Critical design findings on 2026-12-11 and 2026-12-12; for both, the first public statement
of the finding for that candidate is a GitHub issue of 2026-12-10 and 2026-12-12, so first-public dating does not move
either before the cut-off. Part 2: of the 25 held-back Critical/High design findings, **one** (Phoenix sign-19-13,
already known) was public for the same candidate before the cut-off; for 22 of the other 24 the tracker's date is
within one day of the first public source I could find, and the remaining two have no earlier candidate-specific source.

## Headline table (Part 1)

Columns: tracker findings dated <= 2026-12-07 / of those held in the ledger; design-layer Critical <= cut-off;
implementation-layer Critical <= cut-off (mapped to `implementation` by rule, not misses); verdict.

| unit | tracker id | findings <= cut-off / in ledger | design Critical <= cut-off | implementation Critical <= cut-off | verdict |
|---|---|---|---|---|---|
| ngcc-cedrus-alpha | sign-04 | 6 / 6 | none | sign-04-1, -2 | no miss; sign-04-4 flagged (borderline, low to medium) |
| ngcc-compass-sig | sign-06 | 12 / 12 | none | sign-06-1, -2, -5, -6 | no miss |
| ngcc-galas | sign-12 | 7 / 7 | none | sign-12-1, -2 | no miss; two Critical design findings dated 2026-12-11 (first public 2026-12-10/11) |
| ngcc-sqisign2d-push-half | sign-26 | 7 / 7 | none | sign-26-2 | no miss; sign-26-1 flagged (consistency with correction 12, low) |
| ngcc-aigis-enc-plus | kem-01 | 7 / 7 | none | kem-01-1 | no miss |
| ngcc-bw-kem | kem-08 | 5 / 5 | none | none | no miss |
| ngcc-c-multi-ur-ag | kem-10 | 7 / 7 | none | kem-10-3 | no miss |
| ngcc-dkem | kem-13 | 6 / 6 | none | none | no miss |
| ngcc-flit | kem-15 | 9 / 9 | none | kem-15-3 | no miss |
| ngcc-mithril | kem-22 | 2 / 2 | none | none | no miss |
| ngcc-mito | kem-23 | 6 / 6 | none | none | no miss |
| ngcc-morning-scabbard | kem-24 | 5 / 5 | none | none | no miss |
| ngcc-ntre | kem-27 | 4 / 4 | none | kem-27-1 | no miss |
| ngcc-qimen-pike | kem-31 | 8 / 8 | none | kem-31-2 | no miss; forum claim of 2026-10-01 noted (contested, low) |
| ngcc-weaver | kem-39 | 11 / 11 | none | none | no miss |
| ngcc-yuanyang-kem | kem-40 | 8 / 8 | none | kem-40-5 | no miss |
| ngcc-adkex | kex-01 | 7 / 7 | none | none | no miss |
| ngcc-triq-kex | kex-09 | 10 / 10 | none | none | no miss; kex-09-6 flagged (borderline, low); Critical design finding dated 2026-12-12 (first public 2026-12-12) |

Rows reported for a class decision (not counted as misses by me):

| unit | row | date | held as | would be | why it might count | why it might not | confidence it should be severe |
|---|---|---|---|---|---|---|---|
| TriQ-KEX | kex-09-6 | 2026-12-05 | structural-flaw | break-practical | keyless attacker computes an initiator session key against the unmodified libraries, all four sets, run | only when the initiator's peer key is its own; the specification is silent on self-sessions; tracker High, not Critical | low |
| CEDRUS-alpha | sign-04-4 | 2026-10-04 | estimate-drop | break-theoretical | forgery with under 2^77.6 hash work, below every level, inside the call's 2^80 chosen-message ceiling; no per-key cap in the specification | needs 2^71.2 to 2^77.5 signatures; parameters were chosen for 2^64; within 2^64 the attack stays above 128 bits | low to medium |
| SQIsign2D-push1/2 | sign-26-1 | 2026-09-23 | structural-flaw | category-drop | same p^(1/3) result as the reclassified `addsig-sqisign` row; Level-1 prime (254.6 bits) sized by the superseded rule | no designer statement, no candidate-specific cost; published interval straddles the AES-128 gate reference | low |
| QIMEN-PIKE | forum post behind kem-31-4 | 2026-10-01 | structural-flaw | break-theoretical | post claims key recovery 2.4 to 5.4 bits below the lines at all three tiers | tracker did not accept the crossings; under the specification's own accounting nothing crosses; nothing run | low |

## What was and was not readable

- **ngcc.dev**: report pages of all 18 units and of the 14 further candidates of Part 2, plus
  https://ngcc.dev/report-classification.html, fetched and parsed as text (site footer state of 2026-12-24). Each
  finding's "Original source" / "Follow-up source" line was extracted; these give the forum post or GitHub issue the
  tracker filed from.
- **ICCS PKC forum** (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/): readable through the fetch
  tool only (a direct request is refused by the site's firewall with HTTP 405; I did not work around it). The fetch
  tool returns a model's reading of the page, so **forum quotations below are as relayed by that tool** and should be
  re-read at the URL in the second pass. Archive search run for each of the 18 scheme names and for 11 Part 2 scheme
  names; where a search had more than one result page I read page 1, and page 2 for CEDRUS and C-Multi-UR-AG. Not seen:
  the last result of BW-KEM (11 results), COMPASS-SIG (11), Lynxer (11), CreTAKE (11), Loom (11); 4 of 14 for Chinith
  and Shuttle; 13 of 23 for ReSolveD.
- **GitHub**: all 423 issues of ngcc-dev/ngcc-harness listed with creation times through the public API (issues 10,
  75, 78, 164, 174, 175, 177, 179, 187, 246 to 249, 318 read with maintainer replies); MechMath/NGCC-results (README
  and all three `results.csv`; per-candidate READMEs for Galas and SQIsign2D-push1/2; commit history: first commit
  2026-11-24, the two December runs first public in the commit of 2026-12-21); acprk/ngcc-round1-cryptanalysis (top
  README, package list, commit history, READMEs of `weaver-bch-decoder` and `triq-kex-timing-oracle`);
  martinfeussner/NGCC-Signature-Audit (README); ISYRHH/CodeBasedEstimator (README); yonggewang/ClaudeAI NGCC survey
  (edition of 2026-11-23, full text extracted and searched); anthropics/crypto-notes (commit history of the FAEST
  note: initial release 2026-12-22).
- **Specifications**: Galas `sign-12-spec.pdf` (text extracted; sections on the fixed key bits read). Other
  specifications were not opened; what the tracker says a specification states is taken from the tracker.
- **PQC-X** (https://pqaic.org/ngcc/, generated 2026-12-21): candidate pages of all 18 units read. It adds two findings
  of its own for these units (FLIT failure rate, YuanYang.KEM overflow locator); neither states an attack cost.
- **arXiv**: API search for all 18 names and for NGCC: nothing on any unit. One general hit, arXiv:2612.20473
  (2026-12-13), is a report on the first week of the evaluation.
- **NOT readable: IACR ePrint, entirely.** Search, abstract pages and PDFs all returned HTTP 403 in this run. I did
  not run ePrint full-text search for the 18 names; I ran four web-search queries instead, which returned only papers
  the ledger already cites (2026/2232, 2250, 3050, 3132, 2266) plus 2026/2235 (held in the ledger for AIMer). The
  bodies of 2026/2232 (Xiong-Wang), 2026/2250 (Xiao), 2026/2994 (Decoding Cost Lens), 2026/1486, 2026/1821 and
  2026/1305 were not read. Consequence: an ePrint-only result on one of the 18 that neither the tracker, the forum,
  nor a web search surfaces would not have been found.
- hexagonmath.org preprint 2612.05516v1 (behind tracker rows sign-26-13 and kem-31-10): record page read; posted
  2026-12-21, after the cut-off.

## Rule check against the tracker snapshot

Re-implemented `classify()` and applied it to every snapshot record of the 18 reports dated <= 2026-12-07: 127
records, all present in the ledger by finding id, 0 with a class other than the rule's. None is design-layer and
Critical. The 15 implementation-layer Critical records (listed in the table above) are mapped to `implementation` by
rule. Several of them state a below-level cost for a submitted parameter set of the code as shipped (sign-04-2: about
2^123.3 at CEDRUSALPHA-160f with 2^64 signatures; sign-06-1, -2, -5, -6: 256-bit caps and shrunken challenge spaces at
the 384/512 sets; sign-26-2: 2^123.63 / 2^247.25 from missing grinding; kem-27-1: 2^256 against 512; kem-40-5: 2^440
against 512). These are the category `RESULTS.md` already rejected ("a limit of the rule, not of recall"); I add them
to that count (15 rows in 10 of these 18 units) and do not report them as misses.

---

## 1. CEDRUS-alpha (`ngcc-cedrus-alpha`)

**Verdict: no miss found; one row flagged for class review (sign-04-4).**

- sign-04-4, 2026-10-04, tracker High / design / Confirmed, ledger `estimate-drop` (rule: High with "below" in the
  title). https://ngcc.dev/reports/sign-04.html . Tracker text: "Attacker public-H_msg work is below 2^77.6, below
  every claimed level." and "With exactly 2^64 signatures, the best specification-only 160f route instead has mean
  one-target success about 2^-161.74, so it does not break the 128-bit target." Signing-query means 2^71.2 to 2^77.5,
  all eight sets; scaled forgeries and full-parameter FORC splices run, the full attack not.
- Source: M. Feussner, PKC forum, 2026-10-04,
  https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/LKP3BFFIZPFG5R5YTRC6WDLY7XPW7CKK/ :
  "The submitted materials specify no per-key lifetime cap that excludes the attack."
- Designers (qinzhen, 2026-10-06, message PHBGZEGG6FDSRUOF77MICFWN55GBIJXV): "It does not, by itself, demonstrate a
  break within the query range for which the original parameters were selected."; they will re-run the parameter
  search with 2^80 in place of 2^64.
- Why flagged: the call evaluates signatures against up to 2^80 chosen messages (tracker policy page, quoting the ICCS
  Evaluation Criteria) and the specification sets no cap, so the forgery is inside the evaluation budget and below
  every level. Why it may be rejected: the call requires only 2^64 messages per key, the parameters were chosen for
  2^64, and within 2^64 the specification-only attack is above target; the tracker's own rule keeps such findings at
  High ("within the per-key usage model that the candidate claims or supports"). The ledger treats CEDRUS+C sign-03-2,
  the same mechanism, the same way (`estimate-drop`), and the audit left Phoenix (1 to 5 bits, after 2^64 signatures)
  as borderline. The MQOM confirmed miss differs: that attack works at the 2^64 limit. Proposed class if accepted:
  `break-theoretical`, all-params, about 2^77.6 hash work with 2^71 to 2^77.5 signatures, not run at full size.
  Confidence it should be severe: low to medium.
- Not counted: sign-04-1 and sign-04-2 (implementation layer; sign-04-2 Probable, 2^123.3 at 160f with 2^64
  signatures because the code truncates chain addresses to eight bits; the specification uses 32 bits).
- MechCrypto: Low/implementation (blind run); the 2026-12-06 run re-derives sign-04-4 (High, design), public
  2026-12-21. Wang survey: "lead: FORC accumulation". PQC-X: "Minor".
- Searched: ngcc.dev sign-04; forum search (13 results, both pages) and the three messages above; MechCrypto x3;
  Feussner repository; Wang survey; PQC-X; GitHub issues; arXiv; web search.

## 2. COMPASS-SIG (`ngcc-compass-sig`)

**Verdict: no miss found.**

- Design-layer rows are proof gaps without a cost (sign-06-7 Medium, -10 and -11 Low; forum posts of Haotian,
  2026-10-24, "not a forgery claim", and Zhinan Wang, 2026-11-20). Held as `structural-flaw`.
- Four Critical rows are implementation layer: the submitted code caps the 384/512 sets at 256 bits in four places
  that the specification does not (Sun Shuzhou's post of 2026-10-02 says "explicitly not an attack report" and that
  the code "deviates from the specification's sampler"). Rule gives `implementation`.
- MechCrypto: Low (blind run); 2026-12-04 run Low ("challenge-space forgery ceiling", public 2026-12-21);
  2026-12-06 run "No valid security finding". Wang survey: design standing, code broken. No Feussner or Xiong-Wang
  package.
- Searched: ngcc.dev sign-06; forum search (10 of 11 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues;
  arXiv; web search.

## 3. Galas (`ngcc-galas`)

**Verdict: no miss found on or before the cut-off.** Two Critical design findings follow on 2026-12-11; see the
section "First public before cut-off, tracker-dated after".

- On or before the cut-off the only design-layer row is sign-12-3 (Low: same-key S/F signatures give the key, outside
  single-profile EUF-CMA; Feussner, forum 2026-10-01). `structural-flaw`.
- sign-12-1 and sign-12-2 (Critical) are implementation layer (fixed key-generation seed; 32-bit length truncation).
- ePrint 2026/2235 (null-branch witness attacks) names Galas only in a list of designs according to a web-search
  summary; the paper was not readable. The Galas specification states that key generation rejects zero S-box inputs.
- MechCrypto 2026-12-04 run (public 2026-12-21): "no attack below the 2^lambda -2 key-search baseline has been found".
- Searched: ngcc.dev sign-12; forum search (5 results, all read as listed); specification text; MechCrypto x3 and its
  Galas README; Feussner repository; Wang survey; PQC-X; GitHub issues 66, 149, 163, 175, 177, 204; arXiv; web search.

## 4. SQIsign2D-push1/2 (`ngcc-sqisign2d-push-half`)

**Verdict: no miss found; one row flagged for a consistency decision (sign-26-1).**

- sign-26-1, 2026-09-23, tracker High / design / Lead, ledger `structural-flaw` (rule: High without "below").
  Source: GitHub issue 10 (Y. Luo, 2026-09-23, https://github.com/ngcc-dev/ngcc-harness/issues/10). The prime sizes
  rest on the p^(1/2) cost that Wesolowski's p^(1/3) algorithm (ePrint 2026/1486) superseded. Tracker: "no
  candidate-specific below-target cost or full-size key recovery has been established"; a first-order scaling of a
  published estimate for a nearby prime gives 2^[140.9, 145.7] gates for the Level-1 prime (254.6 bits), and "its
  midpoint is above the roughly 2^143-gate AES-128 reference, and its interval crosses that reference."
- Why flagged: correction 12 reclassified the NIST SQIsign row for the same paper from `estimate-drop` to
  `category-drop` because the designers enlarged every prime (about 326 bits now for the 128-bit level). SQIsign2D-
  push1/2 Level-1 uses a 254.6-bit prime chosen by the rule the SQIsign team abandoned. Why it may be rejected: the
  reclassification rested on the designers' own statement and parameter change; here I found no statement from the
  SQIsign2D-push team (forum thread: five messages, none on prime sizing), no parameter change, and no cost for this
  prime. If the second pass moves it, the same decision applies to `ngcc-sqisign2d2` sign-25-2 and `ngcc-niike`
  kex-08-6 (same wording, same class). Proposed class if accepted: `category-drop`, one-param (Level 1), no cost.
  Confidence it should be severe: low.
- sign-26-2 (Critical): the reference code omits the challenge grinding, 2^123.63 / 2^247.25 hash trials after one
  signature; implementation layer by the tracker, `implementation` by rule.
- MechCrypto 2026-12-06 run (public 2026-12-21, after the cut-off): "a keyless universal forgery of the Release
  reference verifier at all four submitted parameter levels"; its authors file it under the implementation layer.
  The tracker holds only the related proof-gap entry sign-26-9 (2026-12-12). Outside the question on both counts.
- Searched: ngcc.dev sign-26; forum search (5 results); issue 10 with reply; MechCrypto x3 and its README; Wang
  survey; PQC-X; arXiv; web search (no SQIsign2D-push paper found).

## 5. Aigis-Enc+ (`ngcc-aigis-enc-plus`)

**Verdict: no miss found.**

- No design-layer finding on any source. kem-01-1 (Critical, run): the implicit rejection does not take effect, so
  modified ciphertexts return the real key; implementation layer; the team fixed it on 2026-09-22 (forum message
  GGSOU5DK46JKEP27W2B3KRRAJWCW7CLZ). The MechCrypto blind run and, per a web-search summary of its table of contents,
  the Xiong-Wang paper (ePrint 2026/2232) report the same defect. The ledger has no 2026/2232 row for this unit; that
  row would be `implementation` and changes nothing. PDF not read.
- LLM-assisted report of 2026-10-13 (thread 7GVGL2Z2NBJHFZNFP6MNHFWC35GPHMOP): maintainer's reply the same day, "no
  new finding; the submitted shared-secret lengths are correct".
- Searched: ngcc.dev kem-01; forum search (7 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 6. BW-KEM (`ngcc-bw-kem`)

**Verdict: no miss found.**

- Considered and rejected (cost-model-only, the category of the NTRU row in `RESULTS.md`): an LLM-assisted report of
  2026-10-13 priced BW-KEM under target. Maintainer's reply, 2026-10-13
  (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/6ST3MPPL4PZYJ6A4ZIEJL7AQY42WESFD/): the
  figures "fall below target only under Core-SVP with dual-hybrid costing", a metric that "would also place
  ML-KEM-1024 below 256 bits"; "MATZOV-style costs clear every set". Wang survey: core-SVP 0.7 to 3.2 bits above the
  claims.
- Considered and rejected (placeholder hash, the category of DOVE and Octarine): Shanghai AI Lab, 2026-10-29 (message
  PWYHNRQMJOSCR2BLYKQI7HI3N3CRYGDL): in C512 the decryption key follows from the public key through the contest's
  `pseudohash_1024`; the authors say it "concerns the original test instantiation rather than BW-KEM instantiated with
  a secure hash function". Same post: Grover search over the message space (2^64 iterations at C128 against the
  80-bit quantum target). Maintainer, 2026-10-30: generic, and "query count alone therefore does not establish that
  BW-KEM falls below the target." Neither was filed. If the second pass counts generic Grover message search by
  iteration count, C128 would be affected; I do not.
- Searched: ngcc.dev kem-08; forum search (10 of 11 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues 88,
  105; arXiv; web search.

## 7. C-Multi-UR-AG (`ngcc-c-multi-ur-ag`)

**Verdict: no miss found.**

- Decoding Cost Lens (forum post of 2026-11-24, thread MJW5ZUNQTBEOZZALFR7ADNALFE23OUYP): names four schemes below
  target (BAG-Loong, BAG-Piglet, BRA, NSS-HQC); C-Multi-UR-AG is not one. Paper (ePrint 2026/2994) not read.
- Wang survey: "Standing ... no design-level weakness"; maintainer's review of 2026-11-02: "C-Multi-UR-AG's toy
  analysis gives no below-target attack." LLM-assisted report of 2026-10-14: no new finding.
- kem-10-3 (Critical): ignored padding bits, implementation layer. MechCrypto blind run: proof gap in the failure
  term, `structural-flaw` in the ledger.
- Searched: ngcc.dev kem-10; forum search (19 results, both pages; the tenth of page 2 not shown); MechCrypto x3;
  Decoding Cost Lens README; Wang survey; PQC-X; arXiv; web search.

## 8. DKEM (`ngcc-dkem`)

**Verdict: no miss found.**

- Design rows kem-13-1 and kem-13-2 (Medium): binding and contributory-key properties, no IND-CCA or key recovery.
  MechCrypto: proof gap at 2^80 queries. DKEM-512 honest failures (about 2^-11 against a stated 2^-167) come from a
  16-bit overflow in the code; the team confirmed and fixed it (forum, 2026-09-30); implementation layer.
- Searched: ngcc.dev kem-13; forum search (9 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 9. FLIT (`ngcc-flit`)

**Verdict: no miss found.**

- One design row (kem-15-8, Low, a specification error). kem-15-3 (Critical): the FIPS202 builds never seed their
  generator; implementation layer. Forum reports are implementation defects (equality check, interoperability).
- After the cut-off and not severe: GitHub issue 315 (2026-12-20) and PQC-X `flit-1`: stated failure rates 8 to 16
  bits optimistic for Flit128/Flit256; no attack cost.
- Searched: ngcc.dev kem-15; forum search (6 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 10. Mithril (`ngcc-mithril`)

**Verdict: no miss found.**

- kem-22-1 (Medium, design, Confirmed): the specified decryption offset has the wrong sign, Mithril-256 honest
  sessions can disagree; designers' erratum on the forum, 2026-09-22. No attack cost. Shanghai AI Lab, 2026-11-16: a
  proof hypothesis not met and inconsistent estimate scripts; no attack. MechCrypto: proof gap.
- Searched: ngcc.dev kem-22; forum search (3 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 11. Mito (`ngcc-mito`)

**Verdict: no miss found.**

- Shanghai AI Lab, 2026-11-09
  (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/767XHHZ62MOHOCT2V6HBJT43R6FTXOZV/):
  folded-search and seed-filtering estimates 10 to 23 bits under the designers' figures, lowest 175.5 against 128 and
  528.0 against 512; "Note that the estimates are still above the required security bits." Not in the ledger; it
  would be `estimate-drop`, not severe. The same post's key recovery on Mito-1-128 needs the inner decoder's outputs
  to be observed (a side-channel model).
- Considered and rejected (placeholder): GitHub issue 75 (2026-12-04,
  https://github.com/ngcc-dev/ngcc-harness/issues/75): key recovery in about 2^440 trials at the 512-bit sets because
  the contest's SM3 DRBG has a 440-bit state. Maintainer, 2026-12-05: "That DRBG is the contest's placeholder for a
  perfect DRBG, and its internal width is not a candidate finding under our rules." No finding id.
- Decoding Cost Lens: Mito not among the four schemes below target. Wang survey: margins of at least 65 bits.
- Searched: ngcc.dev kem-23; forum search (3 results); issue 75 with reply; MechCrypto x3; Decoding Cost Lens README;
  Wang survey; PQC-X; arXiv; web search.

## 12. MORNING-Scabbard (`ngcc-morning-scabbard`)

**Verdict: no miss found.**

- kem-24-3 (2026-11-14, High / design / Probable, `structural-flaw`): the failure analysis omits a residual; lower
  bound on the Scabbard-256 failure rate about 2^-66 as specified against a claimed 2^-125. Tracker: "No
  failure-boosting or key-recovery attack was attempted." A failure rate above the claim without an attack cost is a
  proof gap under `PROTOCOL.md`.
- Same forum post (Shanghai AI Lab, 2026-11-12, message B2RYPKXMBW55CE4HBVGTBUI4IQMO2PC7): long-term key recovery in
  3,168 / 4,608 / 9,216 decapsulation queries, run. It needs the caller to declare a ciphertext length of zero, which
  skips the re-encryption check: an API defect of the code (kem-24-2, Low, implementation), not an in-model attack.
  Also a core-SVP figure of 122.9 bits for Scabbard-128 from truncated public-matrix coefficients in the code
  (kem-24-4, Medium, implementation; the authors: "not yet an end-to-end key-recovery result").
- ePrint 2026/2250 is held for this unit (`structural-flaw`).
- Searched: ngcc.dev kem-24; forum search (4 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues 223 to 225,
  312; arXiv; web search.

## 13. NTRE (`ngcc-ntre`)

**Verdict: no miss found.**

- kem-27-1 (Critical): the code derives NTRE-512 keys from a 256-bit seed where the specification asks for 512;
  the team confirmed it (forum, 2026-09-28) as a constant in the submitted code. Implementation layer.
- Considered and rejected (placeholder): X. Jin (CertiK), forum, 2026-11-15: NTRE-512 shared keys lie in at most
  2^392 values "with the ICCS XOF"; not run; not filed by the tracker.
- Searched: ngcc.dev kem-27; forum search (5 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 14. QIMEN-PIKE (`ngcc-qimen-pike`)

**Verdict: no miss found; one contested claim noted.**

- Sun Shuzhou, forum, 2026-10-01
  (https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/HKC2JLEC7CWIQHGV22RUQDIFSPI55LZT/): a
  shared torsion mask leaks a square-coset constraint on the secret degree (about 2 bits). The post prices key
  recovery at 2^76.84 (quantum, line 80), 2^125.65 / 2^251.30 (lines 128 / 256) and 2^253.30 / 2^506.61 (lines 256 /
  512), and says "The crossings are cost-accounting statements, not executed attacks." and "no key was recovered at
  formal parameters." By the post's own caveat, under the specification's accounting the lines are not crossed.
- Tracker (kem-31-4, Medium / design / Confirmed, ledger `structural-flaw`): "The post's below-target figures come
  from its baseline candidate accounting, not from this filter alone"; charging the roughly 2^36 field operations per
  surviving candidate "closes the few-bit margin". No reply from the designers on the forum.
- Not counted: a few-bit shortfall under a contested cost convention that the independent check did not accept
  (the category of the rejected MQOM items). If the second pass prefers the original-plus-refutation convention of
  `SCHEMA.md`, the pair would be `break-theoretical` (2026-10-01, all-params, not run) and `claim-refuted`.
  Confidence that it is a severe event: low.
- kem-31-2 (Critical): non-canonical encodings, one-query malleability; implementation layer. A web-search summary
  says ePrint 2026/2232 has a section on the same one-query attack; the ledger has no 2026/2232 row for this unit,
  and that row would be `implementation`. PDF not read.
- Rows after the cut-off: kem-31-10 (Low, Lead) points to an unverified preprint posted 2026-12-21.
- Searched: ngcc.dev kem-31; forum search (4 results); MechCrypto x3; Wang survey; PQC-X; arXiv; web search.

## 15. Weaver (`ngcc-weaver`)

**Verdict: no miss found.**

- Xiong and Wang (forum 2026-10-01; artifact `weaver-bch-decoder`): the submitted WeaverKEM-256 does not decode its
  high BCH layer, real failure rate about 2^-45.5 to 2^-47.5 against a claimed 2^-231.7; the package README:
  "Scope: implementation-level", "no key recovery". The same post notes the SM3 placeholder caps Weaver-2048
  (placeholder category). Design row kem-39-6: a proof gap.
- Searched: ngcc.dev kem-39; forum search (7 results); Xiong-Wang README; MechCrypto x3; Wang survey; PQC-X; arXiv.

## 16. YuanYang.KEM (`ngcc-yuanyang-kem`)

**Verdict: no miss found.**

- kem-40-5 (Critical; also X. Jin, forum, 2026-11-11): the code passes 55 of 64 seed bytes to the DRBG, a 2^440
  distinguisher at the 512-bit level, not run. The truncation is in the candidate's own code, so the tracker files it
  (unlike Mito above) but under the implementation layer; rule gives `implementation`. Same kind as the rejected
  Amoeba kem-02-8.
- kem-40-8 (2026-12-03, Medium, design): estimated failure rates 2^-112.8 / 2^-237.1 / 2^-472.9, above the scheme's
  own 2^-lambda criterion; "no failure-based attack shown". `structural-flaw`.
- Searched: ngcc.dev kem-40; forum search (3 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 17. ADKEX (`ngcc-adkex`)

**Verdict: no miss found.**

- kex-01-1 (Medium, design): the no-matching-session theorem over-claims; the team accepted that the claim "was
  overstated" (forum, 2026-10-01, as relayed). kex-01-4 (Medium): identity misbinding when duplicate keys can be
  registered; "no break of the distinct-key formal model". Wang survey: standing.
- Searched: ngcc.dev kex-01; forum search (8 results); MechCrypto x3; Wang survey; PQC-X; GitHub issues; arXiv.

## 18. TriQ-KEX (`ngcc-triq-kex`)

**Verdict: no miss found on or before the cut-off; one row flagged for class review (kex-09-6).** A Critical design
finding follows on 2026-12-12; see the next section.

- kex-09-6, 2026-12-05, tracker High / design / Confirmed, ledger `structural-flaw` (rule: High without "below").
  Source: GitHub issue 78 (B. S. Das, 2026-12-05, https://github.com/ngcc-dev/ngcc-harness/issues/78). Reflecting the
  initiator's ciphertext cancels two of the three session-key terms; tracker: it "gives an initiator session with no
  matching session whose key a keyless attacker computes; no break is claimed for a model that excludes
  self-sessions". All four sets, reference and optimized, run against the unmodified libraries. Maintainer: "The
  rating is high rather than critical because the specification is silent on self-sessions rather than explicitly
  covering them."
- Why flagged: a session key was computed on real hardware against the submitted design, which is the wording of
  `break-practical`. Why it may be rejected: it needs the initiator's peer key to be its own; the specification
  neither covers nor excludes that case; `SCHEMA.md` says to pick the weaker class when in doubt; the ledger's
  comparable Medium rows (copied-key misbinding) are `structural-flaw`. Proposed class if accepted: `break-practical`,
  all-params, run. Confidence it should be severe: low.
- Timing oracle (Xiong-Wang, 2026-09-30): side channel, key recovery "in progress" in the artifact; held.
- Wang survey (2026-11-23): "standing".
- Searched: ngcc.dev kex-09; forum search (7 results); issues 78 and 246 with replies; Xiong-Wang README;
  MechCrypto x3; Decoding Cost Lens; Wang survey; PQC-X; arXiv; web search.

---

## First public before cut-off, tracker-dated after (the 18 units)

The 18 units have 28 tracker findings dated after 2026-12-07. Three are design-layer Critical; none of the three was
stated for its candidate by any source I found before the tracker's own source. I do not count any as a miss.

| finding | unit | tracker date | ledger class (held back) | tracker's source and its date | earlier public material | same finding, same candidate, before cut-off? |
|---|---|---|---|---|---|---|
| sign-12-8 | Galas | 2026-12-11 | category-drop | GitHub issue 177, created 2026-12-10T22:43Z | The fact is in the submitted specification (published with the candidates, September 2026): key generation sets k[0] = k[1] = 1 and the text says "it is not treated as lowering the nominal λ-bit classical or λ/2-bit Grover baseline". Nobody called it a shortfall before issue 177. MechCrypto's report dated 2026-12-04 uses "the 2^lambda -2 key-search baseline", but was first public on 2026-12-21. | No (the fact yes, the finding no) |
| sign-12-9 | Galas | 2026-12-11 | category-drop | maintainer's own check after GitHub issue 175 (ReSolveD-alpha, created 2026-12-10T22:43Z); Galas named in his reply of 2026-12-11T09:40Z | The same class of shortfall was public for SYDO on 2026-10-01 (Xiong and Wang, forum, message HMZS3BAVGCFDQRAQKQU3UZ7DZT7EF524: "both trees enforce wgrind-2 zero bits, giving soundness lambda-2 for all six sets"; tracker sign-28-1), with a general remark to other VOLE-in-the-head submissions that names none. | No |
| kex-09-11 | TriQ-KEX | 2026-12-12 | category-drop | GitHub issue 246, created 2026-12-12T20:01Z | The same estimate was public for the separate unit TriQ-KEM on 2026-11-01 (kem-37-3, held as `category-drop` for `ngcc-triq-kem`; Y. Wang's forum post; maintainer's post of 2026-11-02, which does not mention TriQ-KEX). The Wang survey of 2026-11-23 says: "The tracker does not confirm that NEV-AKE and TriQ-KEX use the NEV and TriQ-KEM candidates as their cores." | No (derivable from 2026-11-01, not stated) |

Other after-cut-off findings of the 18 units with an earlier public source (none in a severe class):

- sign-12-10 (Galas, Medium, implementation, 2026-12-12): "independently reported earlier by LK-PQC-Hunter", PKC forum
  2026-11-17 (message RTIH2ZHFETWODD3W4KX3LIYX5YKSWOFA). Lag 25 days.
- kem-10-8 (C-Multi-UR-AG, Medium, side-channel, 2026-12-22): "first noted in the 2026-11-15 constant-time review" on
  the tracker's own side-channel pages. Lag 37 days.
- kem-39-12 (Weaver, High, implementation, 2026-12-09): GitHub issue 156, 2026-12-08; after the cut-off either way.
- kem-23-7 (Mito, Medium, design, 2026-12-16): rests on a pqc-forum post of 2026-12-15 about HQC; after the cut-off.
- sign-26-13 and kem-31-10 (Low, Lead, 2026-12-23): preprint posted 2026-12-21.
- The remaining 19 are 16 implementation or side-channel entries, sign-12-11 (High, design, proof gap; Part 2 row 22),
  sign-26-10 (Low, design) and kem-10-9 (withdrawn), filed from GitHub issues created between 2026-12-11 and
  2026-12-24, from a repository released 2026-12-22, or from the tracker's own work; no earlier source found.

---

## Part 2. Does tracker dating lag first disclosure? The 25 held-back Critical/High design findings

`ngcc_tracker_after_cutoff.csv` holds 204 rows; 25 are design-layer and Critical (14) or High (11) on the tracker.
The rule maps the 14 Critical ones to a severe class; the 11 High ones are `structural-flaw` (none has "below" in its
title), so only the first 14 can bear on first-severe-event dates.

For each I (a) took the source the tracker cites and dated it, and (b) looked for an earlier public statement of the
same finding for the same candidate: forum search for the scheme, MechCrypto blind run (public 2026-11-24),
Xiong-Wang artifact, all GitHub issues created up to 2026-12-09, Wang survey for the key-exchange candidates.

| # | finding | candidate | sev. / status | ledger class | tracker date | tracker's source (date) | lag | earlier public statement of the same finding for this candidate |
|---|---|---|---|---|---|---|---|---|
| 1 | sign-19-13 | Phoenix | C / Confirmed | category-drop | 2026-12-12 | Xiong and Wang, PKC forum (2026-09-30) | **73 d** | **Yes.** Message BTLYN5WHC5XIH7IWI44Y6KBIQRCUWZYU, 2026-09-30: "512s : ~507.3 (claim 512; ~4.7 bits short)". Already recorded in `RESULTS.md`. |
| 2 | sign-21-9 | ReSolveD-alpha | C / Confirmed | category-drop | 2026-12-11 | issue 175 (2026-12-10) | 1 d | None found (10 of 23 forum results seen). Class public for SYDO since 2026-10-01. |
| 3 | sign-05-9 | Chinith | C / Confirmed | category-drop | 2026-12-11 | maintainer's check after issue 175 (2026-12-11) | 0 d | None found. Same class as SYDO. |
| 4 | sign-12-9 | Galas | C / Confirmed | category-drop | 2026-12-11 | same | 0 d | None found. Same class as SYDO. |
| 5 | sign-13-9 | GreatWall | C / Confirmed | category-drop | 2026-12-11 | same | 0 d | None found. Same class as SYDO. |
| 6 | sign-14-9 | Lynxer | C / Confirmed | category-drop | 2026-12-11 | same | 0 d | None found. Same class as SYDO. |
| 7 | sign-12-8 | Galas | C / Confirmed | category-drop | 2026-12-11 | issue 177 (2026-12-10) | 1 d | The fact is in the specification since submission; not called a shortfall before. |
| 8 | sign-14-10 | Lynxer | C / Confirmed | break-practical | 2026-12-11 | issue 187 (2026-12-11) | 0 d | None found. Feussner's post of 2026-09-27 on the other Lynxer sets says the 160-bit sets "are outside the scope of this attack." |
| 9 | sign-24-8 | Sigurd | C / Confirmed | category-drop | 2026-12-11 | issue 174 (2026-12-10) | 1 d | None found. |
| 10 | sign-24-9 | Sigurd | C / Confirmed | break-theoretical | 2026-12-11 | issue 179 (2026-12-11) | 0 d | None found. The forum posts of 2026-09-27/29 concern the chunked code of the submitted implementation (sign-24-1), not the specified single code. |
| 11 | kex-09-11 | TriQ-KEX | C / Confirmed | category-drop | 2026-12-12 | issue 246 (2026-12-12) | 0 d | None found. Parent kem-37-3 (TriQ-KEM) public 2026-11-01. |
| 12 | kex-03-19 | CreTAKE | C / Probable | break-theoretical | 2026-12-12 | issue 248 (2026-12-12) | 0 d | None found. Parent sign-02-3 (BiT) public 2026-10-17; a different BiT leak was applied to CreTAKE on 2026-10-17 (kex-03-9). |
| 13 | kex-03-20 | CreTAKE | C / Lead | break-theoretical | 2026-12-12 | issue 249 (2026-12-12) | 0 d | None found. Parent kem-41-6 (ZEN) public 2026-12-03. |
| 14 | kex-05-14 | Loom | C / Probable | break-theoretical | 2026-12-12 | issue 247 (2026-12-12) | 0 d | None found. Parent sign-23-3 (Shuttle) public 2026-10-17; X. Jin's forum post of 2026-11-15 makes the seed-enumeration point for Shuttle, not Loom. |
| 15 | sign-18-9 | Origami | H / Proof gap | structural-flaw | 2026-12-11 | issue 164 (2026-12-10) | 1 d | None found. |
| 16 | sign-18-10 | Origami | H / Proof gap | structural-flaw | 2026-12-11 | issue 164 (2026-12-10) | 1 d | None found. |
| 17 | sign-13-10 | GreatWall | H / Proof gap | structural-flaw | 2026-12-21 | issue 318 (2026-12-20) | 1 d | None found. |
| 18 | sign-27-8 | SQIsignTriangle | H / Proof gap | structural-flaw | 2026-12-11 | tracker's own, no source cited | n/a | None found. X. Jin's post of 2026-11-15 is about a different step of Theorem 4 (sign-27-7). |
| 19 | sign-27-11 | SQIsignTriangle | H / Confirmed | structural-flaw | 2026-12-12 | D. Ray, ePrint 2026/1305 (last revised 2026-07-08 per a web-search summary; page not readable) | n/a | The result is about NIST SQIsign and predates the NGCC publication; I found no earlier application to SQIsignTriangle. Not a severe class. |
| 20 | sign-23-9 | Shuttle | H / Proof gap | structural-flaw | 2026-12-24 | Shuttle team, PKC forum (2026-12-23) | 1 d | None found (10 of 14 forum results seen). |
| 21 | sign-05-14 | Chinith | H / Proof gap | structural-flaw | 2026-12-22 | anthropics/crypto-notes FAEST proof notes (repository's initial release 2026-12-22) | 0 d | None found. |
| 22 | sign-12-11 | Galas | H / Proof gap | structural-flaw | 2026-12-22 | same | 0 d | None found. |
| 23 | sign-14-11 | Lynxer | H / Proof gap | structural-flaw | 2026-12-22 | same | 0 d | None found. |
| 24 | sign-21-10 | ReSolveD-alpha | H / Proof gap | structural-flaw | 2026-12-22 | same | 0 d | None found. |
| 25 | sign-28-11 | SYDO | H / Proof gap | structural-flaw | 2026-12-22 | same | 0 d | None found. |

Counts:

- **Listed: 25** (14 Critical, 11 High). **Tracker-cited source located and dated: 24 of 25** (one, sign-27-8, cites
  none). Opened directly in this run: 11 GitHub issues behind 16 findings, 2 forum posts, 1 repository history behind
  5 findings. Not opened: ePrint 2026/1305 (date from a web-search summary).
- **Independent search for an earlier source: all 25**, with these gaps: ePrint could not be searched at all; forum
  result pages beyond the first were not read for Lynxer, ReSolveD-alpha, Chinith, Shuttle, CreTAKE and Loom; Phoenix
  was not re-searched (its post was re-opened). So no finding is "unchecked", and none is checked against ePrint.
- **Same finding public for the same candidate on or before 2026-12-07: 1 of 25** (Phoenix sign-19-13, 73 days).
- **Tracker date within one day of the first public source found: 22 of 25.** The other two are sign-27-8 (no
  external source) and sign-27-11 (a 2026 result on another scheme, first applied to this candidate by the tracker).
- **Mechanism or fact public earlier, finding for this candidate not: 10 of 25**: the five QuickSilver challenge-
  budget rows (SYDO, 2026-10-01), the four key-exchange rows that inherit a component's finding (2026-10-17,
  2026-10-17, 2026-11-01, 2026-12-03), and Galas sign-12-8 (stated in the specification).

Reading for the paper. On this evidence the Phoenix lag is an exception, not the pattern: in December the tracker
files from GitHub issues within a day, and 16 of the 25 findings come from such issues. Tracker dating does not, in
general, lag first disclosure of a finding. What does happen is a different delay: a mechanism known for one
candidate (or a fact printed in a specification) is applied to sibling candidates weeks later. That affects when an
event exists at all, not how the tracker dates it; a ledger that dates events at first public statement per candidate
would reproduce the tracker's dates, to within a day, for 13 of the 14 severe-class rows. All 14 severe-class rows are after the cut-off
under either convention except Phoenix.

Limits of this reading: it rests on the tracker's own "Original source" lines plus forum search; it cannot see a
disclosure made only on ePrint or in a venue the tracker never linked. The tracker's policy page says the finding
date "is not the date of an external paper, forum post, commit, or site publication", so lags like Phoenix's can
occur wherever the tracker files from an older post; among findings dated on or before the cut-off this was not
measured here.

## Noted, outside the audit's question

- `ngcc-sqisigntriangle` sign-27-2 is Critical / design / Lead on the tracker and `structural-flaw` in the ledger;
  the rule as written in `ngcc_tracker_update.py` gives `break-theoretical` for Critical with status Lead (as it does
  for kem-41-6 and kem-11-6). Presumably one of the three v2.1 rows the re-implemented rule does not reproduce. Not
  one of my units, and the unit has other severe rows.
- MechCrypto's two December runs (report dates 2026-12-04 to 2026-12-08) were first public on 2026-12-21. Two of
  their results touch my units and are not on the tracker in that form: the SQIsign2D-push1/2 reference-verifier
  forgery (implementation layer) and a Low "challenge-space forgery ceiling" for COMPASS-SIG. Both after the cut-off.
- Two non-severe results on these units are absent from the ledger: the Mito cost estimates of 2026-11-09
  (`estimate-drop` at most) and the BW-KEM forum comment of 2026-10-29 (placeholder hash; generic Grover search).
- ePrint 2026/2232 may carry rows for Aigis-Enc+ and QIMEN-PIKE (implementation defects the tracker already holds)
  that the ledger does not attribute to that paper. Could not be checked: PDF unreadable.
