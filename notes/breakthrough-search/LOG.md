# Breakthrough search: log

Started 2026-12-25, on the v2.3 ledger (commit 1e90b07). Goal: a new result that changes what someone should do
about post-quantum migration or about how new schemes are vetted. Every attempt is recorded here, failures
included, in the order made.

## Rules, fixed before the first attempt

1. **One primary test per attempt**, written in `PREREG_NN_*.md` and committed before the analysis is run. The
   pre-registration names the question, the data (files and commit), the test, and what counts as yes, no and
   inconclusive. Secondary analyses are listed there too and are descriptive.
2. **Multiplicity.** A primary test counts only at significance level 0.05 / max(5, k), where k is the number of
   attempts made so far, this one included (Bonferroni). So the first five attempts are each tested at 0.01, the
   sixth at 0.0083, and so on. Intervals for a primary test are reported at the matching level (99% for the first
   five) as well as at 95%.
3. **No adjustment after the result.** If an analysis has to change after its output was seen (a bug, a
   definition that cannot be applied), the change is logged here with the reason, the attempt counter goes up by
   one, and the earlier output is kept.
4. **What I had already seen** is declared in each pre-registration, so that a reader can judge how blind it was.
5. A result is called a breakthrough only when all five tests of the goal pass: fixed in advance (this file),
   new (a literature and tracker search finds no earlier report), reproduced (`bash analysis/run_all.sh` through
   `capped.sh`, exit 0, result in its outputs), independently checked (a fresh agent given only the data and the
   claim is told to break it and fails; every ledger change behind it read at its primary source), and important
   (one paragraph: who acts differently, how, and what it does not show).
6. The paper's stated limits stay: the ledger and every coding pass are AI-assisted and no human second coder
   has checked it.

## Candidate questions considered at the start (not yet tested unless listed under Attempts)

- **A. What kind of findings make up the AI-era excess?** Design-level findings (proof gaps, missing checks,
  undersized parameters, leaky signing) against attacks on the underlying hard problem. Would tell a process
  designer where vetting effort pays and a migration planner whether AI-era scrutiny has sped up hard-problem
  cryptanalysis.
- **B. Is a patched candidate as good as a clean one?** Hazard of an independent second severe result after a
  first, against the first-event hazard at the same age. Would bear on patch-and-continue rules in selection
  processes.
- **C. Does a larger parameter set hedge against cryptanalysis?** For each strong first break, whether the
  largest submitted parameter set kept 128 bits. Would bear on "deploy level 5 for margin" advice. Needs new
  coding from primary sources.
- Considered and set aside: defect counts from the tracker's automated sweeps as a leading indicator of design
  breaks (the unbroken NGCC candidates I listed for the census carry about as many non-severe rows as the cohort
  average, so I have partly seen the answer and it looks null); an "AI replay" of 2017 submissions (training-data
  leakage cannot be excluded); time-compression of scrutiny as an accelerated-failure-time factor (confounded
  with cohort quality and a restatement of Table 4).

## Attempts

(none yet)

## Waiting for me (Karan)

- Making anything public: posting the preprint, the obvix.io articles.
- A human second coder for the ledger (packet in `data/ledger/human_validation/`).
