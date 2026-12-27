# Pre-registration 10: do candidates designed by people who had broken something get broken less?

Written 2026-12-27, before any designer list is collected, any bibliography is read and any statistic is
computed. Committed before the coding starts.

## Why this question
Attempt 9 left a description standing: about two thirds to seven tenths of first severe results used a technique
that was already published when the candidate was released. If that is so, the people best placed to avoid such
results are those who have carried out attacks themselves. Cryptographers have said as much for decades ("anyone
can design a scheme that he himself cannot break"), but as far as I know nobody has measured it on a set of
candidates. A yes would bear on how schemes are vetted: organisers could direct first-round review at teams
with no attack record, and designers could add an attacker to the team. This is the one class of covariate the
ledger has not used: who designed the candidate. (`has_prior_pq_designer` in `scheme_features.csv` is a
different thing, design experience, and was coded from memory.)

What I know in advance, and say so that it can be held against the result: I remember many famous candidates
and their designers, and my expectation from that memory is a protective association of moderate size (a hazard
ratio near 0.6) that will probably not reach the level required. I put the chance of a yes at about one in five.
I have not computed anything from the ledger about designers, and the ledger holds no designer names.

## Units
The 131 key-encapsulation and signature candidates of NIST 2017, the 2023 additional signatures and KpqC
(`data/ledger/attack_record/units.csv`, written by this commit from the candidate table: scheme, process,
release date `t0`, chunk; no outcome field). NGCC is left out of this attempt, decided now: its submissions do
not reliably name their designers (`data/ledger/FEATURES.md`, note 1), the bibliographies of designers with
common names cannot be separated in the sources available, and three reviewer groups set most of its first
events. Nothing about NGCC will be claimed.

## Exposure (new coding; codebook in `data/ledger/attack_record/CODEBOOK.md`)
`attack_record = yes` if at least one designer named on the candidate's first submission is an author of a work
made public before the candidate's release date whose main contribution is a mathematical attack on a named
cryptographic scheme, or on published parameters of one, that none of the work's authors designed. Side-channel,
fault and implementation attacks do not count; improved algorithms for a hard problem with no named scheme
broken are recorded separately (`problem_attack`) and used only in a secondary analysis. Each yes carries one
bibliographic record as evidence; each no states that every designer's publication list was looked at.
Two independent passes by coders who are told nothing about what happened to any candidate and are told not to
look it up. **Reliability bar: Cohen's kappa on yes against no at least 0.6; below it the attempt stops as
"measurement failed".** Disagreements go to a third reader who sees both records and decides by the codebook.
Designer names are kept outside the repository; the repository holds the code, the number of designers and the
bibliographic record.

## Outcome
First severe event of the candidate, the paper's primary definition (all severe classes), as built by
`second_strike.load()` from the ledger at this commit.

## Primary test
Cox model for the first severe event over the 131 candidates, stratified by process, with `attack_record`,
signature against key encapsulation, the natural logarithm of the number of designers (a larger team is more
likely to contain an attacker and may differ in other ways), and family in five groups (structured lattice,
unstructured lattice, code, multivariate, everything else) as covariates. Interval for the hazard ratio of
`attack_record`: attacker-cluster bootstrap (clusters as in the paper; 2,000 replicates, seed 20270110), percentile,
at level 1 - 0.05/10 = 99.5%. Replicates in which the model does not converge are dropped and their share
reported.

- **YES, PROTECTIVE** if the upper limit is below 1.
- **YES, HARMFUL** if the lower limit is above 1.
- **INCONCLUSIVE** otherwise.

Candidates coded `unobtainable` by both passes are left out and counted.

## Secondary, reported whatever the verdict, never used for it
The same model for first core events and for first strong events; without the team-size term; without the
family terms; with strata of process by family; NIST 2017 alone; with `problem_attack` counted as a yes; the
two passes separately; exposure shares and crude event shares by family.

## What a yes would and would not show
It would show an association within family and process between a team's attack record and the hazard of a
first severe result, on 131 candidates coded by one model family with no human check. It would not show that
adding an attacker to a team causes anything: teams with attackers differ in standing, resources and choice of
problem. It would say nothing about NGCC or about candidates outside competitions.

## After the test
Novelty search (ePrint, arXiv, the pqc-forum, trackers, the project's notes), reproduction through
`run_all.sh`, and an adversarial review by a fresh agent given the data and the claim only.
