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

### Attempt 1: level of the AI-era excess. INCONCLUSIVE (not a result)
- Pre-registration: `PREREG_01_level_of_ai_era_excess.md`, commit cc6b9df, before any computation.
- Run: `analysis/level_of_excess.py` on the v2.3 ledger (1e90b07); output `analysis/out/level_of_excess.md`.
- Primary (design-level share of first severe events within 78 days, NGCC minus the three earlier processes,
  attacker-cluster bootstrap, 20,000 replicates):
  - coding C1: 36/54 against 16/32, difference +0.167, 95% [-0.116, +0.427], 99% [-0.205, +0.509];
  - coding S: 34/54 against 10/32, difference +0.317, 95% [+0.033, +0.562], 99% [-0.052, +0.629].
  - The rule needed the 99% interval above 0 under both codings. It is above 0 under neither. **Verdict:
    inconclusive.** My recorded expectation (difference positive) matched in sign only.
- Secondary, descriptive, and not confirmable on these data because I have now seen them:
  - 78-day risk of any design-level severe row, NGCC against NIST 2017: 4.6x under C1 (clustered 2.0-13.4),
    11.3x under S (39/84 against 3/73; clustered 4.1-39.6). Of any assumption-level row: 2.3x under C1
    (0.8-7.0), 1.8x under S (25/84 against 12/73; 0.8-4.0).
  - Practical breaks, coding S: assumption-level 7/84 against 8/73 (0.76x); design-level 15/84 against 2/73.
  - Against the 2023 additional signatures the assumption-level ratio is about 1 under every definition.
  - The pooled earlier group hid a difference between its parts: under S the design share is 3/15 in NIST 2017
    and 6/15 in the 2023 signatures. Testing NGCC against NIST 2017 alone now would be choosing the comparison
    after seeing it; it is not done.
- What it leaves: a description worth one paragraph in the paper, labelled as having failed its pre-registered
  test. No claim.

### Attempt 2: does a first severe result predict an independent second one? INCONCLUSIVE (not a result)
- Pre-registration: `PREREG_02_second_strike.md`, commit 8989365, before computation.
- Run: `analysis/second_strike.py`; output `analysis/out/second_strike.md`.
- Primary: hazard ratio of "has had a first severe event" for an independent second one, stratified Cox:
  **0.72**, attacker-cluster bootstrap 95% [0.46, 1.04], 99% [0.40, 1.20]; 132 first events, 36 independent second
  events among 131 candidates observed after a first. The rule needed the 99% interval above 1. **Verdict:
  inconclusive.** My recorded expectation (2 to 4) was wrong in direction: the point estimate is below 1.
- Secondary: 0.61 without NGCC, 0.83 in NGCC alone; 0.59 where the first event was patched (10 second events
  among 45), 0.78 where it was not; with family group as a covariate 0.64 (Wald 0.43-0.95). Of 122 candidates
  observed at least 30 days after a first event, 35 had an independent second one (median gap 10 days).
- What it leaves: no support for "one strike predicts another", and a hint of the opposite that these data
  cannot establish. The pre-registration set no equivalence band, so "a patched candidate is as good as a clean
  one" is not a result either.

### Attempt 3: do glue findings predict a later break of the core mathematics? INCONCLUSIVE (not a result)
- Pre-registration: `PREREG_03_glue_predicts_core.md`, commit 8989365, before computation.
- Primary: hazard ratio **1.18**, attacker-cluster bootstrap 95% [0.49, 2.70], 99% [0.38, 3.59]; 85 first core
  events, 13 of them after a glue finding. Neither "yes" (99% above 1) nor "no association of practical size"
  (95% inside 0.5 to 2.0). **Verdict: inconclusive.** My expectation (0.7 to 1.7) contains the point estimate, but
  the interval is too wide to say so.
- Secondary: NGCC alone 0.64 (0.22-1.85), earlier processes 1.91 (0.84-4.33); mirror direction 0.61 (0.25-1.51).
- What it leaves: with 13 exposed events the question cannot be answered here.

### What the three failures say about the search
All three asked for a moderate effect in 215 candidates at the 99% level. The ledger can settle only large
effects or proportions far from a threshold. The next attempts are chosen with that in mind, and the choice is
written down before they are designed in detail: (a) a proportion with a stated threshold that needs new coding
from primary sources (what a larger parameter set would have saved a deployer), and (b) what a claimed security
proof predicts, split by the level of the break.

### Attempt 4: would the largest parameter set have saved a deployer? INCONCLUSIVE (not a result)
- Pre-registration: `PREREG_04_top_parameter_set.md`, commit 34d0220; sheet and codebook committed before coding.
- Coding: two independent passes over the 92 strongly broken candidates (`data/ledger/top_set/coder_a_*.csv`,
  `coder_b_*.csv`), every code resting on a primary source the coder opened; agreement on the fate of the top set
  0.91 (Cohen's kappa 0.85), on levels 0.98. The 44 units not coded "falls" by both passes, or coded differently,
  had a third reading at the primary source (`adjudication_ngcc.csv` by this session against the saved tracker
  reports, `adjudication_non_ngcc.csv` by a third reader); `final.csv`.
- One rule was added at adjudication, after both passes were in and before the count: when a submission offers
  several sets at its top level, the code is "survives" if a source shows at least one of them keeping 2^128, and
  "falls" only if every top-level set the sources evaluate falls. It decided MQ-Sign (survives through the RR
  variant), RLCE and qTESLA (unknown). A requirement stated as a number of signatures with no work figure, for a
  set that was not run, was coded "unknown" (BiT, CreTAKE, CS).
- Primary, 84 multi-level candidates (`analysis/out/top_set.md`): the highest-security set **fell in 42, survived
  in 25, unknown in 17**. S_upper (not fallen) 0.50, one-sided 99% upper limit 0.63 exact and 0.64 clustered;
  S_lower (survived outright) 0.30, 99% lower limit 0.19 and 0.16. "Yes" needed the upper limit below 0.5, "no"
  the lower limit above 0.5. **Verdict: inconclusive.** My expectation (0.15 to 0.35 not fallen) was too low.
- Secondary: where the first strong event was a run break, the top set survived in 2 of 36 and fell in 27; where
  it was a costed estimate below 2^128, it survived in 23 of 48 and fell in 15. By process the not-fallen share
  runs from 0.40 (NIST 2017) to 0.56 (NGCC). Eight submissions offered a single level. 21 surviving sets have a
  stated post-attack cost (median 2^215; five within 2^128 to 2^136).
- What it leaves: a description. A deployer of the largest set would have kept 128 bits in something between
  three and five of every ten strong breaks, and almost never when the break was one that was actually run.

### Attempt 5: what does a claimed security proof predict? Passed its pre-registered test, then FAILED the measurement check: NOT ESTABLISHED
- Pre-registration: `PREREG_05_proof_claims_by_level.md`, commit 34d0220, before computation.
- Run: `analysis/proof_by_level.py`; output `analysis/out/proof_by_level.md`.
- Primary (hazard ratio of a claimed full proof for the first core event, stratified by process, with type;
  200 candidates with a coded proof feature, 121 claiming a full proof; 35 and 46 core events): **0.34**,
  attacker-cluster bootstrap 95% [0.19, 0.52], 99% [0.15, 0.58], no bootstrap replicate at or above 1 in 2,000
  (Wald p = 0.00001). The rule needed the 99% interval below 1. **Verdict: yes.** Multiplicity: this is attempt 5
  of 5, tested at 0.01; the Wald p-value would survive a Bonferroni correction for several thousand attempts.
  My recorded expectation was about 0.6; the estimate is stronger.
- Secondary, as pre-registered: first glue event 0.94 (bootstrap 95% [0.44, 1.73]); ratio of the two 0.36 (95%
  [0.16, 0.82], 99% [0.12, 1.17]); NGCC alone 0.43 (Wald 0.18-1.05) for core, 1.83 (0.64-5.23) for glue, 1.07 for
  any severe event; earlier processes 0.31 for core, 0.60 (0.28-1.30) for glue; without low-confidence feature rows
  0.37; with assumption novelty 0.41 (0.25-0.67).
- Post hoc robustness, run after seeing the result and labelled so in the output:
  - **With family group as a covariate the hazard ratio is 0.60 (Wald 0.35-1.00, p = 0.052); with family and
    novelty 0.67 (0.39-1.14).** Proof claims are unevenly spread over families (48 of 60 coded structured
    lattices claim one, 7 of 26 multivariate candidates, 2 of 13 in the "other" family), so part of the result is
    the family effect the paper already reports. This is the main weakness.
  - It is not a lattice effect: without lattices 0.35 (0.20-0.59). Within code-based candidates 0.39 (0.17-0.92).
  - Gradient: partial proof against full 1.82, no proof against full 10.9.
  - Under coding C1 0.44; strong core events only 0.27; practical core breaks only 0.23; human-credited only 0.30.
  - The 15 uncoded candidates imputed against the result: 0.48 (0.31-0.74).
- What can be claimed so far: a claimed full reduction is a strong marker of a lower core-break hazard, in the
  earlier processes and (less surely) in NGCC, and about half of that marker is shared with design family. It
  shows no association with glue findings, but the interval there is wide and the two cohorts point in different
  directions. Nothing here says that proving makes a scheme safe.
- **Test 2, novelty (done 2026-12-25): no earlier report found.** `NOVELTY_05_proof_result.md` is the searcher's
  report. Nothing found relates a proof claim to later breaks with counts, rates or a model, for any competition.
  Closest: Bernstein, ePrint 2023/1838, which says the comparison has not been made (Damgard gives anecdotes,
  Koblitz and Menezes collect failures of "provably secure" systems with no baseline); Peikert's 2021 pqc-forum
  argument that tight reductions have not hidden a real gap (examples for lattices, no denominators); Bernstein,
  ePrint 2019/691, a taxonomy of how proof-based arguments fail. Damgard's 2007 position paper expects
  reductions to remove design-level shortcuts, the opposite of what is seen here. Gaps: ePrint PDFs could not be
  opened by automated readers, so the two TU/e evaluation reports on KpqC (2023/1853, 2024/2077), which discuss
  each candidate's proof claims, were not read (I tried the university portal as well: refused); Google Scholar's
  cited-by list was not available. The search also turned up a competitor not in the project's notes: Potvin,
  "How Long Encryption Lasts", Zenodo, 14 December 2026, a pre-registered Kaplan-Meier analysis of 67 deployed
  primitives; it has no proof covariate, but it matters for any "first survival analysis" wording in the paper.
- **Blind re-coding of the proof feature (done 2026-12-26): the feature is not reliable.** Protocol
  `data/ledger/proof_recode/PROTOCOL.md`, written and committed (8b97c24) before the re-coding, set the bar:
  kappa below 0.6, or disagreement related to the outcome, and attempt 5 is not established. A fresh coder read
  the submitted specifications of 64 sampled candidates without the ledger. Result
  (`analysis/out/proof_recode_check.md`): agreement on yes against partial-or-no **0.72, Cohen's kappa 0.40**; on the
  three codes 0.64, kappa 0.30. Disagreement is not related to having a core event (Fisher p = 1.0), and the
  association is there under either coding (hazard ratio 0.34 with the feature file, 0.27 with the second coder's
  values substituted for the 64; in the 64 alone 0.52 and 0.17). But the bar was on reliability, and it is not met.
  **Attempt 5 is logged as not established.**
- Why the two coders differ: the feature's definition mixes two things. One is whether the specification states a
  security theorem for the full scheme. The other is whether the assumption the theorem rests on is a standard
  problem or one the submission introduces ("partial" covers a new assumption of the submission's own). Ten of
  the 18 disagreements turn on that second clause (HAWK, Biscuit, Lynxer, Facto-DSA, LoongKEM and others have full
  theorems under assumptions of their own). The rest turn on how much of a cited or sketched proof counts. With
  the second clause inside the exposure, "fewer core breaks among proof-claimers" is partly "fewer core breaks
  among schemes on standard assumptions", which the paper already reports as assumption novelty.
- **Adversarial check (test 4), finished 2026-12-26: verdict WEAKENED.** Full report: `ADVERSARY_05_report.md`. A
  fresh reviewer, given the raw ledger files and the claim and told to break it, reproduced the primary estimate
  (0.338; 99% 0.15 to 0.60) and every stated qualification, and found: (a) the result is carried by the 28
  candidates coded "no proof", 24 of them core-broken; yes against partial alone is 0.55 (99% 0.25 to 1.23) and 0.94
  with family adjusted; (b) stratified by family instead of process the ratio is 0.74 (0.45 to 1.24); (c) nine
  re-codings out of 200 would bring the 99% bound to 1; (d) reading all 79 specifications coded partial or none,
  it would re-code 29 to 40 as stating a full reduction, among them schemes coded "no" (pqsigRM, HiMQ-3, RaCoSS);
  applied to both arms the estimate holds (0.31), but the NGCC comparison group shrinks to between one and five
  candidates. Its words: "The primary result reproduces ... But it is not a contrast between full and partial
  proofs." It also confirmed from git that the pre-registration preceded the analysis script by 16 minutes.
  This agrees with the re-coding check. Attempt 5 stays not established. Tests 3 and 5 are not pursued for it.

### Attempt 6: is the AI-era early break rate out of range for a human-era open competition? INCONCLUSIVE (not a result)
- Pre-registration: `PREREG_06_outside_baseline.md`, commit f6016a1, with units and codebook, before any coding.
  Analysis script committed before any coding result (bd1469a is the coding; the script is one commit earlier).
- New data: first severe result for every first-round candidate of SHA-3 2008 (51), CAESAR 2014 (57 submissions;
  SCREAM and iSCREAM are one) and NIST lightweight 2019 (56), by two independent passes from the organisers'
  comment archives, mailing lists and the SHA-3 Zoo's page histories. The passes agree on "severe within 78 days"
  for 164 of 165 rows (Cohen's kappa 0.99). The one disagreement (Lilliput-AE: a report dated day 77, public on
  day 81 or 84) was settled by this session at NIST's comment file; seven date disagreements that do not touch
  the 78-day code were settled by a third reader (`adjudication.csv`). `final.csv`; merge rules in
  `analysis/competitions_final.py`.
- Clarifications made after pass A reported and before pass B ran, both in the direction of the codebook's
  "first public date": a date printed on a report that was not yet public does not count; a forgery that yields a
  valid tag for an unqueried input in the claimed model is severe whatever it is called.
- 78-day risk of a first severe result: SHA-3 20/51 (0.39), CAESAR 16/57 (0.28), lightweight 13/56 (0.23);
  pooled 49/164 (0.30). NGCC KEM and signature candidates 54/84 (0.64).
- Primary: risk ratio NGCC / pooled three = **2.15**. Katz interval 95% [1.62, 2.86], 99.17% [1.47, 3.15];
  attacker-cluster bootstrap 95% [1.20, 3.21], 99.17% [0.85, 3.74]. NGCC is above each competition singly. The
  rule needed both 99.17% intervals above 1; the clustered one is not. **Verdict: inconclusive.** My expectation
  (yes, ratio 2 to 3, SHA-3 closest) was right about the numbers and wrong about the verdict: I did not allow for
  how few attackers stand behind NGCC's events (17 groups for 54 first events, three of them for 35; the three
  earlier competitions have 34 groups for 49).
- Secondary: against SHA-3 alone 1.64 (clustered 95% 0.88-3.16), CAESAR 2.29, lightweight 2.77. SHA-3 against
  NIST PQC 2017: 1.91 (Katz 95% 1.08-3.36; clustered 0.90-3.92). Like for like, NGCC's hash track against SHA-3:
  13/35 against 20/51, ratio **0.95** (Katz 95% 0.55-1.64). Over the six human-era cohorts the 78-day risk runs
  from 0.12 to 0.39 (mean 0.27, s.d. 0.10); NGCC's 0.64 is 1.64 times the highest. Run breaks only: 20/84 against
  17/164, ratio 2.30 (clustered 95% 0.63-5.06). One-year risk: CAESAR 23/57 (0.40), NIST PQC 2017 26/73 (0.36).
- Novelty search (`NOVELTY_06_outside_baseline.md`): no earlier cross-competition comparison under one definition,
  and no comparison of NGCC with any competition other than NIST PQC 2017. Precedents for the framing: Bernstein,
  "Cryptographic competitions" (ePrint 2020/1608), which defines the probability of a break within M months and
  gives one data point (5 of 15 AES submissions within 12 months); single-competition counts for SHA-3 round 1 in
  the SHA-3 Zoo, which match ours (21 of 51 at day 70 counting two near-generic results we exclude).
- What it leaves, and it matters for the paper: the headline "3.1 times NIST PQC 2017" was measured against the
  second-lowest of six human-era baselines. Against SHA-3 2008 the ratio is 1.6 and not established; for hash
  functions, the only like-for-like comparison, there is no excess at all. NGCC's rate is still the highest of
  seven cohorts. This goes into the paper as a qualification of the headline, not as a result.

### Attempt 7: does a stated security reduction predict fewer core breaks? Re-measurement. PASSED ITS TEST; adversarial review: WEAKENED. An established association, NOT a breakthrough
- Pre-registration: `PREREG_07_stated_reduction.md`, commit 27f0335, with units and codebook; analysis script
  `analysis/stated_reduction.py` committed (13f4507) before any coding came back.
- Two blind passes over all 215 specifications started 2026-12-26, five coders each.

- 2026-12-26 07:50: all ten coders stopped at the five-hour usage limit before writing anything; resumed after the
  reset (pass A first, pass B a few minutes later), same briefs.
- Before any coder file was opened: `stated_reduction.py` got three environment overrides (input directory, output
  directory, replicate count) and was dry-run on random synthetic codes in the scratch directory to check that it
  runs end to end (it does; random codes give a hazard ratio near 1). No real coding was read. The script was
  added to `run_all.sh` after `outside_baseline.py`.

- 2026-12-26 08:22: both passes complete, 215 of 215 specifications obtained by each (none unobtainable). Raw
  coder files committed before any outcome model was run. Agreement on `theorem = full` against not: 209 of 215
  (0.97), Cohen's kappa 0.92 (bar 0.60: met). Three codes: 208 of 215. Full by process: NIST 2017 49 and 50 of 73,
  additional signatures 26 and 27 of 41, KpqC 12 and 12 of 17, NGCC 76 and 76 of 84. Six disagreements (Gui, NTRU
  Prime, RVB, Preon, LoongKEM, Polar-KEM) sent to a fresh blind third reader; I do not adjudicate them myself
  because I know what happened to these schemes. Assumption code among candidates both call full: 8 of 161
  differ.
  Seen at this point and declared: the dry run on synthetic codes printed real event totals (85 candidates with a
  core event, 68 with a design-level one), which are properties of the outcome, not of the exposure.

- Third reading (blind, fresh reader, committed before the outcome model ran): Gui full, NTRU Prime full, RVB
  full, Preon full, Polar-KEM full (the official package holds a specification PDF with a labelled theorem that
  the GitHub mirror lacks), LoongKEM component (its theorems assume uncompressed keys; the submitted scheme
  compresses them). The reader applied the codebook literally: a specification that asserts the notion as proved
  counts as `full` however thin the argument (RVB is the weakest case).
- **Result (2026-12-26 08:46, `analysis/out/stated_reduction.md`). Pre-registered verdict: YES.**
  - Exposure: full 166, component 35, none 14; nothing left out.
  - Primary, first core event: 56 events among 166 with a full statement, 29 among 49 without. Hazard ratio
    0.35; Wald 95% [0.21, 0.57]; attacker-cluster bootstrap 95% [0.20, 0.57], 99.29% [0.16, 0.74]; no failed
    replicates. My recorded expectation (0.3 to 0.5) held; kappa came out far above my expected 0.55 to 0.75.
  - First glue event: 1.17 (bootstrap 95% [0.55, 2.38]). Ratio core / glue 0.30 [0.12, 0.75].
  - Secondary, as registered: family group as a covariate 0.58 [0.34, 0.98]; stratified by family group 0.77
    [0.46, 1.28]; earlier processes alone 0.39 [0.23, 0.67]; NGCC alone 0.23 [0.08, 0.64] (8 candidates without
    a full statement); lattices left out 0.44 [0.26, 0.73]; pass A alone 0.38, pass B alone 0.33. Three levels
    against no full statement: full under a standard assumption 0.26 [0.15, 0.46], full under an assumption of
    the submission's own 0.55 [0.31, 0.97]. Agreement with the old feature file: 0.76, kappa 0.46.
  - **Not yet a result.** Passed: fixed in advance, multiplicity (7 attempts, 99.29%), reliability. Still to
    do: reproduction through `run_all.sh`; check of the coders' quotes against the specification texts; a
    fresh adversarial reviewer with only the data and the claim; top-up of the novelty search of attempt 5; the
    importance paragraph. The limit I registered in advance stands: with the model stratified by family the
    estimate is 0.77 and its interval includes 1.

- Checks after the test (2026-12-26):
  - Quotes: of 436 coder and adjudicator quotes, 377 are found whole in the specification texts and 46 in part;
    the 13 not found are theorem statements whose formulas the text extraction breaks. None looks invented.
  - Novelty top-up (`NOVELTY_07_topup.md`): no earlier report found.
  - **Adversarial review** (`ADVERSARY_07_report.md`; a fresh reviewer given the data, the loaders and the claim,
    not the analysis script, the notes or the paper). Its verdict, quoted: "**Verdict: WEAKENED.** Claim 1
    reproduces exactly and I could not break the process-stratified association. What fails is what is built on
    it: the family-adjusted result does not hold at the claim's own 99.29% level, claim 2 is an inconclusive
    result worded as a null, and the 'three times the hazard' warning sign adds almost nothing once family is
    known."
    What it could not break: HR 0.35 reproduces; it holds under codings C1 and C2 (0.28, 0.26), with follow-up cut
    anywhere from 30 to 730 days (0.25 to 0.37), leaving out any one family (0.30 to 0.40), any one process (0.22
    to 0.44), any one candidate, the five largest attacker clusters (0.38), and under the reviewer's own
    re-reading of 47 specifications (0.27 to 0.43). Not-full candidates leave observation sooner, which works
    against the claim.
    What it did establish (the family-adjusted figures re-computed by me, same numbers):
    1. Family. With family dummies 0.58 (99.29% 0.28 to 1.19); family strata 0.77 (0.38 to 1.55); process by
       family strata 0.60 (0.27 to 1.34). No family-adjusted estimate excludes 1 at the pre-declared level.
       Within family, component against full is 1.14 (0.65 to 2.01); what is left sits in the 14 specifications
       with no reduction-style statement (2.02, 0.91 to 4.49). NIST 2017 alone: 0.68 (0.31 to 1.48). For strong or
       run core breaks with family strata: 0.91 and 0.93.
    2. Use. As a flag, "no full statement" catches 29 of 85 core-broken candidates (sensitivity 0.34,
       specificity 0.85); "family is multivariate, other or braid" does better with no reading at all (0.36,
       0.92); adding the flag to type and family moves concordance from 0.734 to 0.739.
    3. Wording. The glue result is inconclusive, not null (1.17 under coding S, 0.74 under C1; the core-against-
       glue contrast itself holds, ratio 0.30, 0.14 to 0.64). The "own assumption" figure of 0.55 depends on
       counting 13 disputed assumption codes as own. LUOV (component against none) was not adjudicated, by the
       pre-registered rule, but `final.csv` labels it as agreed.
- **Outcome under the five tests.** 1 fixed in advance and survives multiplicity: yes. 2 new: yes (no earlier
  measurement found). 3 reproduced through `run_all.sh`: run in progress when this was written, see below.
  4 independent check fails to break it: **no; narrowed.** 5 changes what someone should do: **no.** The honest
  statement is the one I registered as the limit beforehand, now with numbers: specifications that state
  full-scheme security belong to design families that are core-broken less often, and within a family the
  statement is not shown to tell a selection body anything. Not a breakthrough. It goes into the paper as a
  measured association with that limit, and the search continues.
- By-product worth keeping: the first reliable coding of what 215 specifications claim (kappa 0.92), which
  replaces the feature that failed in attempt 5; and a second, blind coding of whether the assumption is the
  submission's own (kappa 0.88), which agrees with the feature file's `assumption_novel` on only 0.69 of 197
  candidates (kappa 0.32; the two definitions differ: "novel" includes variants up to two years old, "own"
  includes the one-wayness of the submission's own trapdoor). The paper's novelty-standardised results should be
  re-checked against it; logged as a robustness task, not an attempt.

### Attempt 8: with competitions as the unit, is NGCC out of the human-era range? INCONCLUSIVE (not a result), as expected
- Started 2026-12-26 evening after Karan's instruction "go as further with it as possible". I had set this
  question aside (see below) because the test is unlikely to pass; I run it after all because the three extra
  baselines are worth having in the paper whatever the test says, and the pre-registration states the expected
  failure so that it cannot be dressed up afterwards.
- Pre-registration: `PREREG_08_competition_range.md`, commit fc416cc, with `data/ledger/competitions2/` (units
  and codebook addendum). Analysis script `analysis/competition_range.py` committed (39ef4c9) before any coding
  came back, dry-run only on synthetic codes outside the repository.
- Two independent passes over AES 1998 (15), eSTREAM 2005 (34) and PHC 2014 (24) started, three coders each.
- Also written, not yet run: `analysis/core_by_family.py`, an exploratory table (not an attempt) of core breaks
  by design family.

- 2026-12-26 22:20: all six coder files in and committed before the outcome was computed. The passes agree on
  "severe within 78 days" for all 73 candidates (kappa 1.00); they differ on the later record of two candidates,
  which does not touch the 78-day code, so no third reading was needed. Time origins confirmed by both coders
  from the organisers' own pages: AES 20 August 1998, eSTREAM 13 June 2005 (the day its website went up), PHC
  1 April 2014. Close calls both coders decided the same way, as not severe: DEAL and FROG (AES; counting them
  would make AES 4 of 15), SSS, Hermes8 and DICING (eSTREAM), POMELO's reference-code bug (PHC).
- **Result (`analysis/out/competition_range.md`).** 78-day risk: AES 2 of 15 (0.13), eSTREAM 6 of 34 (0.18),
  PHC 0 of 24. Nine human-era competitions: mean 0.21, standard deviation 0.12, range 0.00 to 0.39; NIST 2017 is
  fifth from the lowest. NGCC as a whole 67 of 119 (0.56).
  - Primary: T = 1.50 on 8 degrees of freedom, two-sided p = 0.17 (needed below 0.00625). **Verdict:
    inconclusive.** My recorded expectation was T between 1.8 and 2.8 and p between 0.02 and 0.12; it came out
    weaker, because PHC's zero stretches the spread on the logit scale (without PHC: T = 2.12, p = 0.07).
  - Secondary: raw scale T = 2.17 (p = 0.06); NGCC's 84 key-encapsulation and signature candidates T = 1.75 (logit)
    and 2.57 (raw, p = 0.03); symmetric competitions against NGCC's hash track T = 0.75. Pooled over candidates:
    NGCC's 84 against all 368 human-era candidates (89 hit, 0.24) 2.66 (Katz 95% 2.09 to 3.38; attacker-cluster
    95% 1.50 to 3.64, 99.17% 1.09 to 4.07); all 119 against 368: 2.33 (cluster 95% 1.33 to 3.25, 99.17% 1.03 to
    3.67). These pooled intervals now exclude 1 at the level attempt 6 was held to, but they are a secondary of
    an eighth attempt and are not claimed as a test passed.
- What it adds to the paper: the base rate now rests on nine competitions over 25 years (89 of 368 first-round
  candidates severely hit within 78 days), and the statement "NIST 2017 was a low baseline" has to be corrected
  to "NIST 2017 was a middling one" (fifth of nine).

### Exploratory, not an attempt: severe results aimed at the hardness problem, by family (2026-12-27)
- First seen in a cross-tabulation while checking attempt 7's review, so it cannot meet test 1 and is not
  offered as a breakthrough. Because it is large, it was written up as a claim and given to a fresh reviewer
  with the data and loaders only (`ADVERSARY_FAMILY_report.md`).
- The reviewer's verdict, quoted: "**Verdict: WEAKENED.** The direction survives everything I tried; the wording
  and the precision do not."
  - Could not break: the ratios stay well above 1 for the first 78 and 365 days, with eliminated candidates kept
    at risk, with one broken candidate per attacker, without the four largest attacker groups, with design
    lineages collapsed, under stricter definitions of a real break; lattices are not less watched (events per
    candidate-year 4.65 structured lattice, 4.28 code-based, 2.50 multivariate).
  - Did establish: "had its mathematics broken" over-reads the core label (margin findings, among them BIKE, HQC
    and, in its reading, Classic McEliece); the ledger is stricter about small shortfalls for non-lattice
    candidates than for lattice ones (counting them alike: 2.3 and 5.2); the ridge penalty I had called small
    moves the estimates (5.2 and 13.6 without it, 2.9 and 5.7 at 0.05); my subset figures had folded families
    without events into the reference; "design-level findings strike all families alike" is not supported
    (code-based 1.1 to 2.2 depending on the coding).
- `analysis/core_by_family.py` was rewritten to carry those checks (no penalty as the main model; margin
  findings by rule; subsets restricted to the three families; adjusted model; design-level under three
  codings) and the paper's paragraph (Section 4.2) uses the reviewer's narrowed wording. What stands: results
  aimed at the hardness problem or trapdoor were recorded for 10 of 68 structured-lattice, 31 of 53 code-based
  and 21 of 28 multivariate candidates; ratios about 3 to 5 and 6 to 15; run core breaks 1 of 68, 7 of 53, 11
  of 28.

### Independent number check of v2.6 (2026-12-27 01:25)
- A fresh read-only agent checked every number in the text changed since v2.5 against the outputs (375 numbers):
  369 match, 1 mismatch, 2 rounded the wrong way, 3 not traceable inside the repository; plus 8 overstated
  statements, 7 inconsistencies, 6 stale references. Report kept at
  `/home/karan/.cache/two-clocks-scratch/check26/REPORT.md` (outside the repository). All fixed in the text.
  The ones that changed meaning:
  - the assumption code differs between the readers for 14 candidates, not 13 (13 remain disputed after the
    third reading);
  - the family ranges had dropped their low end ("3 to 5 and 6 to 15" is now "2 to 5 and 5 to 17", stated as
    hazard ratios, with the share ratios of about four and five beside them); the reviewer's even-handed
    re-count was quoted on a different penalty from the paper's main figure (now 2.5 and 5.8, like for like);
    "the ledger is not even-handed" overstated what the reviewer showed (two matched pairs, no one-way bias);
  - the core-against-design-level contrast of attempt 7 (0.30) was given with its 95% interval only; at the
    99.29% level it is 0.09 to 1.16;
  - "NIST 2017 sits at their mean" followed the pooled 24%; the mean meant is that of the nine rates (21%);
  - five merged schemes were read from a later-round specification, and one coder's note calls a candidate
    withdrawn: two exceptions to "blind to what happened later", now stated;
  - DAGS, one of the benchmark's 45 "no published practical attack" candidates, has a practical break in the
    ledger; said so.
- Three items in the replay paragraph are traceable only to the external paper, which was read verbatim by two
  fetch agents on 26 December (their reports are in this session's record, not in the repository): the phrase
  "break a codebase, not the primitive" (Section 4.2 of arXiv 2607.18538v2), DAGS's three random oracles sharing
  one hash (same section), and the benchmark's home institution (its repository is `ethz-spylab`).

### Final reproduction of v2.6 (2026-12-27 01:14 to 01:58)
- After the last change to any analysis script (`core_by_family.py`, commit 93d110d): `bash analysis/run_all.sh`
  through capped.sh on the low-power cores with the heat guard (log `run_all12.log`). **EXIT 0**, 42 steps.
  Every data and output file is byte-identical to the committed state; the only difference is the date line of
  `data/ledger/VALIDATION.md`. `stated_reduction.md` prints the pre-registered verdict YES with the primary row
  unchanged (0.35; 0.20 to 0.57; 0.16 to 0.74); `competition_range.md` prints INCONCLUSIVE.

### Reproduction of v2.6 (2026-12-26 22:25 to 2026-12-27 about 00:30)
- `bash analysis/run_all.sh` through capped.sh, pinned to the two low-power cores with a guard that pauses only
  this job above 93 °C (log `run_all11.log`): **EXIT 0**, 42 steps, with `stated_reduction.py` (attempt 7),
  `competition_range.py` (attempt 8) and the exploratory `core_by_family.py` as steps. Every data and output file
  byte-identical to the committed state, except one value in `stated_reduction.json` (kappa of the assumption
  code) that differed in its sixteenth decimal: a sum over a set whose order varies between runs. The function
  now sorts and rounds to ten decimals, and the script was re-run on its own.
- An earlier run on 26 December (`run_all9.log`) had exited 127 at the attempt-7 step: I had added it with the
  wrong helper name (`run` for `step`). Fixed before the run above (`run_all10.log`, EXIT 0, on the state before
  attempt 8).

### Attempt 9: were most first severe results obtained with techniques already published at release? PASSED ITS TEST narrowly; adversarial review: BROKEN as worded. NOT ESTABLISHED, not a breakthrough
- Started 2026-12-27 after the stop check asked for the search to continue. The question is one the paper does not
  ask and I have not computed: whether a candidate's first severe result needed anything that was not already in
  the literature when the candidate was released. A clear majority would mean most early breaks were preventable
  by a check against what was known, which bears on how submissions are vetted.
- Pre-registration `PREREG_09_known_technique.md`, codebook, unit list (132 candidates, 145 first-day severe rows,
  from `analysis/known_technique_units.py`) and analysis script `analysis/known_technique.py`: commit 449f977,
  before any coding. The script was dry-run on synthetic codes outside the repository (it runs; at a share of
  0.60 the 99.44% interval is about 0.48 to 0.71, so a true share of about 0.64 or more is needed to pass).
- Two independent passes started, four coders each (NIST 2017; additional signatures with KpqC; NGCC in two
  halves).

- 2026-12-27 02:25: all eight coder files in and committed before agreement was computed. Agreement, known against
  not, at candidate level: 128 of 132 (0.97), kappa 0.93; four codes at row level: 140 of 145, kappa 0.95. Four
  candidates (CS, DARTS, HK17, Picnic) sent to a fresh third reader. The outcome has not been computed.
- **Added before the outcome is computed, as a stricter bar.** The two coders are instances of the same model
  with the same brief, and their lists of hesitations read alike, so their agreement may measure consistency of
  one reader more than reliability of the coding. A third coder running on a different model (Opus) codes a
  seeded random sample of 40 candidates (`sample_c_units.csv`, seed 20270110) under the same codebook, without
  seeing any other coding. Fixed now: if Cohen's kappa between that coder and the adjudicated coding, known
  against not, is below 0.6 on the sample, the result is logged as not established whatever the primary test
  says; the share of known in the sample under that coder's own codes is reported beside the main figure.

- 2026-12-27 02:35: **the different-model check could not be run.** The coder started on Opus 5.6 was stopped at
  once by that model's cryptanalysis safeguards (the request was refused before any work; the notice says the
  safeguards in this area are conservative and may block unrelated-seeming work). I did not retry on another
  model and did not do that coder's work myself: a refusal is not something to route around. Consequence, fixed
  now and before the outcome is computed: the stricter bar I added cannot be met or failed; the reliability
  evidence for attempt 9 is the two same-model passes and the third reading only, and whatever the primary test
  says, the write-up must state that agreement between two instances of one model is not an independent check
  and that a human second coder, or a coder on another model, is still missing. Listed under "Waiting for me".

- Third reading (fresh reader, committed before the outcome): CS new, DARTS new, Picnic new (the authors present
  the attack as devised in the paper), HK17 known-applied (the equivalent-key search of Shpilrain 2008 on a
  Stickel-type exchange).
- **Result (2026-12-27 02:40, `analysis/out/known_technique.md`). Pre-registered verdict: YES, MOST.**
  - Primary: 93 of 132 candidates (0.70) had a first severe event obtained with a technique or pitfall already
    published at release; attacker-cluster bootstrap 95% [0.58, 0.80], 99.44% [0.52, 0.83]. The lower limit
    clears 0.5 by 0.02. My recorded expectation (0.55 to 0.75; kappa 0.5 to 0.7) held for the share and was far
    too low for agreement.
  - Rows: known-pitfall 52, known-applied 50, new 42, unclear 1.
  - Secondary: NGCC 46 of 54 (0.85); the three earlier processes 47 of 78 (0.60, 95% 0.48 to 0.72: not
    established on their own); difference +0.25 (0.02 to 0.40). NIST 2017 22 of 39, additional signatures 16 of
    26, KpqC 9 of 13. Design-level first events 48 of 60 (0.80), core 45 of 72 (0.62). Structured lattice 26 of
    31, code-based 27 of 40, multivariate 13 of 24. First events within 78 days 70 of 86 (0.81, 0.69 to 0.89);
    strong first events 48 of 77. Laxer rule 94; each coder alone 94. Median days from release to the first
    event: 12 when the technique was known, 144 when it was not.
  - **Not yet a result.** Passed: fixed in advance; multiplicity (ninth attempt, 99.44%); the two-pass
    reliability bar. Not available: the different-model check (refused). Still to do: novelty record,
    reproduction through `run_all.sh`, adversarial review, importance paragraph. Weak points I can already see:
    the margin over 0.5 is two points, so three or four re-coded candidates would undo it; the human-era
    processes alone do not clear 0.5; "known" is a judgement made by two instances of one model.

- Prior-art search (`NOVELTY_09_known_technique.md`): no earlier count found.
- **Adversarial review** (`ADVERSARY_09_report.md`; a fresh reviewer with the data, the loaders, the coders'
  saved sources and the claim). Its verdict, quoted: "**Verdict: BROKEN.** Broken as worded, in three places."
  1. "Most". Everything reproduces (93 of 132; 0.525 to 0.83 at 99.44%), and no analysis choice fixed in advance
     overturns it. But the margin is 0.025 and does not survive the reviewer's re-coding of four flagged lines
     from the sources (Rhyme, SNOVA, Classic McEliece, REDOG: 89 of 132, lower limit 0.49), nor leaving out first
     events that are only a length cap or a parameter shortfall (70 of 109; 0.46), nor first events that were run
     or cut security below 128 bits (48 of 77; 0.42), nor first events aimed at the hardness problem (45 of 72;
     0.42), nor NGCC (47 of 78; 0.43). A random sample of 32 unflagged lines was confirmed 32 of 32, and every
     quotation checked is real; the weakness is in the 33 lines where the coders hesitated or named the prior work
     from memory.
  2. The 12 against 144 days. Built in: half the known candidates are NGCC, where nothing can be later than 78
     days. Within processes it holds in NIST 2017 (44.5 against 349) and the additional signatures (10 against
     388.5) and is reversed in NGCC (9 against 6.5) and KpqC; and it is confounded with the kind of document
     (papers describe themselves as new and arrive later; forum messages do not).
  3. "A check would have removed about seven in ten first severe results." Unsupported: 47 of the 93 candidates
     have a later severe row, 30 from a different attacker group with a different technique, none of them coded.
  On the reliability figure: the two coders hesitate on the same 31 lines and resolve 27 of them the same way,
  and supply the same references from memory, so kappa 0.93 is the repeatability of one reader, not a check of
  the coding; for 15 of the 93 known candidates neither coder opened the source in full.
- **Outcome under the five tests.** 1 fixed in advance and survives multiplicity: yes, by 0.025. 2 new: yes.
  3 reproduced through `run_all.sh`: run in progress when this was written, see below. 4 independent check fails
  to break it: **no; broken as worded.** 5 changes what someone should do: not on this evidence. Not a
  breakthrough. What goes into the paper is the reviewer's narrowed description: on this coding about two thirds
  to seven tenths of first severe results used a technique or pitfall already published at release (coding
  uncertainty roughly 0.61 to 0.73 on top of the sampling interval), "most" is not established, and nothing is
  shown about what a check would have removed.
- Ledger points the reviewer raised, to be read at their sources before anything is changed: GCKSign's first
  severe event is dated at a report of 2 December 2023 while the result it rests on appears to be a bulletin post
  of 26 December 2022 (day 25 instead of 366); ALTEQ's forgery of 18 July 2023 is filed as an implementation
  finding while the MEDS result that reuses it is severe; three NGCC first-day rows carry the tracker's
  "implementation" scope.

- Reproduction (2026-12-27 02:40 to 03:17, `run_all13.log`): `bash analysis/run_all.sh` through capped.sh with the
  attempt-9 steps, **EXIT 0**, 44 steps, every output byte-identical to the committed state;
  `known_technique.md` prints 93 of 132 and the verdict as registered. So tests 1 to 3 hold for the count and
  test 4 does not: the result is logged as not established.
- After that run: the reviewer's sensitivity table was added to `known_technique.py` as a labelled section (my
  script gives its numbers: without NGCC 0.44, without length caps and parameter shortfalls 0.46, run or below
  128 bits 0.42, hardness problem 0.42, without the largest cluster 0.50; 47 of the 93 have a later severe row).
  `known_technique_units.py` was taken out of the pipeline: the coding is tied to the first events of the ledger
  as it stood at registration, and the ledger is about to change (next item).
- **Ledger correction found by this review, read at the source by me.** GCKSign (KpqC): the ledger's first severe
  event was a placeholder dated at the TU/e report of 2 December 2023 (report not opened). The result is the
  kpqc-bulletin post "Analysis of GCKSign" of 26 December 2022 by Minkyu Kim, Han Sol Ryu and Ho Chang Lee:
  key recovery in the core-SVP model at 2^65.12, 2^55.77 and 2^120.60 for Parameter II, III and V against claims
  of 2^125, 2^183 and 2^267; the designers replied on 14 January 2023 that the proposal "does not provide the
  hardness we claimed". That is a category drop on day 25 after public release, not day 366. Applied by
  `analysis/review_apply.py` (new update slice; the placeholder row stays with a pointer). KpqC's 78-day count
  goes from 2 to 3 of 17, which moves the baseline table, attempt 8's statistic and the survival figures at the
  margin; all are regenerated by the pipeline and the text follows the outputs (v2.7).
- Checked and not changed: ALTEQ's forgery of 18 July 2023 stays an implementation finding. Saarinen's comment
  says the filter "was not done in the specification or the reference implementation"; the designers' reply of
  19 July says the specification requires the matrices to be invertible and the implementation omitted the
  check. Disputed, so the weaker class stands, as the ledger's rule has it. MEDS's own team reported its
  specification as affected, which is why that row is severe.

### v2.7: ledger correction, determinism fix, reproduction (2026-12-27 03:20 to 05:11)
- `review_apply.py` added to the pipeline; full run on the corrected ledger (`run_all14.log`): EXIT 0, 44 steps.
  The ledger has 1,299 event rows and 272 severe rows for key-encapsulation and signature candidates; first
  severe events stay at 132, strong first events go from 92 to 93. No verdict line of any attempt changed.
  Largest movements: KpqC 78-day count 2 to 3 of 17; attempt 7's hazard ratio 0.35 to 0.37; the exploratory
  family ratios for core results 5.2 and 13.6 to 4.6 and 11.6 (GCKSign is a structured-lattice candidate whose
  first severe event is now a core result); the prediction model's one-year AUC 0.83 to 0.80 with the calibration
  gate now failing on the primary cell (it trains on KpqC).
- **A reproducibility flaw in my own code, found by the number synchronisation.** The attacker cluster of a
  candidate was taken as the first row after a sort by date, with pandas' default sort, which is not stable. Ten
  candidates have two attacker groups on their first-event day, so adding one unrelated row reassigned eight of
  them and moved clustered intervals that had nothing to do with the correction. Every such sort is now stable
  (commit de3c933; ties keep ledger order). Full run again (`run_all15.log`): EXIT 0, 44 steps; 17 output files
  moved in clustered intervals; no verdict changed. The outputs committed at 6377fe4 are the ones v2.7 reports.
  This does not change any earlier conclusion, but every clustered interval printed before v2.7 was computed
  with an arbitrary tie-break for those ten candidates.
- Attempt 4's coding covers the 92 candidates with a strong first event before the correction; GCKSign, the 93rd,
  is not coded (its largest set was put at 2^120.6, which would count as fallen).

### v2.7 text: number synchronisation and independent check (2026-12-27 05:15 to 06:00)
- An independent pass matched every number in the paper, article, NUMBERS and README to the corrected outputs:
  151 replacements, nine of them rewordings where the new number made a sentence false (the mean of the nine
  human-era rates is 22% against NIST 2017's 21%; the established-assumption contrast now spans zero; the
  prediction model's calibration gate fails on its primary cell; 33 of 54 from three groups under either rule).
- A second, fresh agent then checked the finished v2.7 text against the outputs (about 2,900 data values): no
  missed or half-updated number from the correction; ten passages with other faults, seven of them older than
  v2.7. All fixed: two double roundings (1.11 to 1.10; Akamai 96 to 95 percent), attempt 9's sensitivity figures
  were lower limits printed as if they were shares, the family range now says it leaves out "breaks that were
  run" (9.7 and 71 on a single lattice event), the AI stress factor 6 is called what it is (a round figure above
  5.5), the calibration sentence names the one cell that passes, three stale section references in the README,
  the article's "never practically broken" (DAGS has a practical break in our ledger). Also reconciled in the
  text: 39 + 49 = 88 of 89 (HAETAE), 556 against 569 tracker findings, the three abstract figures that moved.
- Pipeline time measured on the last run: 42 minutes on four efficiency cores (04:29 to 05:11). The comment in
  `run_all.sh`, the README and Appendix H now say so; only that comment changed in the script after the run.
- Left as they are, with the reason: six roundings where the output prints a trailing 5 and no further digit is
  stored; "five units are merged schemes" in attempt 7 against six in Section 3 (SMAUG-T is not flagged in
  `proof_statement/units.csv`); Appendix C's start month for the estimator history.

### Attempt 10: do candidates designed by people with a prior attack record get broken less? INCONCLUSIVE (not a result)
- The stop hook asked for the search to continue after I had asked Karan whether to stop. Looking again for a
  covariate the ledger has never used, I found one class: who designed the candidate. The ledger holds no
  designer names; `has_prior_pq_designer` (design experience, from memory) is a different thing and is already
  in two models.
- Pre-registration `PREREG_10_attack_record.md`, codebook and outcome-free unit list
  (`data/ledger/attack_record/`), analysis script `analysis/attack_record.py`, committed before any designer
  list or bibliography is collected. Level 0.05/10: a 99.5% attacker-cluster interval. 131 candidates (NIST 2017,
  2023 signatures, KpqC); NGCC left out, decided in advance, for measurement reasons.
- The script was run once on random synthetic codes outside the repository to check that it runs end to end
  (exposure drawn at random with probability 0.35: hazard ratio 1.09, 99.5% interval 0.58 to 2.07 on 40
  replicates). That shows the test needs a hazard ratio of about 0.5 or lower to pass. My stated expectation is
  about 0.6, so the likeliest outcome is inconclusive; chance of a yes about one in five.
- Choices made and not asked about: mathematical attacks only; attacks on one's own scheme excluded; attacks
  on a hard problem with no named scheme recorded separately and used only in a secondary analysis; team size
  and family in the primary model because every earlier passing result was cut down on family.

- **Novelty search** (`NOVELTY_10_attack_record.md`, run while the first coding pass was under way, before any
  result): no earlier measurement found outside this project. Nearest: Schneier's 1999 remark that the five
  best-rated AES candidates came from teams with cryptanalysts (an anecdote, no rule, no table); in software,
  the "Build it, break it, fix it" contests (team size predicts fewer security bugs; builders' attack experience
  not measured). **Inside the project, something I had not kept in mind when registering:** the family
  reviewer's report has `has_prior_pq_designer` (design experience, from memory) at a hazard ratio of 0.53
  (0.32 to 0.87) in an exploratory adjusted model for core events on four processes. That is a different
  exposure, coded differently, but it is a team-level covariate with a known protective estimate, so attempt 10
  is not the first look at who designed a candidate. One secondary analysis added to the script now, before any
  coded exposure has been joined to an outcome: the primary model with `has_prior_pq_designer` as a further
  covariate. The primary test is unchanged.
- **Seen while the first pass came in (exposure only, no outcome):** the first two finished chunks have 9 of 10
  candidates each with an attack record. If that holds, the group without one is small and the test has less
  power than the dry run suggested. The definition stays as registered.

- **Coding** (2026-12-27, two passes of 13 coders each, run at the same time, each told nothing of outcomes):
  pass A 118 yes / 13 no, pass B 117 yes / 14 no; agreement 130 of 131, kappa 0.96 (bar 0.6). One
  disagreement (kpqc-fibs: pass B had not found a Korean-journal paper that Crossref does not index); a third
  reader read the record at its source and decided yes by the codebook, low confidence. Coder files, third
  reading and one formatting fix (line-number prefixes on the ids of one file) were committed before the model
  was run (9e33f36 and the two commits after it).
- **Result, pre-registered verdict INCONCLUSIVE.** 131 candidates, 118 with an attack record; first severe
  results 68 of 118 against 10 of 13. Hazard ratio 0.33; model 95% 0.14 to 0.80 (p = 0.014);
  attacker-cluster bootstrap 95% 0.12 to 0.88, **99.5% 0.07 to 1.43** (5.3% of 2,000 replicates dropped).
  Secondary: core 0.37, strong 0.35, without team size 0.20, NIST 2017 alone 0.45 (0.14 to 1.49), with prior
  design experience 0.32, pass B alone 0.56 (0.24 to 1.28).
- **Why it failed, and what I got wrong in advance.** I expected a hazard ratio near 0.6 and wrote that the
  test needed 0.5: the estimate is lower than both, and it still fails, because I had assumed about a third of
  teams would have a record and nine in ten do. Thirteen unexposed teams cannot carry a 99.5% interval. A stricter
  exposure (an attack in the same family, or a share of designers) would have had variation, but choosing it
  now, after seeing this result, would be the adjustment the rules forbid; it could only be a new attempt on
  new coding, and its outcome is now partly foreseeable from this one.
- **Limits of the measurement, as the coders reported them.** DBLP refused automated access (not worked around),
  so publication lists came from ePrint author listings, Crossref, Semantic Scholar, OpenAlex and others, each
  incomplete; a "no" is therefore weaker than a "yes". Several coders saw titles dated after the release date
  while scanning lists, and some saw other coders' process lines or shared helper files in the session's
  scratch folder for a few minutes; none reports using any of it, but the two passes were not sealed from each
  other. One coder stopped its own stalled script with a name pattern that could have matched another coder's
  process. All coding is by one model family; no human check.
- No adversarial review was commissioned: there is no claim to break. Reproduction: the step is in
  `run_all.sh` (45 steps); the run is recorded below.

### Attempt 11: does the submission-time risk score pick out the candidates an independent AI replay beat? INCONCLUSIVE (not a result)
- Found while attempt 10's reproduction was running: the benchmark's public repository tree (saved on 26
  December for v2.6) names its tasks by tier, so the candidates it classes as having no published practical
  attack can be listed without reading any result. 46 second-tier tasks map to NIST 2017 candidates in the
  ledger; 45 have coded features (the 46th is the merged NTRU unit). The ten beaten are those already quoted in
  Section 4.3.
- Pre-registration `PREREG_11_replay_score.md`, unit list `data/ledger/replay_benchmark/units.csv` (names and
  the benchmark's reported outcome only), script `analysis/replay_score.py`; committed before the script is
  run. No new coding. One-sided exact Mann-Whitney at 0.05/11.
- My stated expectation: about one chance in twenty of a yes, because many candidates the benchmark did not
  beat have severe results in the ledger and should score high. Worth doing because it is the only external
  check available for the paper's claim about prediction, and it costs minutes.

- **Result, pre-registered verdict INCONCLUSIVE.** 45 units, 10 beaten. Area under the curve 0.55, one-sided
  exact Mann-Whitney p = 0.3190 (needed: below 0.004545). Family-only model 0.55; reference-code bugs alone
  0.60; design-level wins alone 0.44; units with no severe result within a year 0.58; ranks of the beaten 2
  to 39 of 45. As expected: the score points at candidates the ledger records as broken, most of which the
  benchmark did not beat.
- **What it is worth.** Not a result, but a limit that belongs in the paper: Section 4.4's claim about
  prediction has no outside support. One sentence added to Section 4.4.
- Reproduction of attempt 10 (`run_all16.log`): EXIT 0, 45 steps, every data and output file byte-identical
  (only the figure PDFs' embedded dates differ). Attempt 11's step added afterwards (46 steps).

### Independent check of the v2.8 additions (2026-12-27, about 08:00)
- A fresh agent recomputed attempt 10 with its own Cox model and attempt 11 by calling the script's functions
  read-only. Every number matched. Commit order confirmed clean for both attempts (pre-registration, units and
  script before coder files, before the third reading, before any output).
- Nineteen corrections, all applied. The ones that matter: (1) attempt 11's text stated a null as shown ("does
  not discriminate"); with ten events the area's rough 95% range is 0.34 to 0.76, so the text now says "is not
  shown to". (2) "Surviving" and "nobody had practically broken" were wrong for the benchmark's class: the
  ledger holds a practical break for five of the 45 (DAGS, RankSign, DME, qTESLA, Rainbow), and Section 4.3's
  older sentence named only DAGS; corrected there too. (3) My after-the-fact explanation of the null is not
  borne out by the secondary analyses and is now labelled as one reading. (4) Attempt 10's 13 candidates come
  from at most 11 teams. (5) The coders' independence was described as "good"; the paper now says what
  happened. (6) The earlier exploratory estimate for design experience (0.53) is now quoted beside the result.

### Final reproduction of v2.8 (2026-12-27 07:46 to 08:26)
- `bash analysis/run_all.sh` through capped.sh (`run_all17.log`), with the steps of attempts 10 and 11: EXIT 0,
  46 steps executed, every data and output file byte-identical to the committed state (only the figure PDFs'
  embedded dates differ; reverted).
- A slip of mine: I started a dry run of the next script while the pipeline was still running; the package
  temperature passed 93 °C and the guard paused the dry run (exit 147). One heavy job at a time means one.

### Attempt 12: designers' attack records and first severe results in six symmetric competitions. REGISTERED (2026-12-27, about 08:30)
- Prompted by attempt 10, and said so in the pre-registration: the same question where the exposure should
  vary. Units: the 237 first-round candidates of AES 1998, eSTREAM 2005, SHA-3 2008, CAESAR 2014, PHC 2014 and
  NIST lightweight 2019, whose first severe results were coded twice for attempts 6 and 8 (93 dated severe
  results, all within observation). New coding: the attempt-10 codebook, unchanged, with an addendum that only
  names the sources for designer lists. Level 0.05/12: a 99.583% attacker-cluster interval.
- Pre-registration `PREREG_12_attack_record_symmetric.md`, unit list and addendum
  (`data/ledger/attack_record_sym/`), script `analysis/attack_record_sym.py`; committed before any designer
  list is collected. The script was run once on random synthetic codes outside the repository (exposure drawn
  with probability 0.6: hazard ratio 1.15, interval 0.74 to 1.84 on 60 replicates), which shows the test needs
  a hazard ratio of roughly 0.55 or lower.
- Stated expectation: a hazard ratio near 0.5; chance of a yes about one in three. This is the first attempt
  since the seventh that I think has a real chance, because the comparison group should be large and the data
  are fresh.
- Correction to what I wrote for attempt 10: I said NGCC submissions do not reliably name their designers. The
  ICCS notice does list submitters (`kpqc_ngcc_SOURCES.md`, line 97). The reason that stands for leaving NGCC
  out is the other one: three reviewer groups set most of its first events, so an attacker-clustered interval
  there is too wide to decide anything (attempt 6).

### After attempt 9: routes examined and set aside before any test (2026-12-27, about 06:00)
Worked through on paper, without computing any statistic that a test would use. Recorded so they are not tried
again and so the reasons can be checked.
- **A tenth test at the level of competitions.** A tenth attempt must meet 0.005. With NGCC as the only AI-era
  competition the logit-scale statistic is 1.48 on 8 degrees of freedom (attempt 8). Adding AI-era cohorts would
  not rescue it soon: with two AI-era cohorts both at NGCC's rate the two-sample t is about 2.1 (p about 0.07),
  and an assumption-free rank test needs the AI-era cohorts to be the top k of 9 + k, which has probability
  1/55 for k = 2, 1/220 for k = 3 (0.0045, the first that passes). **Three independent AI-era competitions, all
  above every human-era one, are the least that this route needs; one exists.**
- **How many unbroken candidates carry an undetected flaw (capture and recapture between reviewers).** A new
  kind of estimate, and the one that would bear most directly on how a selection process reads "no attack so
  far". Not sound on this record, for three reasons seen before touching the data. (1) With attacker groups as
  the sampling units, the usual lower bound f1^2 / (2 f2) is a lower bound only when groups are alike: for one
  candidate with detection odds o_j by group j, P(2) = q[(sum o)^2 - sum o^2] / 2, so unequal groups make the
  expression an overestimate of q = P(0), while unequal candidates make it an underestimate; NGCC has a few
  sweepers and many one-off attackers, so the sign of the bias is unknown. (2) A two-list estimate is a lower
  bound when the lists are blind to each other. One blind list exists (MechCrypto's autonomous sweep of all 119
  candidates); its rows are its authors' own severity gate, unconfirmed, and its overlap with the public record
  is reported by its own authors, so the count is neither clean nor new. (3) Every other list is a reviewer who
  could read the public tracker and had reason not to repeat what was posted, which pushes overlap down and the
  estimate up: the direction a reviewer would attack first. No design removes all three.
- **Attention as the explanation of survival** (did the unbroken candidates simply get less review). Partly
  seen during the census (the unbroken NGCC candidates carry about as many non-severe rows as the cohort
  average), and review that finds nothing leaves no row, so the ledger cannot measure it.
- **Leading indicators among non-severe findings, within-family contagion, venue of first report, selection
  outcomes against early record.** Each is either already in the paper as description (Sections 4.1 and 5), was
  seen while building the tables, or is true by construction (committees drop broken candidates).
- **Fresh candidate-level data outside the ledger** (the Chinese 2019 competition, proposals outside
  competitions, deployed-library advisories). No sampling frame, thin public cryptanalysis, or denominators
  (deployment, attention) that grow with the numerator.

**Where this leaves the search after nine attempts.** Nothing I can start on my own has both a real chance of
passing at the tenth-attempt level and of surviving the adversarial review that has cut down every passing
result so far. What remains needs Karan (list below) or time: NGCC's second year, and at least two more AI-era
competitions.

### After attempt 7: questions examined and set aside before any test (2026-12-26 evening)
Each of these was worked through on paper; none was pre-registered, because the design shows in advance that the
test could not come out as a result. Recorded so they are not tried again.
- **Has AI raised the hazard for candidates that were already vetted?** (the gap Section 7.2 names: "nothing in
  the ledger measures AI acceleration for mature schemes"). Not identifiable from the ledger. Within a process
  every candidate has the same release date, so calendar year is a function of age; the only contrast is between
  processes at the same age (the 2023 signatures in 2026 against NIST 2017 in 2020 to 2021), which is the cohort
  comparison again with different cohorts. Seen while checking: outside NGCC the ledger has 36 event rows dated
  2026 (26 to 66 a year in 2019 to 2025), four of them AI-assisted (HAWK twice, KINDI, the module-lattice papers).
- **Is NGCC outside the range of human-era competitions, with competitions as the unit?** Adding eSTREAM 2005,
  PHC 2014 and AES 1998 would give nine human-era cohorts. With the six in hand (0.12 to 0.39) and NGCC as a
  whole at 67 of 119 (0.56), a prediction-interval test gives t about 2.1 on the logit scale and about 2.8 on the
  raw scale; at the level an eighth attempt must meet (0.00625) it would need about 4. Three more cohorts cannot
  change that unless they are nearly identical to each other. Chance of passing: a few percent. Not worth sixty
  specifications' worth of new coding; the two extra baselines would be a small descriptive gain.
- **Do the hash-function findings differ in kind (design-level against core) between NGCC and SHA-3?** 13
  against 20 events; and the AEAD competitions show that human reviewers found mode-level flaws within days in
  2014 and 2019, so "design-level" is not an AI signature in symmetric cryptography. Underpowered and not
  interpretable.
- **Post-selection failure, PQ against symmetric competitions.** From what I already know of the round-2 records
  the contrast is about 35% against about 20% on 48 and 75 candidates, which is p about 0.04; and I know too much
  of the outcome for it to be fixed in advance.
- **Core-break incidence by family** (structured lattices 10 of 68, code 31 of 53, multivariate 21 of 28). A much
  starker contrast than the paper's hazard ratios of 2.0 and 2.1 for all severe events, but I saw it in a
  cross-tabulation while verifying the reviewer's family rule, so it can only be reported as description.

**Where this leaves the search.** Seven attempts; the ledger settles large contrasts between cohorts and families
and nothing finer, for two reasons that more attempts do not remove: there is one AI-era competition, and three
attacker groups set 35 of its 54 first events. Every remaining question I can pose either is not identifiable
(calendar time), needs an effect larger than exists (competition-level tests), or has been seen. What could still
produce a decision-changing result needs things I may not start on my own: the AI replay experiment (withdrawn
by Karan on 7 December), or a human second coder.

**What the search did turn up that is worth having, outside the test protocol.** CryptanalysisBench (arXiv
2607.18538v2; Section 4.2 and Appendix F read verbatim by two fetch agents, independently) is a third-party AI
replay on 63 NIST 2017 candidates. Of the 45 with no published practical attack, its agents (two hours each) won
the security game against ten: KINDI by a design flaw (the chosen-ciphertext lemma), LIMA and DAGS by
specification gaps, seven by reference-code bugs; none by an attack on a hard problem. Put beside the ledger
(design-level severe findings: NIST 2017 3 of 73 within 78 days and 10 while under observation; NGCC 39 of 84;
core within 78 days: NGCC 25 of 84, 2023 signatures 12 of 41, ratio 1.02) it is independent support for the
reading that attempt 1 could not establish: what AI-assisted review has added so far is detection of design-level
flaws, and the rate of core breaks is where the latest human-era cohort left it. Written into Section 4.3 of
v2.6 as outside evidence, single-source and unconfirmed, not as a result of ours.

### Reproduction of v2.5 and the independent number check (2026-12-26)
- `bash analysis/run_all.sh` through capped.sh (log `run_all8.log`), with the attempt-6 steps: EXIT 0, every
  data and output file byte-identical to the committed v2.5 state.
- An independent read-only check of every number in the text changed since v2.3 (258 numbers): 250 match, 3
  mismatches, 2 rounding, 3 untraceable; plus 7 unsupported claims, 5 inconsistencies and 5 stale version
  references. All fixed in the text for v2.6. The two that matter:
  1. **SHA-3 time origin.** 10 of SHA-3's 20 results within 78 days are dated in the 40 days between the
     submission deadline and NIST's posting (the pre-registered origin) and count as day 0 under the codebook's
     rule. The paper did not say so. Added, labelled as after the result, to `outside_baseline.py`: clock from the
     submission deadline 19/51 (0.37; NGCC/SHA-3 1.73, hash track 1.00); results after the posting only 10/51
     (0.20) or 10/41 (0.24). The pre-registered verdict of attempt 6 (inconclusive) is unchanged; the paper and
     article now state the choice.
  2. **Lightweight forgery count.** "NIST's report lists 13 forgeries, agreeing with ours" was a coincidence of
     totals: only 7 candidates are in both lists. Sentence rewritten.
  Smaller: "none passed its test" (attempt 5 did pass its test; now "none is established"), "the slow case" (NIST
  2017 is second-lowest; KpqC is lower), "between 1.6 and 3" (table has 3.1 and KpqC 5.5), "44 cases" (42 + 2),
  33 against 35 first events by three groups (two assignments of jointly credited events; both now stated),
  Potvin's unit (67 primitive-and-parameter-set units, clocked from first standardisation; re-read at Zenodo).

### Reproduction of v2.4 (2026-12-26, about 04:20 IST)
`bash analysis/run_all.sh`, run through `capped.sh -m 6G`, 37 steps including the five search analyses and the
proof re-coding check: exit 0. Every data file and output is byte-identical to the commit; the only change is the
date in the title line of `data/ledger/VALIDATION.md`. The adversarial reviewer's report for attempt 5 is now in
the repo (`ADVERSARY_05_report.md`). Still not done for v2.4: an independent check of the new numbers in the
paper.

## Restructure and public release (2026-12-28)
- On Karan's instruction the paper was restructured into a standard preprint, *How Fast Do New Cryptosystems
  Break? Base Rates from Ten Open Competitions, 1998-2026* (`paper/paper.md`, `paper/preprint.pdf`, 19 pages):
  no version line, the usual section order, version history moved to `paper/CHANGELOG.md`, the common-mode,
  India and migration-model sections moved to `paper/companion/`, *Two Clocks* v2.8 archived. No number
  changed (checked mechanically: the only new number is 237 = 164 + 73). An independent referee-style check of
  the new text was started and had not reported when this entry was written.
- The referee-style check reported later the same day: 86 points, 79 with an exact replacement, all applied
  (two paragraph breaks by hand). Every number it checked in the new text was right except one description:
  "164 of 165 candidates" was agreement on coding rows (SCREAM and iSCREAM were coded separately and count as
  one candidate). What it added that matters: a limitations paragraph for the six symmetric competitions, with
  the pre-registered sensitivity that had been left in an output file (with the weaker results that the
  codebook sets aside counted as events in SHA-3, CAESAR and the lightweight process, NGCC's ratio to them
  falls from 2.15 to 1.18); the fourth event definition and the definition of an attacker group, which the
  restructuring had dropped; the twelfth registered question, which the paper now names as unfinished; the
  repository address in the availability statement; and softer wording in the Discussion where it had stated
  as shown what the results leave unestablished. The abstract is 298 words. The first page carries no date,
  as Karan asked for no versioning there.
- Karan then asked for the repository to be made public. I did not flip the working repository: it and its
  history hold the raw per-host India scan, which the paper and `SCAN-POLICY.md` say is not released, and the
  harness of the AI-replay experiment that was withdrawn. I asked; Karan chose a clean public copy. It is
  https://github.com/thtskaran/pq-cryptanalysis-ledger : the same 97 commits with the same dates, filtered to
  leave out `data/scans/`, `analysis/out/india_hosts.csv`, `analysis/out/india_mx.csv`,
  `experiments/ai_replay/`, two third-party paper texts in `notes/sources/` and `article/`, with commit
  author addresses replaced by a GitHub no-reply address and one personal address in a coder file redacted.
  Verified before the push: no withheld path and no personal address in any commit; after it: the README and
  the PDF load without a login and the per-host file returns 404. The working repository stays private.
- To update the public copy: in `~/.cache/two-clocks-scratch/public-copy`, add the working repository as a
  remote, cherry-pick the new commits (none may touch a withheld path), remove the remote, run `git gc
  --prune=now`, check `git log --all --format=%ae` shows only the no-reply address, then push.
- Not decided, and Karan's to decide: a licence for the public repository (it has none, so all rights are
  reserved by default), posting the preprint to a preprint server, and the obvix.io article.

## Waiting for me (Karan)

- Making anything public: posting the preprint, the obvix.io articles.
- A human second coder for the ledger (packet in `data/ledger/human_validation/`).
- The AI replay experiment (`experiments/ai_replay/`, harness built) that you withdrew on 7 December: not run, because you withdrew it.
- You wrote "go as further with it as possible" on 26 December. I took that as leave to do everything on the
  ledger side (attempt 8 with three more competitions, the family split and its review, the replay paragraph,
  v2.6) and **not** as lifting your withdrawal of the AI replay experiment, which you made explicitly on 7
  December; say so if you want it run.
- Scratch downloads (specifications and competition records the coders fetched, about 4 GB) are in
  `/home/karan/.cache/two-clocks-scratch/`; they were moved there from the memory-backed `/tmp` when the machine
  ran out of swap. Nothing in the repository depends on them; delete the folder whenever you like.
- Attempt 9's coding has been checked only by two instances of the same model. I tried to add a coder on a
  different model (Opus 5.6); its cryptanalysis safeguards refused the task outright, and I did not look for a
  way around that. A human reader, or your decision on how else to get an independent coding of the 132 first
  events (`data/ledger/known_technique/`), is needed before that result can be called independently checked.
- Whether to keep searching after nine attempts. My assessment (sections "After attempt 7" and "After attempt
  9" above): the questions this ledger can answer at the required confidence are used up, and the routes that
  looked new (a competition-level test, an estimate of undetected flaws from reviewer overlap) fail on arithmetic
  or on assumptions before any data are touched. The things that could still give a decision-changing result
  are yours to start: the AI replay experiment, now with a published design to follow (CryptanalysisBench:
  security games, two-hour budgets, a post-cut-off control), though the refusal of the Opus coder suggests
  parts of it would meet the same safeguards; a human second coder; or waiting for NGCC's second year.
- v2.7 is complete on main (ledger correction, determinism fix, text synchronised and independently checked,
  PDF rebuilt). Nothing has been made public.
