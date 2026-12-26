# Pre-registration 08: with competitions as the unit, is NGCC out of the human-era range?

Written 2026-12-26, after attempts 1 to 7 and after Karan's instruction to take the work as far as possible,
before any of the coding below. Attempt 8; tested at 0.05 / 8 = 0.00625.

## Why
Attempt 6 compared candidates and failed on the attacker-clustered interval, because three groups set 35 of
NGCC's 54 first events. The unit at which "this competition was different" can honestly be asked is the
competition. Six human-era competitions are in hand; this attempt adds three and asks the question at that level.
I do not expect it to pass (see "What I had seen"). The reason to do it anyway is the data: three more baselines
for the rate at which first-round candidates of an open competition are severely hit, which is the paper's most
useful number for anyone reading early results of a new competition.

## New data
First severe result against every first-round candidate of AES 1998 (15), eSTREAM 2005 (34) and the Password
Hashing Competition 2014 (24), coded by two independent passes under `data/ledger/competitions/CODEBOOK.md` and
`data/ledger/competitions2/CODEBOOK_ADDENDUM.md` (written now). Disagreements on "severe within 78 days" and
date disagreements that could change that code are settled by a third reading. Reliability bar: Cohen's kappa at
least 0.6 on "severe within 78 days" over the three competitions together. A competition in which more than 10%
of candidates have a severe result that cannot be dated to the day is left out of the primary test and reported.

## Primary test
Units: the human-era competitions, k = 9 if all three new ones qualify (SHA-3 2008, CAESAR 2014, NIST
lightweight 2019, NIST PQC 2017, KpqC 2022, NIST additional signatures 2023, and the three new ones). For each,
p_i = the share of first-round candidates with a severe result within 78 days of the time origin (results dated
before the origin count as day 0, as in attempt 6). NGCC: all 119 candidates of its first round (key
encapsulation, key exchange, signature and hash), p_N.
Statistic, on the logit scale with half an event added to each cell:
T = (logit p_N - mean of logit p_i) / sqrt(s^2 (1 + 1/k) + v_N),
where s is the standard deviation of the logit p_i and v_N is the variance of logit p_N over an attacker-cluster
bootstrap of the NGCC candidates (20,000 replicates, seed 20270108, clusters as in attempt 6). T is referred to
Student's t with k - 1 degrees of freedom, two-sided.
- **Out of range**: p below 0.00625 with T positive.
- **Inside the range**: p above 0.20, or p_N not above the largest p_i.
- **Inconclusive**: otherwise.

## Secondary, descriptive, all fixed now
1. The table of nine human-era risks with exact intervals; their mean, standard deviation and range; where NIST
   2017 ranks.
2. The same statistic on the raw scale; with NGCC's key-encapsulation, key-exchange and signature candidates
   only (84), as the paper's headline has it; with the clock of SHA-3, eSTREAM and PHC started at the submission
   deadline; leaving out each human-era competition in turn; symmetric competitions only (k = 6 with the new
   ones) against NGCC's hash track.
3. The pooled human-era risk over all candidates and the 78-day risk ratio of NGCC against it, with Katz and
   attacker-cluster intervals, as in attempt 6.
4. Run breaks only.

## What I had seen
The six human-era risks (0.12, 0.21, 0.23, 0.28, 0.37, 0.39) and NGCC's (54 of 84; 13 of 35; 67 of 119 = 0.56).
With those six alone the statistic is about 2.1 on the logit scale (ignoring v_N) and about 2.8 on the raw scale.
From memory I expect the new risks to be between 0.15 and 0.40 (AES had about five of fifteen broken within a
year, Bernstein 2020; eSTREAM had many early breaks; I have no clear memory of PHC). My expectation: T between
1.8 and 2.8, p between 0.02 and 0.12, verdict **inconclusive**. I record this so that a pass is not a surprise I
can later explain away, and a failure is not one I can dress up.

## What a yes would and would not mean
It would say that the first round of the 2026 competition was hit at a rate outside what nine open competitions
over 25 years produced. It would not say why: NGCC's hash track alone was hit at SHA-3's rate, and maturity of
submissions and the organised tracker cannot be separated from AI assistance at this level either.
