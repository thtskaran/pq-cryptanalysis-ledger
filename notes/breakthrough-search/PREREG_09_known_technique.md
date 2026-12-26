# Pre-registration 09: were most first severe results obtained with techniques already published at release?

Written 2026-12-27, after attempts 1 to 8, before any of the coding below. Attempt 9; tested at 0.05 / 9, that
is with a 99.44% interval.

## Why
The paper measures how often and how soon candidates are severely hit. It does not measure whether those results
needed anything new. If most first severe results apply attacks or exploit pitfalls that were in the literature
when the candidate was submitted, then most early breaks in these processes were preventable by a check against
what was already known, a check a submitter or a selection body can now run cheaply. That is a statement about
how schemes should be vetted, and nobody has counted it for a defined population (to be confirmed by a search
if the test passes).

## Units and coding
The 132 key-encapsulation and signature candidates with a first severe event in the ledger (commit 1e90b07
data; unit list `data/ledger/known_technique/units.csv`, written by `analysis/known_technique_units.py`, 145
severe rows dated on the first-event day). Two independent coders read each row's source and code
`technique_status` under `data/ledger/known_technique/CODEBOOK.md`: `known-applied`, `known-pitfall`, `new` or
`unclear`. A candidate's first severe event is **known** if every one of its first-day rows is `known-applied`
or `known-pitfall` (so that a check against the literature would have removed that day's event entirely); it is
not known otherwise, `unclear` included. Candidates on which the two coders differ, known against not, are
settled by a third reading. Reliability bar: Cohen's kappa at least 0.6 on known against not at candidate level;
below it the verdict is "not measurable".

## Primary test
p = the share of the 132 candidates whose first severe event is known, after adjudication. Interval:
attacker-cluster bootstrap (clusters: the attacker group of the candidate's first event, as in attempts 2, 5 and
7), 20,000 replicates, seed 20270109, percentile interval at 99.44%.
- **Yes, most**: the lower limit is above 0.5.
- **No, a minority**: the upper limit is below 0.5.
- **Inconclusive**: otherwise.

## Secondary, descriptive, all fixed now
1. The share by process, and NGCC against the three earlier processes (difference with a cluster interval).
2. The share by level of the event (core and design-level, coding S), by family group, and for known-applied and
   known-pitfall separately.
3. The share among first events within 78 days, among strong first events, with `unclear` left out, and under
   the laxer rule that a candidate is known if any first-day row is.
4. Each coder's own coding.
5. Days from release to the first event, known against new (medians).

## What I had seen
The ledger notes of many of these rows, read over several days for other purposes, and the statement of Xiong
and Wang that their eight NGCC design flaws each repeat a pitfall known from the NIST process. No tabulation of
any kind. My expectation: a share between 0.55 and 0.75 overall, higher in NGCC than before; kappa between 0.5
and 0.7, so the reliability bar is a real risk; verdict uncertain, about even between yes and inconclusive.

## What a yes would and would not mean
A selection body or a submitter who checked each design against the attacks and pitfalls already published would
have removed more than half of the first severe results these four processes produced. It would not show that
such a check is easy, that the remaining candidates were sound, or that the candidates hit this way had no other
flaw; and "known" is a judgement about techniques, which is why two coders, a third reader and an adversarial
review stand between the count and any claim.
