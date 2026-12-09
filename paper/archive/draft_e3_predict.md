## Section 10A: Can you predict which candidates break? A hazard index for cryptographic selection

### 10A.1 Motivation

Every selection committee and standards body implicitly bets on which candidates will survive. Section 4 measured how often candidates fail and how that rate depends on family, structure and age. Selection, however, happens at submission time, when only the properties of the submission are known. Bernstein [Bernstein23] showed that the NIST round-2 selection did no better than chance at excluding eventual failures, and proposed features that might help (speed emphasis, pages of security analysis, "provable security" claims). He did not fit a predictive model. We found no supervised candidate-level predictor with temporal validation; the closest prior work, GAUGE [GAUGE26], backtests ten assumption generations and disclaims statistical power.

The methodological template is EPSS [EPSS23], which scores software vulnerabilities by their probability of exploitation from features known at disclosure. Our setting is far smaller (on the order of 10^2 candidates, not hundreds of thousands of CVEs), so we make no claim of EPSS-level validity. The question is narrower: **does anything knowable at submission rank candidates by their chance of a severe result within a year, beyond what family alone provides?** This section reports the third pre-registered follow-on experiment (E3, `experiments/PREREGISTRATION.md`), including the pre-registered gate that stops us publishing the index.

### 10A.2 Method

**Outcome.** A candidate is positive if its first severe event (Section 3.2; all-severe definition) falls within 365 days of public release. The 78- and 180-day windows are secondary.

**Splits.** All splits are temporal, with no random cross-validation. (i) *Primary:* train on cohorts released before 2023 (NIST-PQC 2017, KpqC), test on 2023 and 2026 (NIST-ADDSIG, NGCC). (ii) *Pre-AI-only:* train on NIST-PQC 2017, test on NIST-ADDSIG, so that no NGCC candidate enters the test set and the result cannot be an artefact of the AI-era cohort. (iii) *Pre-NGCC:* train on everything before NGCC, test on NGCC. The 365-day window is not estimable for split (iii), since no NGCC scheme has completed it.

**Features.** Features are defined in `data/ledger/FEATURES.md` and coded by one coder from submission-time documents, without access to the attack tables. We split them into two sets. *Hard* features are verifiable by rule: author and institution counts, specification pages, assumption age from a fixed reference-year table, proof presence and proof model, reference-code presence, a constant-time claim, and family and structure. *All* features add judgement calls: prior-designer status, assumption novelty, industry authorship and lead country. The split matters for leakage. Soft features were partly coded from the coder's background knowledge, and a coder who knows which schemes were later broken can encode that knowledge without intending to. Hard features have no such channel. We therefore treat the hard-feature result as primary and the all-feature result as an upper bound.

**Models.** (a) A family-only baseline; (b) penalised logistic regression; (c) gradient boosting; (d) a Cox model on the same features. The baseline to beat is (a).

**Metrics.** AUC with a scheme-level bootstrap interval, Brier score, a five-bin calibration table, precision among the riskiest 20% of the test set, and, for the Cox model, Harrell's concordance.

**Pre-registered rules.** The predictor is "useful" if test AUC is at least 0.70, its lower confidence limit exceeds 0.60, and it beats the family-only baseline by at least 0.05 AUC on the 2023+ test set; "marginal" if AUC is 0.60 to 0.70; otherwise "not useful". A live hazard index is published only if the predictor is at least "marginal" **and** calibrated within +/-0.1 in every bin holding at least 10 schemes.

### 10A.3 Results

**Table 10A.1.** Temporal validation, logistic and baseline models, 365-day outcome unless stated. AUC with 95% scheme-level bootstrap interval. "Hard" = rule-verifiable features only.

| split (test set) | n | base rate | family-only | logistic, hard | logistic, all | gradient boosting (hard / all) |
|---|---:|---:|---|---|---|---|
| Primary: pre-2023 to 2023+ (ADDSIG + NGCC) | 89 | 0.78 | 0.57 [0.43-0.69] | **0.84 [0.74-0.92]** | 0.87 [0.79-0.94] | 0.68 / 0.74 |
| Pre-AI only: NIST 2017 to ADDSIG | 39 | 0.49 | 0.56 [0.38-0.72] | **0.81 [0.67-0.94]** | 0.83 [0.69-0.96] | 0.80 / 0.79 |
| Confidence-restricted, 2023+ (138 schemes) | 46 | 0.59 | 0.52 [0.36-0.67] | 0.71 [0.58-0.86] | n/a | n/a |
| Confidence-restricted, ADDSIG | 31 | 0.39 | 0.58 [0.37-0.77] | 0.76 [0.57-0.93] | n/a | n/a |

On the primary split, family alone gives an AUC of 0.57, barely above chance; hard features raise it to 0.84, and adding soft features to 0.87. Precision among the top-20% riskiest test schemes is 1.0 for both logistic models. Gradient boosting is worse than the penalised logistic model in every cell of the primary split, as expected with fewer than a few hundred rows. The pre-AI-only split gives 0.81 for hard features, so the signal is not an NGCC artefact. Restricting to schemes whose features were coded at high or medium confidence weakens the result (0.71 and 0.76) but still beats the family-only baseline (0.52 and 0.58). Shorter windows give lower AUCs for hard features (0.73 at 78 days, 0.84 at 180 days on the primary split), and the NGCC-only split gives 0.74 against 0.63 for family at 78 days. Figure 10 shows the primary-split ROC curves.

**Verdict against the pre-registered rule.** The predictor is **useful** on the primary and pre-AI splits: AUC at least 0.70, lower limit above 0.60, margin over baseline of 0.27 and 0.26 respectively. It is only **marginal** under the confidence-restricted test, where the 2023+ lower limit (0.58) falls below the 0.60 criterion.

**Predicts whether, not when.** The Cox model fitted to the same features, trained on NIST 2017 and KpqC and tested on ADDSIG and NGCC, reaches a concordance of only 0.586. Submission-time features discriminate *whether* a candidate fails within a year far better than *when*, so the classifier framing is the appropriate one and we do not report a time-to-break predictor.

**What predicts a break.** Table 10A.2 lists the standardised coefficients of the hard-feature logistic model on the primary split (positive means more likely broken).

**Table 10A.2.** Standardised logistic coefficients, hard features, primary split.

| raises risk | coef. | lowers risk | coef. |
|---|---:|---|---:|
| structure "other" | +0.58 | more institutions | -0.77 |
| family: code | +0.48 | constant-time claim stated | -0.67 |
| proof model: none | +0.42 | Goppa structure | -0.48 |
| structure: rank | +0.42 | family: lattice | -0.36 |
| constant-time claim unknown / absent | +0.41 / +0.26 | module structure | -0.38 |
| more authors | +0.32 | more specification pages | -0.28 |
| no security proof | +0.29 | |

In the pre-AI-only split a stated proof (-0.51) and an older assumption (-0.33) are also protective. The high-risk profile is a terse specification with no proof, no constant-time discipline, an exotic structure and a single institution; the safest is a documented lattice or Goppa design from a multi-institution team. This is a quantification of cryptographers' existing priors, not a discovery. The coefficients are associations in a candidate population. We make no causal claim: adding institutions to a team will not make a scheme secure.

### 10A.4 Calibration, and why we do not ship a live index

Ranking is not calibration. On the primary split the all-feature logistic model's lowest bin (predicted risk up to 0.2, n = 23) has mean prediction 0.09 and observed break frequency 0.48. The next bins read 0.32 against 0.60 and 0.53 against 1.00. The hard-feature model is similar: 0.12 against 0.47 in the lowest bin. Every bin is under-predicted, because the 2023 and 2026 cohorts break far more often than the 2017 cohort on which the model was trained (a base rate of 0.78 in the test set). The ordering transfers; the absolute level does not. In the pre-AI split the lowest bin is also under-predicted (0.08 against 0.23).

Every bin with at least 10 schemes fails the +/-0.1 gate, so per the pre-registration **the per-algorithm hazard index is withheld**. We report the finding as "ranking works, absolute probabilities do not transfer across competitions". An index would become publishable if (i) a recalibration step (for instance a cohort-specific intercept, estimated from the first weeks of a new competition's events) brought each populated bin within +/-0.1 on held-out cohorts; (ii) the features were rebuilt with independent double coding and fewer low-confidence rows; and (iii) it was shown to hold on a cohort not used in tuning. Even then it would be conditional on candidate-trained covariates and on the scrutiny regime. It must not be read as a probability of break for a standardised algorithm.

### 10A.5 Limitations

*Feature confidence.* Of 246 schemes, 108 have low-confidence features, 65 medium and 73 high; the low-confidence rows are mostly NGCC, whose affiliations are largely absent from the specifications, so many NGCC "no" values are defaults. NGCC hash candidates carry almost no hardness features. *Memory-coded features.* Author, affiliation and prior-designer fields for NIST and KpqC were partly coded from memory, and the NGCC proof fields come from an assisted read of each specification. The hard-only result is therefore the honest one, and the confidence-restricted result is the conservative one. *Small test sets.* The tests have 31 to 89 schemes, the bootstrap intervals are wide (the pre-AI interval spans 0.67 to 0.94), and the pre-registered gate was applied to a handful of populated bins. *Base-rate shift.* This is the central failure above, and it implies the training cohort is not representative of later competitions. *Single coder.* Features were coded by one coder, with no inter-coder check comparable to the ledger's kappa. *Dependence and no causality.* Schemes are treated as independent although events cluster by attacker and paper (Section 8), and no coefficient has a causal reading. The label inherits the all-severe definition and its caveats. No extrapolation to ML-KEM, ML-DSA or SLH-DSA is made.

### 10A.6 Constructive use

A selection process could use the ranking, but not the absolute probability, to allocate scrutiny: schemes in the riskiest fifth of the field are the ones that, here, were broken within a year without exception, so they are where extra review effort would be spent first. This is exactly where Bernstein argued attention should go, and it turns a retrospective tally into a prospective triage rule that can be tested again on the next competition. The index should be refreshed and recalibrated per competition before any number from it is quoted.
