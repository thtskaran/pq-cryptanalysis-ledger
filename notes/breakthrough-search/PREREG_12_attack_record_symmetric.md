# Pre-registration 12: designers' attack records and first severe results in six symmetric competitions

Written 2026-12-27, before any designer list for these competitions is collected and before any statistic is
computed. Committed before the coding starts.

## Why this question
Attempt 10 asked whether candidates designed by people who had published an attack are broken less often, on
the three earlier post-quantum processes. The estimate was a hazard ratio of 0.33, and the test was
inconclusive for a reason that is itself a finding: 118 of 131 teams had an attack record, so there was almost
nothing to compare. This attempt is prompted by that result, and I say so: it asks the same question where the
exposure should vary. The ledger's outside baselines hold the first severe result against every first-round
candidate of six open competitions in symmetric cryptography between 1998 and 2019 (AES, eSTREAM, SHA-3,
CAESAR, PHC, NIST lightweight): 237 candidates, 93 with a dated severe result, coded twice for attempts 6 and
8. Those competitions drew many submissions from people outside the cryptanalytic community. Nobody, as far
as the novelty search for attempt 10 found, has measured the old maxim on them (Schneier's 1999 remark about
the AES candidates is an anecdote without a table).

A yes would give a selection body, and anyone asked to trust a scheme that has not been through a competition,
a checkable rule of thumb with a size attached: whether its designers have ever broken anything. It would bear
on post-quantum processes only by analogy, and attempt 10 shows the lever is nearly used up there.

What I know in advance, said so that it can be held against the result: I know attempt 10's estimate and that
it points the same way. I remember that many early SHA-3 breaks were of submissions by people little known as
cryptanalysts, and that well-known cryptanalysts' designs were broken too (DEAL, for one). I have not looked
at the designers of any candidate in these six competitions and the outcome files hold no designer names. My
expectation is a hazard ratio near 0.5; I put the chance of a yes at about one in three.

## Units
The 237 first-round candidates in `data/ledger/competitions/final.csv` and `data/ledger/competitions2/final.csv`
(`data/ledger/attack_record_sym/units.csv`, written by this commit: competition, candidate, release date `t0`,
chunk; no outcome field).

## Exposure
Exactly the codebook of attempt 10 (`data/ledger/attack_record/CODEBOOK.md`), with the sources for designer
lists given in `data/ledger/attack_record_sym/CODEBOOK_ADDENDUM.md`: `attack_record = yes` if at least one
designer named on the submission had, before `t0`, published a mathematical attack on a named scheme that its
authors did not design. Two independent passes by coders told nothing about outcomes. **Reliability bar:
Cohen's kappa on yes against no at least 0.6; below it the attempt stops as "measurement failed".**
Disagreements go to a third reader. Designer names stay outside the repository.

## Outcome
First severe result against the candidate, as coded for attempts 6 and 8 (`first_severe_date`,
`first_severe_class`), counted if dated on or before `end_of_observation`; time from `t0` (a result dated
before `t0` counts at day 0.5, as in attempt 6); candidates without one are censored at `end_of_observation`.

## Primary test
Cox model for the first severe result over the 237 candidates, stratified by competition, with `attack_record`
and the natural logarithm of the number of designers as covariates. Interval for the hazard ratio of
`attack_record`: attacker-cluster bootstrap (clusters: the `attacker_group` of the first severe result; a
candidate without one is its own cluster; 2,000 replicates, seed 20270112), percentile, at level
1 - 0.05/12 = 99.583%. Replicates that do not converge are dropped and their share reported.

- **YES, PROTECTIVE** if the upper limit is below 1.
- **YES, HARMFUL** if the lower limit is above 1.
- **INCONCLUSIVE** otherwise.

Candidates coded `unobtainable` by both passes are left out and counted.

## Secondary, reported whatever the verdict, never used for it
Without the team-size term; the 78-day outcome as a stratified risk ratio; practical breaks only; each
competition alone; without SHA-3 (half of its early results predate `t0`); the two passes separately; the
symmetric and the post-quantum candidates together (368), stratified by process, which includes attempt 10's
seen result and is labelled so; exposure and event shares by competition.

## What a yes would and would not show
An association, within competition and allowing for team size, between a design team's published attack record
and the hazard of a first severe result, in six symmetric competitions, coded by one model family with no
human check. Not a causal effect of adding an attacker: such teams differ in standing and resources, and
well-known designers may draw more or less scrutiny than unknown ones. Not a statement about post-quantum
candidates beyond what attempt 10 showed.

## After the test
The novelty search of attempt 10 covers this question (it searched for the measurement on any competition);
a top-up search will look at SHA-3, CAESAR and AES retrospectives specifically. Reproduction through
`run_all.sh`, and an adversarial review by a fresh agent given the data and the claim only.
