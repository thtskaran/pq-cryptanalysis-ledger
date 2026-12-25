# Pre-registration 07: does a stated security reduction predict fewer core breaks? (re-measurement)

Written 2026-12-26, after attempts 1 to 6, before any of the coding below was done. Attempt 7; tested at 0.05 / 7.

## Why this is a new attempt and not a rescue of attempt 5
Attempt 5 passed its statistical test and was then logged as not established, because the exposure it used
(`has_security_proof`, one AI pass) agreed with a blind re-coding on only 72% of a sample (kappa 0.40). The same
association appeared under the feature file (hazard ratio 0.34), under the blind coder's values (0.27 with
substitution) and under the adversarial reviewer's own re-read (0.31), so the open question is whether it survives
a proper measurement. This attempt builds one: a definition that separates the two things the old feature mixed,
two blind coders over every candidate, a reliability bar, and the same test. If the reliability bar is missed
again, the conclusion is that proof claims cannot be coded reliably from specifications and nothing is claimed.

## Exposure, coded afresh
Units: the 215 KEM and signature candidates (`data/ledger/proof_statement/units.csv`). Two independent coders
read each candidate's specification as submitted (for the five merged successors, the first specification of the
merged scheme) under `data/ledger/proof_statement/CODEBOOK.md`, without access to the ledger, the old feature
file or anything about what later happened to a candidate. Each records:
- `theorem`: `full` (the specification states, as a theorem or explicit claim with a proof, a sketch or a
  citation, that the full scheme meets its claimed security notion), `component` (formal statements only for
  building blocks, or the full-scheme claim only argued informally), or `none`;
- `assumption`: `standard` or `own` (whether the assumption the statement rests on was studied before the
  submission or is introduced by it).
Disagreements on `theorem` (full against not) are settled by a third reading of the specification.
**Primary exposure: `theorem = full`** after adjudication. It does not depend on `assumption`.

## Reliability bar, fixed now
Cohen's kappa between the two coders on `theorem = full` against not, over all candidates both coded, must be at
least 0.6. Below that, the verdict is "not measurable" whatever the hazard ratio. Candidates whose specification
neither coder could obtain are left out and counted; if more than 10% are left out, the verdict is "not
measurable".

## Primary test
As attempt 5: Cox model on time since public release for the candidate's first core severe event (coding S of
pre-registration 01), stratified by process, covariates exposure and type; attacker-cluster bootstrap, 2,000
replicates, seed 20270107, clusters as in attempt 5. Ledger at commit 1e90b07.
- **Yes**: kappa at least 0.6 and the 99.29% bootstrap interval for the hazard ratio lies below 1.
- **Reverse**: the interval lies above 1.
- **No association of practical size**: the 95% interval lies inside 0.5 to 2.0.
- **Inconclusive** or **not measurable**: otherwise.

## Secondary, descriptive, all fixed now
1. Family group added as a covariate, and the model stratified by family group instead of process. These were
   the weak point of attempt 5 (0.60 and 0.74) and are reported next to the primary whatever they show.
2. Three exposure levels: full under a standard assumption, full under an assumption of the submission's own,
   not full.
3. The same model for the first glue event; the ratio of the two hazard ratios.
4. The earlier processes alone; NGCC alone.
5. Each coder's own coding in place of the adjudicated one.
6. Agreement of the new coding with the old feature file.

## What I had seen
Everything in attempt 5: the estimates above; that the old "no proof" group (28 candidates, 24 with a core
break) carries most of the effect and that the adversarial reviewer would re-code many of them as stating a
theorem; that with family adjusted the old estimate is 0.60 to 0.74; that in NGCC almost every candidate states a
theorem, so NGCC will contribute little. My expectation: kappa between 0.55 and 0.75; if the bar is met, a hazard
ratio between 0.3 and 0.5 for the primary and about 0.7 with family adjusted. I therefore expect a statistical
"yes" if the measurement holds, and I expect the family-adjusted figure to be the honest limit on what it means.

## What a yes would and would not mean
It would be the first measurement, on a defined population, of whether candidates that state a full reduction
are core-broken less often; a question the literature has argued without data. It would not show that proving
makes a scheme safer, and if the family-adjusted estimate is not distinguishable from 1 it would not show that a
stated reduction tells a selection body anything it could not read off the design family.
