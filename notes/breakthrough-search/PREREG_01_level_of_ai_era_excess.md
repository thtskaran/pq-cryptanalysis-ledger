# Pre-registration 01: what kind of findings make up the AI-era excess?

Written 2026-12-25, before any of the quantities below was computed. Attempt 1 of the search (`LOG.md`).

## Question
The paper reports that NGCC candidates were about three times as likely as NIST-2017 candidates to suffer a
severe result in their first 78 days. Is that excess made of attacks on the underlying hard problems, or of
design-level findings (a proof gap, a missing check, an undersized parameter, leaky signing, a protocol flaw)?

## Data
`data/ledger/attacks.csv`, `attack_techniques.csv`, `schemes.csv` and `analysis/out/survival_table.csv` at commit
1e90b07 (v2.3 ledger). Population: the KEM and signature candidates of NGCC 2026 (84) and of the three earlier
processes pooled (NIST PQC 2017, NIST additional signatures 2023, KpqC 2022; 131). Hash functions are excluded,
as everywhere in the paper.

## Definitions (all fixed here)
- **Severe rows** as in `survival.first_severe` with default arguments: classes break-practical,
  break-theoretical, category-drop; scope not `variant`; refuted claims removed by `survival.drop_refuted`.
- **First severe event within 78 days**: the earliest-dated severe row of a candidate, if its date is at most 78
  days after the candidate's time origin `t0` of `survival.build_table` (public release).
- **Level of a row**, from its technique code in `attack_techniques.csv` (joined on `row_index`):
  - coding **C1** is the split the paper has used since v2 (`analysis/diversity.py`): assumption-level if the
    technique is one of lattice-reduction, dual-attack, meet-in-the-middle, subfield-subring-structure,
    quantum-algorithm, algebraic-groebner-xl, minrank, rank-decoding, isd-decoding, uov-oil-space,
    equivalence-problem-solver, torsion-point-isogeny, decryption-failure-reaction, statistical-distinguisher,
    weak-key-class, parameter-estimate-refinement, symmetric-primitive-structure, braid-conjugacy-cloaking;
    design-level otherwise.
  - coding **S** ("core hardness") moves structural-key-recovery and trivial-trapdoor to the assumption side,
    so that the design side holds only what lies outside the scheme's core mathematics: generic-bound-cap,
    missing-validation, proof-soundness-forgery, cca-transform-flaw, protocol-binding-flaw, multi-target-attack,
    signature-leakage-learning, key-mismatch-oracle, hash-construction-flaw, drbg-randomness, other.
- **Level of a candidate's first event**: the level of its earliest severe row. If several severe rows share
  that date, the event is assumption-level when any of them is.
- A severe row with no technique row is reported and counted as design-level under neither coding: the candidate
  is dropped from the test and the number dropped is reported (expected: none).

## Primary test
Statistic: D = (share of design-level events among NGCC candidates with a first severe event within 78 days)
minus (the same share in the three earlier processes pooled).
Inference: attacker-cluster bootstrap as in `rate_ratios_78d.risk_and_cluster`: a candidate with an event in the
window belongs to the cluster of its first event's `attacker_group`; clusters are resampled with replacement,
20,000 replicates, `numpy.random.default_rng(20261226)`; percentile interval. Replicates in which either group
has no event are dropped and their share reported.
- **Yes** (the AI-era early findings are of a different kind, more design-level): the 99% interval for D lies
  above 0 under coding C1 **and** under coding S.
- **Reverse**: the 99% interval lies below 0 under both.
- **Inconclusive**: anything else.
The 99% level is the search's multiplicity rule for its first five attempts.

## Secondary, descriptive (no claim rests on these alone)
1. 78-day risk ratio NGCC / NIST 2017, and NGCC / additional signatures, separately for "any assumption-level
   severe row within 78 days" and "any design-level severe row within 78 days", with Katz and attacker-cluster
   95% intervals, under C1 and S. This is the decision-relevant number: whether hard-problem results came faster.
2. The same under the strong and the practical-only definitions.
3. Excluding the nine NGCC key-exchange protocol candidates (tracker reports `kex-*`), which have no counterpart
   in the NIST processes and can only add protocol-level findings.
4. Coding C2 of `diversity_robust.py` (decryption failures as design-level).
5. Within NGCC: share of AI-credited rows by level.
6. The design side of coding S split by technique code, for both groups.

## What I had seen before writing this
The technique codes and both codings' definitions; the paper's existing tables (Table 4 by definition, the
harmonised definition, which removes 256-bit caps and leaves 44 of 84); individual NGCC and NIST rows read during
the recall audit, the census and the practical-break re-read, which include many NGCC parameter caps and several
NGCC key recoveries from exposed structure. I had not computed or seen any cohort-by-level count. My expectation,
recorded so it can be held against me: D positive, with the secondary risk ratio for assumption-level results
somewhere between 1 and 2.

## Threats named in advance
- The NGCC rows come from a tracker that records parameter-arithmetic findings systematically; the recall work
  showed that the earlier slices under-record exactly that kind (Dilithium 2021, HAETAE 2024). Differential
  recall would inflate D. Secondaries 2 and the harmonised definition speak to it; it cannot be removed.
- Technique codes are AI-coded (second AI pass kappa 0.91 on 60 rows; level kappa 0.90); the rows added in v2.2
  and v2.3 were coded once.
- Cohorts differ in what was submitted. A share difference says what was found, not what AI is able to find.
