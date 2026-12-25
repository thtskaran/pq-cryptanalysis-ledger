# Recall audit, searcher report: NIST-ADDSIG (10 sampled schemes)

Searcher pass, run 2026-12-25, cut-off 2026-12-07. Protocol: `PROTOCOL.md` in this folder. Nothing here has had the
second-pass check yet.

## Result in one view

| scheme | verdict | main source |
|---|---|---|
| FAEST | no miss found | - |
| HuFu | no miss found | - |
| Mirath | no miss found | - |
| MQOM | **candidate miss** (break-theoretical, Category I sets of v2.0/v2.1) | eprint 2026/1542 (2026-07-28) |
| PERK | no miss found | - |
| Raccoon | no miss found | - |
| RYDE | **candidate under-classification** (row 2024-12-24, estimate-drop -> category-drop, round-1 NIST-I set); medium-low confidence | eprint 2024/2070 + authors' slides |
| SPHINCS-alpha | no miss found | - |
| SQIsign | **candidate under-classification** (row 2026-07-20, estimate-drop -> category-drop, all round-2 sets); high confidence | SQIsign spec v3.0 (2026-09-01) on eprint 2026/1486 |
| TUOV | no miss found | - |

So: 1 candidate miss and 2 candidate under-classifications among 10. 7 of 10 "nothing found".

## Limits of this pass

- IACR ePrint serves PDFs behind a bot challenge that I did not try to get past. For ePrint papers I read the
  abstract page / OAI metadata record (title, authors, dates, abstract, revision history), not the full text. Where a
  number below comes from somewhere other than an abstract, the source is named.
- ePrint's own search only covers titles, abstracts and keywords. A paper that attacks one of these schemes without
  naming it there would not be found.
- pqc-forum was reached through web search plus direct reads of the threads named below; there is no full-text
  search of the list in this pass.
- The PQShield nist-sigs-zoo page carries no attack notes in the page text it serves (only round listings), so it
  added nothing.

---

## 1. FAEST — no miss found

Only non-severe items turned up: side-channel/fault work (eprint 2025/378 already in the ledger; 2026/2519 DPA,
2026/3019 and 2026/3064 fault attacks), reduced-round AES/Rijndael-EM analysis (2025/792, 2026/598: reduced
rounds only), and proof work (2026/164). The FAEST v3.0 changelog says the IV is now derived from the message
hash, which "avoids a possible multi-target attack" on the leaf commitments, and that one hash input was changed to
prevent malleability from 128-bit IV collisions (strong unforgeability only). Neither comes with a concrete cost
below a claimed category, and I found no public source that quantifies them. IR 8528 3.13 and IR 8610 3.5 report no
cryptanalytic shortfall.

Searched: IR 8528, IR 8610; ePrint search "FAEST" (28 hits read by title, 5 abstracts); FAEST spec v2.0 and v3.0
changelogs (faest.info); web search for pqc-forum FAEST comments and for a FAEST multi-target attack; NIST round-1
official-comment index (no FAEST file).

## 2. HuFu — no miss found

Nothing beyond the two rows already held (Saarinen's bit-flipping / buffer overflow thread; eprint 2025/548
side channel). eprint 2025/1176 gives CVP forgery estimates for HuFu but reports no shortfall in its abstract.
IR 8528 gives no reason for not advancing HuFu.

Searched: ePrint search "HuFu" (4 hits); web search for HuFu cryptanalysis; pqc-forum thread Hq-wRFDbIaU (via
search); NIST round-1 official-comment index (no HuFu file); IR 8528.

## 3. Mirath (unit from 2024-07-03) — no miss found

The 2026-11-03 row (eprint 2026/2733) is correctly an estimate-drop: the abstract gives a 3-6 bit gain for kernel
search, and Mirath v2.1.0 Tables 4-5 claim 158/225/301 (q=16) and 158/224/289 (q=2) bits, so every set stays above
143/207/272. The corrected Kipnis-Shamir estimates are stated to be above the best other attack. The Mirath
changelog (v2.0.0, v2.0.1, v2.1.0) records no parameter change made because of an attack ("MinRank parameters
remain unchanged"). IR 8610 3.6: not advanced for portfolio reasons, not security.

Searched: ePrint searches "Mirath", "MinRank", "MiRitH"; Mirath v2.0.0 / v2.1.0 specs (pqc-mirath.org); IR 8528 3.4,
IR 8610 3.6; NIST official comments (MiRitH file: implementation release only); web search for round-2 official
comments.

## 4. MQOM — candidate miss

**Source:** https://eprint.iacr.org/2026/1542 — "Signing-Key Recovery from Unsalted Root Expansion and Salt-Binding
Repair for MQOM v2", José Luis Delgado. Received 2026-07-28, one revision 2026-10-12. (Cited in the MQOM v3.0 spec
under its earlier title, "Passive full-key recovery for the MQOM v2 lineage from saltless root expansion".)

**What it shows (abstract):** MQOM v2 draws a fresh lambda-bit master seed `mseed` per signature and expands it into
the GGM root seeds with a PRG call whose salt input is always zero. Two signatures that repeat `mseed` therefore
share root seeds even with different salts; the opened sibling paths then cancel and reveal the first lambda bits
of the secret MQ solution, from which the attacker rebuilds the tree, the full secret and signs a fresh message.
Passive, classical EUF-CMA setting. "At the Category-I limit of 2^64 signing queries, the attack succeeds with
probability about 0.39." The abstract also claims cross-key, exhaustive-search and precomputation extensions, and
tests against the official implementation that recover keys and forge.

**What I checked myself:** the mechanism is in the specification as described. MQOM v2.0 (round-2 submission) and
v2.1: Sign samples `mseed <- {0,1}^lambda`; `BLC.Commit` computes
`(rseed[0..tau-1]) <- PRG(0^lambda, 0, mseed, tau*lambda)`; `GGMTree.Expand` sets `node[2] = rseed[e]`,
`node[3] = rseed[e] XOR delta`. With lambda = 128, 2^64 signatures give about 2^127 pairs against a 2^-128
collision chance, which matches the 0.39 figure.

**Designers' acknowledgement:** MQOM v3.0 changelog (2026-08-31, https://mqom.org/docs/mqom-v3.0.pdf): "Several
domain-separation issues have been fixed, including the salt-less root-seed expansion issue identified in [Del26]."

**Affected sets:** Category I instances of MQOM v2.0 and v2.1 (the submitted round-2 sets, still current on
2026-07-28). For Categories III/V the seed is 192/256 bits, so the collision needs far more than the 2^64 signatures
NIST allows; the abstract's figure is for Category I only.

**Proposed class:** `break-theoretical`, scope `some-params`, classical, not run at scale; outcome `fixed` (v3.0).
Claimed level 143 (2^128-class) versus an attack at about 2^64 signing queries with constant success probability.
The closest precedent in the ledger is the ALTEQ row of 2024-02-21 (seed reuse across signatures, classed
break-theoretical).

**Confidence:** high that the result is real, in scope, dated before the cut-off and accepted by the designers;
medium that the second pass will keep it as severe, because it needs the full 2^64 signature budget (about 2^76
bytes of signatures) and the designers describe it as a domain-separation fix. I could not read the paper body.

**Why the ledger does not cover it:** the two MQOM rows are the 2024 multi-key seed note and Polynomial XL;
`addsig_SOURCES.md` lists only 2026/615 and 2026/629 for 2026.

Other MQOM items found, none of which I count as a miss:

- arXiv 2608.09699 (Delgado, 2026-08-10), "Full-Key Recovery and Forgery from One MQOM v2.1 Signature": claims
  costs of 2^142.3 / 2^206.8 / 2^271.8 gates, just under 143/207/272. The author's own arXiv comment now reads
  "The separation against generic search was deemed not enough. As such, the attack is not considered to affect
  MQOM security". Under the schema this is an attack row plus a `claim-refuted` row, which `drop_refuted` removes.
- eprint 2026/1704 (Bouillaguet, Sauvage, 2026-08-16), "A decrementally-improved algorithm for Boolean MQ":
  1-4 bit gain on MQOM's Boolean sets and "attacks against MQOM that are 3-4 bits below the expected security
  level, but that suffer from huge memory complexities" (via the PGOW-MQ assumption of the correlated-tree
  variant). Borderline. MQOM v3.0 (one author is on the team) puts the best MQ attack on the Boolean sets at
  144/212/278 in its "more realistic" gate model (Table 24) and at 141/205/270 in a model it labels "unrealistic
  simplified" (Table 25); 143/207/272 are the floors. By the ledger's
  habit of taking the weaker class when the cost model is contested (MAYO 2024-04-30, AIMer 2024-12-26, LESS
  2025-02-14) I would file this as a missing `estimate-drop`, not a severe miss. Flagged so the second pass can
  decide.
- eprint 2026/615 (Feneuil, Rivain, 2026-03-28): the correlated-tree technique has no reduction to plain MQ
  (first lambda bits of the witness suffice for key recovery). Structural, no concrete cost. Already known to the
  ledger as "proof work, no rows".
- Checked for under-classification of the two existing rows: no. The 2024-02-21 seed note is a multi-key attack
  with lambda-bit seeds at every level (MQOM v1 spec: all seeds in {0,1}^lambda), not a single-key shortfall. For
  Polynomial XL, MQOM v2.0's own analysis calls the gain "modest (a factor of two for the largest examples)" at
  omega = 2.81; no source shows a round-1 set below its category (note MQOM-L1-gf31 was specified at 142.8 bits
  for FXL from the start).
- Fault attacks only: 2025/1895, 2025/1745, 2026/3019, 2026/3064.

Searched: ePrint searches "MQOM", "MQOM attack" (20 hits); arXiv API "MQOM"; MQOM v1.0, v2.0, v2.1, v3.0 specs
and changelog (mqom.org); pqc-forum thread tjhrrmv837w (read); web search for MQOM forum comments; IR 8528 3.5,
IR 8610 3.7.

## 5. PERK — no miss found

- eprint 2026/706 (2026-04-10), improved PKP cryptanalysis applied to PERK v2.2.0: the abstract says outright that
  "no parameter sets of PERK v2.2.0 fall below the NIST security levels", while recovery is below the designers'
  estimated bit-security. That is an `estimate-drop` the ledger lacks, not a severe event.
- eprint 2026/1711 (2026-08-17), PKP and PEP over extension fields (PERK v2 uses q = 2^11): the abstract claims new
  polynomial-time regimes and "novel insights into the security of PKP over extension fields" but does not say any
  PERK set is affected; two authors are on the PERK team. Not verified beyond the abstract.
- eprint 2026/631 (2026-03-31), algebraic attack on the relaxed PKP of PERK v1: targets the superseded round-1
  version (scope `variant`), and the abstract gives no cost against PERK v1 parameters.
- The existing 2024-10-24 structural-flaw row stands: I found no public result that puts a concrete cost on the
  round-1 r-IPKP assumption before PERK v2 replaced it. PERK's official comments (2023-10-16, 2024-06-16,
  2024-07-10) are releases and a size correction. PERK changelog v1.1.0 to v2.2.0: no change attributed to an
  attack. IR 8610 3.8: PKP progress "did not affect the parametrization of PERK".

Searched: ePrint searches "PERK", "Permuted Kernel" (36 hits); PERK v2.0.0, v2.2.0 specs and both improvement
notes (pqc-perk.org); NIST PERK round-1 official-comment PDF (read in full); IR 8528 3.6, IR 8610 3.8; web search on
2026/706 and 2026/1711.

## 6. Raccoon — no miss found

ePrint hits are masking / probing-model analysis (2024/1291, 2025/278, 2026/2015), implementations and threshold
or blind variants. No forgery, key-recovery or estimate result against the submitted sets. No NIST official-comment
file exists for Raccoon.

Searched: ePrint search "Raccoon" (20 hits); two web searches (general and pqc-forum/csrc); IR 8528; NIST round-1
official-comment index.

## 7. RYDE — candidate under-classification (medium-low confidence)

**Row concerned:** 2024-12-24, eprint:2024/2070, `estimate-drop`, all-params.

**Source:** https://eprint.iacr.org/2024/2070 — "Sneaking up the Ranks: Partial Key Exposure Attacks on Rank-Based
Schemes", D'Alconzo, Esser, Gangemi, Sanna, received 2024-12-24. Abstract: the attacks "lead to a natural
improvement of the best generic attack on RYDE without partial knowledge, reducing security levels by up to 9
bits." The per-set figures are in the authors' own talk slides (CrypTO Conference, Torino, 29 May 2025,
https://crypto.polito.it/content/download/2807/14366/file/01%20-%20Gangemi.pdf), table "RYDE (Round I) bounds",
bit security "RYDE submission" vs "This work": NIST I 147 -> 138, NIST III 216 -> 210, NIST V 283 -> 283.

**Claimed level:** RYDE round-1 spec, section 5.1 and Table 6 (section 9.3): levels 1/3/5 "correspond respectively to the security
of AES-128, AES-192 and AES-256"; best attack on (q,m,n,k,r) = (2,31,33,15,10) is 148 in log2 bit operations.

**Why it may be severe:** 138 is below the Category 1 floor of 143 that the ledger uses elsewhere (the SDitH row of
2023-07-31, 143 -> 134.6, is a `category-drop`). NIST III stays above 207 and NIST V is unchanged, so this would be
`category-drop`, scope `some-params` (RYDE-128F/S, the round-1 sets that were current on 2024-12-24). RYDE v2.0.0
(2025-02-05) uses new RSD parameters and lists this attack ("Guessing-enhanced GRS") in its analysis.

**Why confidence is only medium-low:** neither the abstract nor the slides say that RYDE falls below Category I;
the 143 comparison is mine (bit operations read as gates). I could not read the paper body, so the 147/138 pair is
from the authors' slides, not the paper. NIST did not treat it as a shortfall (IR 8610 cites the work only under
Mirath). The schema says to take the weaker class when in doubt, which is what the ledger did.

Other RYDE items, not misses:

- eprint 2025/1303 (Beeloo-Sauerbier Couvée, Wachter-Zeh, Weger), "Bumpy RYDE", received 2025-07-16: "all of the
  proposed RYDE parameters have to be updated: We can reduce the security of RYDE-1 to 104 bits, RYDE-3 to 153
  bits, and RYDE-5 to 210 bits." **Withdrawn 2025-08-04** (ePrint history). The same authors' replacement, eprint
  2025/2168 (2025-11-28), only lowers hybrid MaxMinors on the Category 5 set from 301 to 272 bits, "tightening the
  margin above the 256 threshold", and is "on par" with combinatorial decoders elsewhere. Under the schema this is
  a severe row plus a `claim-refuted` row, which `drop_refuted` removes, plus one `estimate-drop`. The ledger holds
  none of the three, but RYDE's "no standing severe event" status is unaffected.
- eprint 2026/082 (RSD estimator): "reinforce confidence in the RSD assumption". RYDE changelog v2.0.0-v2.1.0: no
  change attributed to an attack.

Searched: ePrint search "RYDE" (12 hits, 6 abstracts); RYDE round-1 spec (NIST), v2.0.0, v2.1.0 specs and the
2026-05-05 note (pqc-ryde.org); authors' slides; IR 8528 3.7, IR 8610 3.9; NIST official-comment index (no RYDE
file).

## 8. SPHINCS-alpha — no miss found

No attack, forgery or estimate result against SPHINCS-alpha. ePrint has the design papers (2022/059, 2023/850) and
a 2025 parameter-search paper (2025/2236) that only compares sizes. No NIST official-comment file. IR 8528 gives no
security reason for not advancing it.

Searched: ePrint search "SPHINCS-alpha" / "SPHINCS-α" / "constant-sum Winternitz"; two web searches (general and
pqc-forum/csrc); IR 8528; NIST round-1 official-comment index.

## 9. SQIsign — candidate under-classification (high confidence)

**Row concerned:** 2026-07-20, eprint:2026/1486, `estimate-drop`, all-params, unknown -> unknown. The ledger's
source notes say whether SQIsign changed parameters "is not public in the sources read". It is public, and dated
before the cut-off.

**Sources:**
- https://eprint.iacr.org/2026/1486 — Wesolowski, 2026-07-20: supersingular isogeny problem in time and memory
  p^(1/3+o(1)), against p^(1/2) before.
- pqc-forum, "[OFFICIAL COMMENT] SQIsign lives",
  https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/TVIAOVbYP1w — SQIsign team (Gazzoni Filho), 2026-07-24:
  the attack "will require careful re-consideration of the parameters".
- SQIsign specification v3.0, https://sqisign.org/spec/sqisign-20260901.pdf (PDF created 2026-09-01), by the
  SQIsign team.

**What the v3.0 specification says:**
- Section 1.4, first listed difference from round 2: "Increased parameter sizes in reaction to the recently
  discovered attack [Wes26]."
- Section 1.1: "It is this team's opinion that, in light of the new attack, SQIsign's parameters need to be
  revised"; the team knows of "a handful of crucial optimizations to [Wes26] that make it a more credible threat
  than initially thought".
- New primes: NIST-I 3·2^324 − 1, NIST-III 27·2^500 − 1, NIST-V 17·2^664 − 1 (round 2: 5·2^248 − 1, 65·2^376 − 1,
  27·2^500 − 1).
- **The round-2 NIST-V prime 27·2^500 − 1 is now the NIST-III prime**, with a team estimate of 2^221.8 against the
  272 needed for Category 5. **The round-2 NIST-III prime 65·2^376 − 1 is now listed (Appendix, Table 20) as a
  NIST level I alternative.** The round-2 NIST-I prime (251 bits) is smaller than the most aggressive level-I
  alternative the team lists (3·2^306 − 1, 308 bits).
- Section 8.2.1.2 cost model: sqrt(p/w) generated j-invariants with memory w = 2^80 / 2^120 / 2^160, times about
  2^27-2^31 bit operations each, giving 149.8 / 221.8 / 285.4 for the new primes.

So the designers themselves moved each round-2 set down by one category or more. Putting the round-2 primes into
the team's own model gives roughly 2^112 / 2^161 / 2^204 against 143 / 207 / 272; that arithmetic is mine, not
stated in the source.

**Proposed class:** `category-drop`, scope `all-params`, outcome `params-tweaked`, classical, not run. This is the
same treatment the ledger gives HAWK on 2026-07-28.

**Why not certain:** the attack needs exponential memory, the paper says the concrete impact "remains to be
clarified", and eprint 2026/1821 (Mamah, 2026-08-27) concludes that over practical memory ranges the algorithm
improves on the state of the art "only at NIST Level I". A strict reader could keep levels III/V as estimate-drop
(scope `one-param` or `some-params`). The designers' reclassification of their own primes is what makes me rate
this high.

Other SQIsign items, not severe: eprint 2026/1575 (p^(2/5), "does not threaten isogeny cryptosystems in
practice"); 2026/1823 (faster Delfs-Galbraith, same exponent); 2026/3138 (2026-12-01, 3.6-5.7 bits off list
construction at the new v3.0 level-I prime, no claim of a shortfall); 2026/1775 (proof tightness); 2026/2508 and
2025/830 (power analysis). IR 8610 3.3 predates the attack.

Searched: ePrint searches "SQIsign" (88 hits), "endomorphism ring attack", "supersingular isogeny problem
algorithm"; arXiv API "SQIsign"; SQIsign specs of 2025-02-05 and 2026-09-01 (sqisign.org); pqc-forum thread
TVIAOVbYP1w (read); IR 8528 3.14, IR 8610 3.3.

## 10. TUOV — no miss found

The only public cryptanalytic item is the Maddison note and its retraction, both already held. The NIST TUOV
official-comment PDF contains that thread and nothing else (7 messages, 2024-02-09 to 2024-04-25). The UOV-family
results of 2024-2026 (Ikematsu-Furue-Akiyama at the 5th NIST PQC conference; wedge attack eprint 2025/1143; eprint
2026/298) name UOV, MAYO, QR-UOV, VOX and SNOVA, not TUOV; the first cites the TUOV spec only in its bibliography.
TUOV's central map is layered/triangular rather than plain UOV, so I did not carry those results over without a
source that does. IR 8528 gives no security reason for not advancing it.

Searched: ePrint search "TUOV" (2 hits); two web searches; NIST TUOV official-comment PDF (headers read in full);
TUOV round-1 spec; Ikematsu et al. paper (text searched for TUOV); IR 8528, IR 8610.

---

## Weaker-class rows the ledger lacks (not misses under the protocol)

Listed because they turned up and may be worth adding: MQOM eprint 2026/1704 (estimate-drop, borderline), arXiv
2608.09699 (claim + self-refutation); RYDE eprint 2025/1303 (claim, withdrawn 2025-08-04) and 2025/2168
(estimate-drop); PERK eprint 2026/706 (estimate-drop), 2026/631 (variant: PERK v1 assumption); SQIsign eprint
2026/1821, 2026/3138; several fault / power-analysis papers on FAEST, MQOM, PERK and SQIsign from 2026.
