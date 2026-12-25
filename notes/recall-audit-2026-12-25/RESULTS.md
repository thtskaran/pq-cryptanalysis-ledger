# Recall audit: results (2026-12-25)

Protocol: `PROTOCOL.md` (written before any search). Sample: `sample.json`, 39 candidates the ledger recorded as
having no severe event by 2026-12-07. Searcher reports: `searcher_nist-pqc.md`, `searcher_nist-addsig.md`,
`searcher_kpqc.md`, `searcher_ngcc.md`. Every candidate miss below was then checked against its primary source in
a second pass; the passage read is quoted.

## Result

| process | sampled | confirmed misses | miss rate [exact 95% CI] | confirmed + borderline | rate [exact 95% CI] |
|---|---:|---:|---|---:|---|
| NIST PQC 2017 | 12 | 1 | 0.08 [0.00, 0.38] | 1 | 0.08 [0.00, 0.38] |
| NIST add. signatures 2023 | 10 | 2 | 0.20 [0.03, 0.56] | 3 | 0.30 [0.07, 0.65] |
| KpqC 2022 | 5 | 1 | 0.20 [0.01, 0.72] | 1 | 0.20 [0.01, 0.72] |
| NGCC 2026 | 12 | 0 | 0.00 [0.00, 0.26] | 1 | 0.08 [0.00, 0.38] |
| All | 39 | 4 | 0.10 [0.03, 0.24] | 6 | 0.15 [0.06, 0.31] |

About one in ten of the sampled "no severe event" candidates had one that the ledger lacked or held under a
weaker class. None of the four is a practical break; all are parameter-level shortfalls or attacks that need the
full signature budget. The four confirmed misses are corrected in the ledger (`data/ledger/CORRECTIONS.md`,
items 11 to 15). The rate is an estimate of what remains among the 50 unsampled no-event candidates (about five at the same rate);
it is not extrapolated into the survival figures.

## Confirmed misses (4)

**1. CRYSTALS-Dilithium (NIST PQC 2017): missing row. `category-drop`, 2021-02-08, one parameter set.**
The round-3 specification hashed the message to a 384-bit digest; a collision at about 2^192 gives a forgery, so
the level-5 set met level 4. Reported by the NIST team, disclosed by V. Lyubashevsky for the Dilithium team,
fixed in specification v3.1.
- Read: FIPS 204, Appendix D.1: the increase in the length of mu "corrects a security flaw that appeared in the
  third-round submission, where a collision attack against SHAKE256 with a 384-bit output would make it so that
  parameters targeting NIST security strength category 5 could only meet category 4 [32]".
- Read: reference [32], pqc-forum, "ROUND 3 OFFICIAL COMMENT: CRYSTALS-DILITHIUM"
  (https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BjfjRMIdnhM/m/W7kkVOFDBAAJ): the digest "is hashing
  to a 384-bit value ... but would need to be 512 for NIST level 5 security"; "Dustin and the NIST team pointed
  out to us".
- Not strong (post-attack cost 2^192). It is a first severe event for the unit that became ML-DSA, at age 3.1 y.

**2. SQIsign (additional signatures): under-classified row. `estimate-drop` -> `category-drop`, 2026-07-20.**
The ledger held Wesolowski's p^(1/3) algorithm for the supersingular isogeny problem (ePrint 2026/1486) as an
estimate change and noted that a parameter change "is not public in the sources read". It is public.
- Read: SQIsign specification v3.0 (PDF dated 2026-09-01, https://sqisign.org/spec/sqisign-20260901.pdf),
  Section 1: "It is this team's opinion that, in light of the new attack, SQIsign's parameters need to be
  revised"; list of changes, item (1): "Increased parameter sizes in reaction to the recently discovered attack
  [Wes26]". The level-III prime is now 27*2^500 - 1, which was the round-2 level-V prime; 65*2^376 - 1, the
  round-2 level-III prime, is listed among the level-I primes.
- Read: pqc-forum, "[OFFICIAL COMMENT] SQIsign lives", 2026-07-24, for the SQIsign team: the attack "will
  require careful re-consideration of the parameters".
- No cost is recorded for the round-2 sets (the specification gives estimates for the new primes only), so the
  row is not strong.

**3. MQOM (additional signatures): missing row. `break-theoretical`, 2026-07-28, level-I sets of v2.0 / v2.1.**
ePrint 2026/1542 (J. L. Delgado): the per-signature master seed is expanded with a zero salt, so two signatures
that repeat it reveal part of the secret and then the key; "at the Category-I limit of 2^64 signing queries, the
attack succeeds with probability about 0.39" (abstract page, read).
- Read: MQOM specification v3.0 (https://mqom.org/docs/mqom-v3.0.pdf), changes: "Several domain-separation issues
  have been fixed, including the salt-less root-seed expansion issue identified in [Del26]", with [Del26] =
  ePrint 2026/1542.
- Classed like the ledger's ALTEQ row of 2024-02-21 (seed reuse across signatures). No work figure is stated, so
  it is not strong.

**4. HAETAE (KpqC): missing row. `category-drop`, 2024-02-29, level-3 and level-5 sets.**
- Read: kpqc-bulletin, "Questionable use of symmetric primitives in Smaug-T and HAETAE"
  (https://groups.google.com/g/kpqc-bulletin/c/N3PJvnFMPb8), S. Kim, 2024-02-29: "mu in the reference code is 32
  byte regardless of security level"; "an attacker can forge HAETAE with L3, L5 security by making a
  mu-collision in the EUF-CMA game". HAETAE team, 2024-03-04: "We agree that the length of mu should be longer,
  which we made a mistake"; "It can be fixed using 512-bit mu, which was originally 256 bits".
- The ledger held this only under the same scheme's additional-signature unit (`addsig-haetae`, 2024-02-28) and
  as `structural-flaw`; that row is reclassified too, for consistency. Cost 2^128 against levels 3 and 5: not
  strong.
- Judgement recorded: the specification did not state the length and the reference code fixed it at 256 bits.
  It is counted because the submitted scheme, as implemented and tested, had the shortfall and its designers
  accepted it as a mistake; this is the same finding the ledger classes `category-drop` for Dilithium and for
  design-layer digest caps in NGCC.

## Borderline (2): reported, not applied

**RYDE (additional signatures).** The 2024-12-24 row (ePrint 2024/2070) is `estimate-drop`. The authors' slides
(CrypTO Conference, 29 May 2025, table "RYDE (Round I) bounds", read) give NIST I 147 -> 138 bits, NIST III
216 -> 210, NIST V unchanged. 138 is below the 143-bit floor the ledger applies elsewhere (SDitH, 143 -> 134.6, is
a `category-drop`), but neither the authors nor NIST say the set fell below its category; the comparison is the
reader's. Left as coded ("when in doubt, the weaker class").

**Phoenix (NGCC).** A forum post of 2026-09-30 (Xiong and Wang) put Phoenix's subset-resilience bound at about
126 / 254 / 507 bits against 128 / 256 / 512. The tracker filed it on 2026-12-12 as a Critical design finding
(sign-19-13), noting that only a verifier written from the specification is below the level (the submitted
verifiers cost about 2^131.6). The ledger dates tracker rows at the tracker's date, so the row sits after the
cut-off. Under first-public-date dating it would be a 2026-09-30 `category-drop`. Not applied: it would change
one row's dating convention and the shortfall is 1 to 5 bits on a specification-only verifier. It does show that
tracker dates can lag first disclosure (73 days here); the other held-back rows were not checked for this.

## Rejected, with reasons

- **NTRU (merged unit), NIST IR 8309 row:** ntruhps2048509 misses category 1 only under the non-local cost model;
  no attack is involved and the ledger's note already records the choice.
- **MATZOV rows for Dilithium and Saber:** coded `estimate-drop` by a documented choice that the paper reports as
  a sensitivity (Table 3).
- **MQOM, arXiv 2608.09699 and ePrint 2026/1704; RYDE, ePrint 2025/1303 (withdrawn):** claims the authors
  themselves withdrew or that stay within a few bits under a contested memory model.
- **Phoenix sign-19-4 and sign-19-8, Amoeba kem-02-8, YuanYang.DSA sign-34-5 (NGCC):** hash- or seed-width caps
  that the tracker files under the implementation layer because the code departs from, or stands in for, the
  specification. The ledger's rule maps that layer to `implementation`. The searcher estimates about 17 such
  Critical implementation-layer rows across 13 NGCC candidates. This is a limit of the rule, not of recall, and is stated in the paper's
  limitations; the rows were not re-read one by one.
- **DOVE, Octarine (NGCC):** forgery claims that rest on the competition's placeholder hash; the tracker re-scoped
  both.
- **Ouroboros-R:** counted as broken in Bernstein's 2023 list by extension from ROLLO; the attack paper evaluates
  the merged successor only.

## Noted by the searchers, outside the audit's question

- BIG QUAKE and Round2 rows for ePrint 2020/241 are `break-theoretical`; the authors' forum post says the attacks
  were implemented at the lowest parameter sets, so `break-practical` may be right. Both fall after the units'
  status dates. Not changed.
- ePrint 2026/3146 (received 2026-12-01) attacks GreatWall's Pylon function; GreatWall already has severe rows.
  Not added.
- Several non-severe results are absent from the ledger (listed in the searcher reports). They do not affect any
  analysis.

## Limits

Both passes were AI-assisted, like the ledger; ePrint PDFs could not be read by the searchers (abstract pages,
specifications, official reports and forum threads were). The audit shows the ledger is incomplete at roughly
this rate; it cannot show that nothing else is missing.

## Follow-up (same day)

The candidates this sample did not draw were then searched in full, and the two borderline cases above were
decided: see `CENSUS_PROTOCOL.md` and `CENSUS_RESULTS.md`. The census found 2 misses among the 49 unsampled
candidates, not the "about five" that this sample's rate suggested.
