# Pre-registration 06: is the AI-era early break rate out of range for a human-era open competition?

Written 2026-12-26, after attempts 1 to 5, before any coding or count below. Attempt 6; tested at 0.05 / 6.

## Question
The paper's headline for the 2026 cohort is a comparison with one human-era baseline: NGCC candidates were 3.1
times as likely as NIST PQC 2017 candidates to suffer a severe result within 78 days of public release. One
baseline is thin. Open competitions for hash functions and authenticated ciphers were run before AI-assisted
cryptanalysis existed, with the same kind of public scrutiny. If their candidates were hit as fast as NGCC's, the
2026 rate says little about AI. If they were not, the 2026 rate is out of range for every open competition we can
measure, and the paper's claim stands on more than one comparison.

## New data
Three competitions that are not in the ledger, chosen because the organiser's own candidate list and comment
archive are still readable: the NIST SHA-3 competition (51 first-round candidates, 2008), CAESAR (first-round
submissions, 2014) and the NIST lightweight cryptography process (56 round-1 candidates, 2019). Units:
`data/ledger/competitions/units.csv` (51 + 58 + 56 names; the coders follow the organiser's first-round list if
it joins or splits names).

For every candidate, two independent coding passes record, from primary sources, the first **severe** result made
public within the candidate's observation window, under `data/ledger/competitions/CODEBOOK.md`:
- time origin: the date the organiser made the accepted first-round submissions public;
- end of observation: the date the candidate was withdrawn or not advanced, as in the ledger;
- severe: a public attack on a primary security goal the submission claims (collision, preimage or second
  preimage for a hash; key, state or plaintext recovery, or forgery, for a cipher or authenticated cipher), on
  the full primitive as submitted, for a proposed parameter set, in the security model the submission claims, at
  a stated cost below the claimed level. Run attacks are `break-practical`, the rest `break-theoretical`.
  Reduced-round or modified versions, attacks on a component only (free-start or semi-free-start collisions on
  a compression function), distinguishers, length-extension, nonce-misuse or related-key attacks the submission
  does not claim to resist, implementation bugs, and attacks later withdrawn or refuted are not severe; the
  first such weaker result is recorded separately for a sensitivity analysis.
Disagreements between the passes on whether a candidate has a severe result within 78 days, or on its date by
more than 7 days, are adjudicated by a third reading at the primary source.

## Primary test
Statistic: the risk ratio R = (NGCC KEM and signature candidates with a first severe result within 78 days,
54 of 84 in the ledger at commit 1e90b07) / (the pooled share of candidates of the three competitions with a
severe result within 78 days of their time origin).
Inference: a Katz log interval and an attacker-cluster bootstrap (20,000 replicates, seed 20261231; a candidate
with an event belongs to the cluster of the first-named author of its first severe result, by surname), both at
the 99.17% level.
- **Yes, out of range**: both intervals for R lie above 1, **and** NGCC's risk is above the risk of each of the
  three competitions taken singly in the point estimate.
- **Reverse**: both intervals lie below 1.
- **Not out of range**: one of the three competitions has a 78-day risk at or above NGCC's.
- **Inconclusive**: otherwise; or if the two passes agree on "severe within 78 days" with Cohen's kappa below
  0.6 (then the coding is not reliable enough and nothing is claimed).

## Secondary, descriptive
1. Each competition against NGCC and against NIST PQC 2017, with intervals.
2. Like for like: the NGCC hash-function track (35 candidates, in the ledger) against SHA-3.
3. Risk at one year, where a competition's first round lasted that long.
4. The spread of the 78-day risk over the six human-era cohorts (three post-quantum, three symmetric) and where
   NGCC lies against it.
5. Sensitivity: counting the weaker results (distinguishers, length-extension, component-only attacks) as events.
6. Run breaks only.

## What I had seen
For SHA-3: NIST's archived first-round page, which marks ten candidates as conceded broken, and the SHA-3 Zoo's
index table, which lists an attack on the main requirements for 27 of the 51 at some time. I had not seen dates.
For CAESAR and the lightweight process: the candidate lists only. From memory, my expectation: SHA-3 well above
NIST PQC 2017 within 78 days (perhaps 35% to 45%), CAESAR 15% to 25%, the lightweight process below 15%; pooled
about a quarter; R between 2 and 3. I expect "yes", and I expect SHA-3 to come closest to NGCC. Because I can
guess the direction, this pre-registration protects the definitions and the test more than it blinds me.

## Threats named in advance
- A hash function or an authenticated cipher is not a KEM or a signature scheme. The claim is about open
  competitions, not about one kind of primitive; secondary 2 is the like-for-like check.
- Old records are thinner. A 2008 attack posted to a mailing list may be lost; the count for SHA-3 is a lower
  bound, which works against "yes" only if the loss is large.
- NGCC's own number comes from a tracker that records more than any earlier process recorded (the paper's stated
  limit). The symmetric competitions had trackers too (the SHA-3 Zoo), which makes them a closer match than
  NIST PQC 2017 on that score.
- Both coding passes are AI-assisted, and the coders may remember these competitions; the dates are checked
  against the documents.
