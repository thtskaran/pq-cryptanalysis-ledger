# Pre-registration 04: would the largest parameter set have saved a deployer?

Written 2026-12-25, after attempts 1 to 3, before any coding or count below. Attempt 4.

## Question
Deployment guidance often treats a larger parameter set as a hedge against cryptanalysis: ML-KEM-768 is
recommended over ML-KEM-512 for margin, and CNSA 2.0 requires the top sets. When candidates in the ledger were
strongly broken, would a deployer who had chosen the candidate's largest parameter set still have had 128 bits
of security?

## Units
Every KEM or signature candidate with a strong first event inside its observation window, as the paper defines
it (`survival.build_table(strong=True)` on the ledger at commit 1e90b07: a practical break, or a theoretical
break or category-drop with a post-attack cost below 2^128; variant scope and refuted claims out). 92 candidates.

## What is coded, per candidate
From the primary source of each strong row inside the observation window (the ledger's `source`, plus the
document it points to; for NGCC tracker rows the tracker's own report), by two independent coding passes under
`data/ledger/top_set/CODEBOOK.md`, which restates these rules:
- `levels`: `multi` if the submission offered parameter sets at more than one claimed security level at the time
  of the attack, `single` if it offered one level only, `unknown`.
- `top`: the fate of the highest-security parameter set, taking all strong rows inside the window together:
  - `falls`: a source shows the attack reaches that set with a cost below 2^128 classical operations; or the
    attack was run on that set; or the attack recovers a key, a plaintext or a forgery at a cost that does not
    depend on the parameter sizes (polynomial time in the parameters, a verification or protocol bypass, a
    trapdoor read off the public key) so that no parameter set of the submission resists it.
  - `survives`: a source states a post-attack cost of 2^128 or more for that set, or states that the attack does
    not apply to it.
  - `unknown`: the sources do not evaluate that set and the attack's cost grows with the parameters in a way that
    does not settle it.
- `basis`: the words the code rests on, and where they were read.
A pass that cannot open a primary source says so; a code that rests only on the ledger's note or on a secondary
survey is marked `secondary` and counts as `unknown` in the primary test.
Disagreements, and every unit not coded `falls` by both passes, are adjudicated by a third reading at the
primary source, recorded with the passage.

## Primary test
Among candidates with `levels = multi`: the share S_upper whose top set did not fall, counting `unknown` (and
`secondary`) as not fallen. This is the most favourable reading for the hedge.
- **Yes, the hedge would usually not have helped**: the one-sided 99% upper limit of S_upper is below 0.5, both
  as an exact (Clopper-Pearson) limit and as the 99th percentile of an attacker-cluster bootstrap (20,000
  replicates, seed 20261229, cluster = attacker group of the candidate's first strong event).
- **No, the hedge would usually have helped**: the one-sided 99% lower limit of S_lower (the share coded
  `survives` outright) is above 0.5 by both methods.
- **Inconclusive**: otherwise, or if fewer than 40 candidates are `multi`, or if the two passes agree on `top`
  for fewer than 80% of units (Cohen's kappa is reported).

## Secondary, descriptive
1. S_upper and S_lower by process, by family (structured lattices on their own), by class of the first strong
   event (practical break against a costed theoretical break or category-drop), and AI-credited against not.
2. Single-level submissions, reported separately: no larger set existed to choose.
3. The complementary population: candidates whose first severe event was not strong (a category-drop or
   theoretical break at or above 2^128, or of unknown cost). There the lowest set already keeps what is known,
   so a larger set was not needed; the count is reported next to the primary so the two can be read together.
4. For `survives` units, the post-attack cost of the top set where a source states one.

## What I had seen
The ledger notes and many sources of these rows, read during the audit, the census, the cost coding and the
practical-break re-read. I know several individual outcomes: for OPS the three sets cost 2^39, 2^45 and 2^90
(falls); for Loong the 512 set was not evaluated (unknown); Rainbow's 2022 break was run on the level-I set only;
MQDSS's forgery left the larger sets well above 128. I have not counted, and I do not know the share. My
expectation: S_upper between 0.15 and 0.35.

## Threats named in advance
- "Strong" selects breaks that are large for at least one set, so a low share is partly built in. Secondary 3
  gives the other half of the picture, and the claim will be stated only for strong breaks.
- A threshold of 2^128 for the top set ignores cost-model differences between sources (gates, bit operations,
  core-SVP). Codes near the threshold (within 2^120 to 2^136) are listed.
- Both coding passes are AI-assisted. Several primary sources are on ePrint, which automated readers could not
  open in earlier passes; those units may end as `unknown`, which pushes S_upper up, against the "yes" verdict.
- The claim is about candidates that broke. It says nothing about how likely a deployed standard is to break.
