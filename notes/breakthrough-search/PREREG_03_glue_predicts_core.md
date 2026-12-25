# Pre-registration 03: do design-level ("glue") findings predict later breaks of the core mathematics?

Written 2026-12-25, with pre-registration 02, before any quantity below was computed. Attempt 3.

## Question
Automated and AI-assisted review now finds design-level flaws quickly and cheaply: undersized digests and seeds,
missing checks, proof and transform gaps, leaky signing. Are those findings a warning about the scheme's core
mathematics, or are they unrelated to it? If they predict core breaks, a cheap automated audit can direct
expensive cryptanalysis, and a clean audit is worth something. If they do not, patching them is harmless and a
clean audit says nothing about the hard part.

## Data and definitions
As in pre-registration 02 (same files, commit, population, time origin and end of observation), with the level
of each severe row under coding **S** of pre-registration 01:
- **core** (assumption side of S): the C1 assumption-level techniques plus structural-key-recovery and
  trivial-trapdoor;
- **glue** (design side of S): generic-bound-cap, missing-validation, proof-soundness-forgery,
  cca-transform-flaw, protocol-binding-flaw, multi-target-attack, signature-leakage-learning,
  key-mismatch-oracle, hash-construction-flaw, drbg-randomness, other.
- **Outcome**: the candidate's first core severe row, date dc, at or before the end of observation.
- **Exposure**: Z(t) = 1 from the date dg of the candidate's first glue severe row, for times strictly after dg.
  A glue row on the same date as the first core row does not count as earlier.

## Primary test
Cox model on time since public release for the first core event, stratified by process, covariates Z (time
varying) and type; estimand the hazard ratio of Z. Inference as in pre-registration 02 (attacker-cluster
bootstrap, 2,000 replicates, seed 20261228, cluster = attacker group of the candidate's first severe event of
either level).
- **Yes, glue predicts core**: the 99% interval lies above 1.
- **Reverse**: the 99% interval lies below 1.
- **No association of practical size**: the 95% interval lies inside 0.5 to 2.0.
- **Inconclusive**: otherwise.

## Secondary, descriptive
1. NGCC alone and the earlier processes alone.
2. The mirror question: does a core finding predict a later glue finding?
3. Exposure restricted to glue findings that are not generic-bound-cap (so that 1-bit and 2-bit caps do not carry
   the result), and to strong glue findings.
4. Outcome restricted to strong core events.
5. A 2x2 table of candidates by ever-glue and ever-core within observation, by process.

## What I had seen
The output of attempt 1: within 78 days, 25 of 84 NGCC candidates have a core row and 39 a glue row under S, so
at least ten have both; in NIST 2017, 12 and 3 of 73. I had not seen the order of the two within any candidate,
or any count over full follow-up. My expectation: no strong association (hazard ratio between 0.7 and 1.7),
because glue flaws look like properties of the write-up and core breaks like properties of the mathematics.

## Threats named in advance
- Few exposed events: outside NGCC, glue findings are rare (and under-recorded, as the recall audit showed), so
  the estimate will rest mostly on NGCC's 78 days.
- In NGCC both kinds of finding are produced by the same few groups in the same weeks.
- The codes are coarse and AI-coded; a core break may be filed under a glue code and the reverse.
