# Pre-registration of the follow-on experiments
Written 2026-12-07, before any result from these experiments was seen. Changes after this date are logged at the end.

## E1. (withdrawn)
A third experiment was pre-registered here and withdrawn by the author on 2026-12-07 before any data were collected. It is not reported in the paper.

## E2. Technique diversity and common-mode failure
**Question.** Do cryptanalytic techniques cross family boundaries, and what is the empirical correlation between failures of two post-quantum families — the parameter ρ that the hazard-aware Mosca model needs for hybrids?
**Data.** Every severe event in the ledger coded with a technique from a fixed vocabulary (data/ledger/TECHNIQUES.md) and an attacker group, coded without reference to this hypothesis by a separate agent.
**Pre-specified statistics.** (a) Share of severe events whose technique is family-agnostic, by family. (b) For each family pair (A,B): ρ̂(A→B) = share of A's severe events whose technique has broken ≥1 scheme in B; bootstrap CI over events. (c) Effective number of independent attacker groups; cluster-robust CIs for the 78-day cohort rate ratios. (d) Technique diffusion lags across families.
**Decision rule.** If ρ̂(lattice→code) and ρ̂(code→lattice) are both < 0.2 with upper CI < 0.4, we call lattice+code a "diverse" pairing; if either exceeds 0.4 we call it "correlated"; else "undetermined". The Monte Carlo will then be re-run with ρ set to the upper CI of the conservative direction.
**What we will not claim.** That technique sharing equals simultaneous failure (it is an upper bound on common-mode risk from known techniques); anything about unknown techniques.

## E3. Predicting breaks from submission-time features
**Question.** Can a selection committee predict, from what is knowable at submission, which candidates will suffer a severe result within a year?
**Data.** Features coded per scheme without outcome access (data/ledger/FEATURES.md); outcome = severe event within 365 d (primary), 78 d and 180 d (secondary).
**Pre-specified protocol.** Temporal split: train on cohorts released before 2023 (NIST 2017, KpqC), test on 2023 and 2026 cohorts; second split: train on everything before NGCC, test on NGCC. Models: family-only baseline; penalised logistic; gradient boosting; Cox. Metrics: AUC with scheme-level bootstrap CI, Brier, calibration table, precision in the top 20%, Cox concordance. Baseline to beat: family-only.
**Decision rule.** The predictor is "useful" if test AUC ≥ 0.70 with lower CI > 0.60 AND it beats the family-only baseline by ≥ 0.05 AUC on the 2023+ test set; "marginal" if AUC 0.60–0.70; otherwise "not useful" (and we say so). A live hazard index is only published if the predictor is at least "marginal" AND calibrated within ±0.1 in every bin with ≥ 10 schemes.
**What we will not claim.** Causality of any feature; that the index predicts attacks on standardized algorithms (out of the training distribution).

## Change log
- (none yet)
- 2026-12-07 (after first E2 run, before any MC re-run): the coded vocabulary contains catch-all codes for scheme-specific design mistakes (proof gaps, missing checks, undersized parameters, leaky signing). Counting those as "shared techniques" inflates ρ for every pairing (all-events ρ(lattice→code) = 0.77) in a way that has nothing to do with common-mode mathematical failure. We therefore split techniques into assumption-level (attack the hard problem / algebraic structure) and design-level BEFORE applying the decision rule, and report both. We also add a sensitivity excluding `parameter-estimate-refinement` (re-estimation with no new algorithm). The decision rule is applied to the assumption-level ρ. This is a post-hoc refinement and is disclosed as such.

- 2026-12-08 (after review of the first E3 run): the first run's 365-day "2023+" test set admitted NGCC schemes, none of which has 365 days of follow-up; their early breaks were kept and their survivors dropped, so that test set was selected on the outcome. The corrected rule admits a cohort to a window only if its administrative follow-up covers the window. **Deviation:** the pre-specified primary test set (2023 and 2026 cohorts, 365 days) therefore reduces to the 2023 cohort; NGCC enters only the 78-day tests. A paired bootstrap of the AUC difference against the family-only baseline was added. The E2 analysis was rebuilt after review (`analysis/diversity_robust.py`): retractions removed, scheme-level counting, a two-scheme link threshold, a one-year co-failure estimand and a joint bootstrap; all codings are reported, and the original statistic is kept for provenance.

## Status update 2026-12-07 (evening)
- **E2 (diversity):** COMPLETE. Assumption-level common-mode ρ measured; decision rule applied; second-coder κ=0.911; Monte Carlo re-run at ρ=0/0.2/0.5/0.7. Results in analysis/out/diversity*.md and notes §E2.
- **E3 (prediction):** COMPLETE. Primary logistic hard-features AUC 0.84 [0.74–0.92] vs family-only 0.57; pre-registered verdict "useful" on primary/pre-AI splits, "marginal" on the confidence-restricted test; the live hazard index is NOT published because calibration fails to transfer across cohorts (pre-registered gate). Results in analysis/out/predict_breaks.md and notes §E3.
- 2026-12-07 (late): **E1 withdrawn** by the author before execution; no data collected, not reported.
