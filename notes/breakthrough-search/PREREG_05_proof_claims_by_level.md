# Pre-registration 05: what does a claimed security proof predict?

Written 2026-12-25, with pre-registration 04, before any quantity below was computed. Attempt 5.

## Question
A security proof reduces a scheme to its hardness assumption. It says nothing about undersized digests, missing
checks or a verifier that departs from the proof's model. Do candidates that claimed a full proof suffer fewer
breaks of their core mathematics? And fewer design-level ("glue") findings?

## Data and definitions
Ledger at commit 1e90b07; the 215 KEM and signature candidates; time origin and end of observation as in
`survival.build_table`. Exposure: `has_security_proof` in `data/ledger/scheme_features.csv`, coded at
submission: `yes` (the specification states a reduction to the stated assumption) against `partial` or `no`.
Candidates with no coded value are left out and counted. Levels: coding S of pre-registration 01 (core, glue).

## Primary test
Cox model on time since public release for the candidate's first **core** severe event, stratified by process,
covariates proof (yes = 1) and type (signature = 1). Estimand: the hazard ratio of proof. Inference:
attacker-cluster bootstrap, 2,000 replicates, seed 20261230, cluster = attacker group of the candidate's first
severe event of either level, else the candidate.
- **Yes, a claimed proof goes with fewer core breaks**: the 99% interval lies below 1.
- **Reverse**: the 99% interval lies above 1.
- **No association of practical size**: the 95% interval lies inside 0.5 to 2.0.
- **Inconclusive**: otherwise.

## Secondary, descriptive
1. The same model for the first **glue** event, and the ratio of the two hazard ratios (bootstrap interval).
2. NGCC alone; the earlier processes alone.
3. Leaving out candidates whose feature row is low-confidence.
4. `assumption_novel` added as a covariate.
5. The first severe event of either level (the paper's all-severe definition), for comparison with Table B3.

## What I had seen
The paper's Table B3 (all-severe risk within 78 days by novelty, proof claim and process: for established
assumptions with a full proof claimed, 1 of 29 in NIST 2017, 1 of 18 in the 2023 signatures and 23 of 42 in NGCC;
without a full proof 5 of 20, 2 of 3 and 14 of 20); the prediction model's coefficient for a claimed proof on any
severe event (hazard ratio about 0.77, not distinguishable from 1); the table of candidates by ever-glue and
ever-core from attempt 3. I had not seen any proof-by-level count. My expectation: about 0.6 for core, about 1
for glue.

## Threats named in advance
- The proof feature is AI-coded and low-confidence for most NGCC rows; a "full proof" is the submitters' claim.
- Proof claims go with other markers of maturity; this is a prediction, not an effect of proving.
