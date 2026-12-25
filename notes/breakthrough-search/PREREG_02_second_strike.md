# Pre-registration 02: does a first severe result predict an independent second one?

Written 2026-12-25, after attempt 1 and before any quantity below was computed. Attempt 2.

## Question
Selection processes let a team patch after a severe result and stay in. Is a candidate that has had one severe
result as safe afterwards as a candidate of the same age and process that has had none? Stated as a hazard:
the rate of an *independent* second severe result after the first, against the rate of a first severe result.

## Data
`data/ledger/attacks.csv`, `attack_techniques.csv`, `schemes.csv` at commit 1e90b07. The 215 KEM and signature
candidates. Time origin `t0` and end of observation as in `survival.build_table` (public release; the status
date for eliminated, withdrawn and merged candidates; 2026-12-07 otherwise).

## Definitions
- Severe rows as in pre-registration 01 (all-severe definition, variant scope and refuted claims out).
- **First event**: the earliest severe row, date d1, at or before the end of observation (as in the paper).
- **Independent second event**: the earliest severe row with a date strictly after d1 and at or before the end
  of observation, whose `attacker_group` differs from that of every severe row dated d1, whose technique code
  differs from that of every severe row dated d1, and whose technique note does not begin `DUP-OF` or `DERIV`
  (duplicates and restatements of an earlier finding). Date d2.
- Counting-process data: every candidate contributes an interval from 0 to its first event or end of
  observation with Z = 0; a candidate with a first event before its end of observation contributes a second
  interval from d1 to d2 or end of observation with Z = 1. Days of 0 or less are set to 0.5 as in the paper.

## Primary test
Cox model on time since public release, stratified by process, covariates Z and type (signature against KEM)
(`lifelines.CoxTimeVaryingFitter`). Estimand: the hazard ratio of Z.
Inference: cluster bootstrap, 2,000 replicates, `numpy.random.default_rng(20261227)`; a candidate's cluster is
the attacker group of its first event, or the candidate itself if it has none; whole clusters are resampled and
the model refitted; percentile interval. Replicates that fail to converge are counted; if more than 10% fail the
attempt is inconclusive.
- **Yes**: the 99% interval for the hazard ratio lies above 1.
- **Reverse**: it lies below 1.
- **Inconclusive**: otherwise.

## Secondary, descriptive
1. The same model without NGCC, and for NGCC alone. NGCC is the cleaner case, because its tracker examines
   every candidate whether or not it has been hit; in the earlier processes a break may draw attention.
2. By class of the first event: a break (practical or theoretical) against a category-drop.
3. By the ledger's recorded outcome of the first event: patched (`params-tweaked`, `fixed`) against the rest.
4. Family group added as a covariate (structured lattice, unstructured lattice, code, multivariate, other).
5. Counts: candidates with a first event that stayed under observation for at least 30 days afterwards, how many
   of them had an independent second event, and the median gap.
6. A stricter second event that also requires a different level under coding S of pre-registration 01.

## What I had seen
Individual histories read during the audit and census (Rainbow, GeMSS, SNOVA and qTESLA had more than one
severe result; Dilithium and SPHINCS+ had one each and none since). No count of second events, and no model.
My expectation: a hazard ratio above 1, perhaps 2 to 4, larger in NGCC.

## Threats named in advance
- The technique codes are coarse, so "different technique" is a blunt test of independence; secondary 6
  tightens it.
- Attention: outside NGCC, a hit may attract attackers, and a clean record may mean nobody looked. The hazard
  ratio is then predictive without being a property of the design. Secondary 1 separates the two cases.
- Candidates that are eliminated soon after a first event leave the risk set; what is estimated is the hazard
  among those a process kept.
