# Pre-registration 11: does the submission-time risk score pick out the candidates an independent AI replay beat?

Written 2026-12-27, before any score is computed for any NIST 2017 candidate. Committed before the script is run.

## Why this question
Section 4.4 says that features knowable at submission rank which candidates will receive a severe result. That
was shown only against the ledger's own outcomes. CryptanalysisBench (arXiv 2607.18538v2) is an outside
experiment: frontier models, two hours each, against candidates of NIST's 2017 process, among them those the
benchmark classes as having no published practical attack. It reports wins at full strength against ten of
them. Those ten outcomes were produced by other people, with another method, years after the candidates left
the process, and they enter none of our analyses. If the paper's score, built without them, ranks those ten
above the rest, the score has external support and a selection body could use it to aim review, AI-assisted or
not, at candidates that look clean. If it does not, the paper's claim about prediction is narrower than it
reads.

What I know in advance, said so that it can be held against the result: I know which ten candidates were
beaten and what kind of flaw each had (one design flaw, two specification weaknesses, seven reference-code
bugs). I know that many candidates the benchmark did not beat have severe results in our ledger, which should
give them high scores and work against a yes. I have not computed the score for any NIST 2017 candidate (the
paper's outputs hold predictions for the 2023 and 2026 cohorts only). I put the chance of a yes at about one
in twenty.

## Units
The NIST 2017 candidates that (a) appear in the benchmark's public repository as a task of its second tier
("no published practical attack"; directory `algorithms/T2_<name>` in the file tree saved on 26 December 2026)
and (b) have coded features in `data/ledger/scheme_features.csv`. The name mapping is in
`data/ledger/replay_benchmark/units.csv`, written by this commit from names alone: 45 candidates (46 second-tier
tasks map to the ledger; one, NTRU, is the merged later unit, which has no coded features).

## Outcome
`beaten = 1` for the ten candidates the benchmark paper reports as beaten at full strength (its Section 4.2 and
Appendix F, read by two independent fetch agents for v2.6 and listed in Section 4.3 of our paper): KINDI, LIMA,
DAGS, EMBLEM, Ramstake, Ding Key Exchange, HiMQ-3, LAKE, LOCKER, pqNTRUSign. `beaten = 0` for the other 35.

## Score
For each unit, the predicted probability of a severe result within 365 days from the paper's own model,
unchanged: the logistic pipeline on "hard" features of `analysis/predict_breaks.py`
(`make_pipe("logit", HARD_NUM, HARD_CAT)`, label `outcome(df, 365)`), trained on every other key-encapsulation
and signature candidate of NIST 2017, KpqC and the 2023 signatures (leave-one-out: the candidate being scored
is never in the training set; NGCC is not used). The training labels are the ledger's 365-day outcomes, which
cannot contain a 2026 benchmark result for a 2017 or 2022 or 2023 candidate.

## Primary test
One-sided exact Mann-Whitney test that the scores of the ten beaten candidates are higher than those of the 35
others. **YES if p is below 0.05/11 = 0.004545; otherwise INCONCLUSIVE.** The area under the curve is reported
with it. No reverse-direction verdict is registered.

## Secondary, reported whatever the verdict, never used for it
The same with the family-only model; with the design-level wins alone (KINDI, LIMA, DAGS) and the code bugs
alone; among the units with no severe result in the ledger within 365 days; the number of designers alone
(from `scheme_features.csv`); the attack-record code of attempt 10; the score's rank of each beaten candidate.

## What a yes would and would not show
That a score built from submission documents and human-era outcomes ranks, among 45 candidates with no
published practical attack, the ten that one AI benchmark later beat. Ten events from one source that has not
been confirmed independently; seven are bugs in reference code, so a yes would be about care in a submission
as much as about its mathematics. It would not show that the score finds mathematical weaknesses.
