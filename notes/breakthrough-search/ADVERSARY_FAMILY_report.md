# Adversarial review: core breaks by design family

## (a) Verdict: WEAKENED

The direction of the pattern survived every attack I could make: code-based and multivariate candidates had a
first "core" severe event far more often than structured-lattice candidates, under every event definition, time
window, censoring rule, attacker collapse and adjustment I tried. No analysis brought either ratio to 1.

What does not survive is the wording and the precision:

1. "Had its mathematics broken" overstates what the core label records. It includes parameter shortfalls of
   under one bit. 9 of the 31 code-based candidates counted have nothing else, including all three NIST
   round-4 code-based KEMs.
2. The second half ("design-level flaws were found at about the same rate in every family") is not supported.
   It is an inconclusive null under coding S and turns into a code-based excess under the other codings.
3. "Four times" and "ten times" are one point in a range of about 2 to 6 and 5 to 20, set by an undisclosed
   sensitivity to the ridge penalty and by where the severe/not-severe line is drawn. Several subset figures in
   claim 5 are not against the reference group the claim names.

Required wording is at the end of section (c).

## (b) Evidence

All numbers are mine, from `r1`..`r16` in this directory (outputs in `out_*.txt`). Hazard ratios are against
structured lattices, Cox, stratified by process, with type, Wald 95% unless stated. "pen" is the lifelines ridge
penalizer.

### 1. Reproduction (`out_repro.txt`, `out_match.txt`, `out_boot.txt`)

| claim | stated | recomputed | status |
|---|---|---|---|
| 1 shares | 10/68, 5/19, 31/53, 21/28, 2/8, 4/17, 2/8, 10/14 | identical | reproduces |
| 2 code-based | 4.3 (2.2 to 8.1); bootstrap 2.5 to 8.7 | 4.26 (2.23 to 8.14); bootstrap 2.59 to 8.48 (300 reps, 0 failed) | reproduces |
| 2 multivariate | 10.2 (4.5 to 23.0); bootstrap 4.8 to 25.4 | 10.21 (4.53 to 23.02); bootstrap 4.74 to 25.04 | reproduces |
| 3 design-level | 1.06 (0.55 to 2.05); 0.56 (0.25 to 1.29); shares 0.26 to 0.38 | identical; shares 0.26 to 0.35 for n > 10 | reproduces |
| 4 any severe | 2.4 and 2.7 | 2.37 (1.48 to 3.81); 2.72 (1.48 to 4.98) | reproduces |
| 5 earlier three | 4.3 (1.8 to 10.2); 10.5 (4.0 to 28.0) | 4.29 (1.80 to 10.20); 10.53 (3.96 to 28.00) | reproduces |
| 5 codings C1, C2 | 3.5 and 7.9; 3.1 and 8.2 | 3.48 and 7.85; 3.05 and 8.23 | reproduces |
| 5 NGCC alone | 4.6 (1.7 to 12.3); 12.7 (2.2 to 72.9) | 4.46 (1.66 to 11.95); 11.61 (1.97 to 68.38) | see below |
| 5 NIST 2017 alone | 7.4 and 17.6 | 6.83 (2.01 to 23.29); 15.38 (3.58 to 66.01) | see below |
| 5 strong core | 4.7 and 12.7 | 4.54 (2.04 to 10.11); 11.98 (4.52 to 31.77) | see below |
| 5 run core | 3.4 and 21.5 | 3.13 (0.94 to 10.40); 18.97 (5.24 to 68.65) | see below |

**Reference group changes silently in four subset figures.** The stated NGCC, NIST 2017, strong and run numbers
reproduce exactly (4.59/12.71, 7.42/17.62, 4.71/12.67, 3.41/21.51) only when families with zero events in that
subset (symmetric, hash) are folded into the reference. Against structured lattices alone they are the smaller
figures in the table. For run core breaks the code-based interval then includes 1 (0.94 to 10.40); it is 7 of 53
against 1 of 68.

**The ridge penalty is not small.** The main model converges without it, and it moves the estimates by 17% and
25%:

| pen | code-based | multivariate |
|---|---|---|
| 0 | 5.15 (2.51 to 10.59) | 13.56 (5.52 to 33.30) |
| 0.01 | 4.26 (2.23 to 8.14) | 10.21 (4.53 to 23.02) |
| 0.05 | 2.91 (1.71 to 4.97) | 5.66 (2.89 to 11.09) |
| 0.1 | 2.33 (1.45 to 3.75) | 3.96 (2.18 to 7.21) |

Unpenalised attacker-cluster bootstrap (296 of 300 fitted): 2.54 to 16.27 and 6.13 to 54.24. The penalty biases
toward 1, so it is conservative for the claim, but the headline numbers are neither the maximum-likelihood
estimate nor a principled shrinkage. Cluster-robust (sandwich) intervals at pen 0.01: 2.42 to 7.49 and 4.91 to
21.21.

### 2. The core/glue split (`out_relevel.txt`, `out_notes_*.txt`, `out_est_*.txt`, `out_sf.txt`)

I read the notes of all 52 structured-lattice severe rows, all 59 code-based and 41 multivariate core rows, the
18 and 8 glue rows of those two families, the 32 lattice and 40 other-family `estimate-drop` rows, and scanned
the lattice `structural-flaw` rows for anything that reads as a break. Single reader, not blind to family.

**The technique coding itself is not clearly biased by family.** Glue codes are applied the same way across
families (signature leakage, bound caps, CCA flaws). I found no lattice `structural-flaw` row that should have
been a severe core event. Share of core rows that are margin-type by a family-blind rule (estimate code, or known
loss under 10% of claimed bits and not run): code-based 17 of 59, structured lattice 3 of 15, multivariate 3 of
41.

**But the core label is not "mathematics broken".** Candidates whose only core rows are margin rows:

- code-based (9 of 31): `ngcc-bike-mlthre` (128 to 127.9), `ngcc-hare` (256 to 255.4), `ngcc-qube` (127.8),
  `ngcc-triq-kem` (127.5), `ngcc-sydo` (two fewer grinding bits, 160 to 158), `ngcc-bra` (128 to 116),
  `nist1-bike` (weak-key failure rate, 128 to 119.88), `nist1-classic-mceliece` (one set "falls slightly
  short"), `nist1-hqc` (failure-rate attack on one set, 256 to 246)
- structured lattice (3 of 10): `ngcc-compass-kem` (384 to 378.8), `ngcc-rudraksh2` (512 to 495.5), `ngcc-zen`
  (512 to 497.1), all unverified estimator outputs
- multivariate: none

The "strong core" check does not screen these out: its rule is "run, or below 128 bits", so 127.5 to 127.9
counts as strong (5 code-based rows).

Rows I would re-level by hand: PROV (row 80; each signature reveals an oil vector, which is leaky signing),
qTESLA heuristic sets (1056; parameters with no hardness justification), Gui (1073; generic collision bound,
2^135 against a 2^143 floor), SYDO (666; soundness arithmetic). Shuttle (635) is coded core with "mechanism not
stated"; I left it.

Recomputed (pen 0.01; unpenalised in brackets):

| definition | LS | code | MV | code-based | multivariate |
|---|---|---|---|---|---|
| R0 as coded | 10/68 | 31/53 | 21/28 | 4.26 [5.15] | 10.21 [13.56] |
| R1 margin rows out, 5% threshold | 7 | 24 | 21 | 3.70 (1.77 to 7.75) | 10.76 (4.50 to 25.75) |
| R1 10% | 7 | 22 | 21 | 3.49 (1.65 to 7.39) | 10.53 (4.38 to 25.32) |
| R1 20% | 5 | 20 | 19 | 4.07 (1.79 to 9.25) | 10.45 (4.08 to 26.78) |
| R2 = R1 10% + four manual re-levels | 6 | 22 | 19 | 3.86 (1.78 to 8.37) [5.13] | 11.19 (4.48 to 27.99) [16.57] |
| R3 = R2 + decryption-failure rows out | 5 | 20 | 19 | 4.00 (1.77 to 9.02) [5.69] | 12.62 (4.90 to 32.49) [20.14] |
| strong redefined: run, or below 128 and loss of 10% or more | 5 | 16 | 16 | 3.09 (1.32 to 7.21) | 10.02 (3.76 to 26.74) |
| run, or below 100 bits | 3 | 14 | 14 | 3.84 (1.47 to 10.01) | 13.27 (4.47 to 39.40) |
| R4 = R0 + below-target estimate-drops counted, all families | 19 | 32 | 21 | 2.32 (1.33 to 4.05) [2.47] | 5.16 (2.53 to 10.56) [5.81] |

So narrowing "core" to real breaks does not shrink the contrast; it removes margin findings from both sides.

**The severe/not-severe line is where the numbers are soft.** R4 counts 15 `estimate-drop` rows whose notes say
the set fell below its target: Kyber, Dilithium, Saber (MATZOV), NTRU, NTRU Prime, Round2, Round5, SMAUG, TiGER,
`ngcc-cs`; LESS, Classic McEliece; MAYO; Picnic, AIMer. Two matched pairs show the line is not applied
identically:

- NIST IR 8413 says Kyber-512, Dilithium and Saber fall slightly below target in the RAM model (row 814: 2^137.5
  against a 2^143 floor): coded `estimate-drop`, not severe. The same report says one Classic McEliece set
  "falls slightly short" (row 1017): coded `category-drop`, severe, core.
- Round5 (row 877: "some sets fall short", parameters updated): `estimate-drop`. Rainbow (row 1061: 3, 6 and 10
  bits short, parameters updated): `category-drop`, core.

The "weaker class when disputed" rule also demoted non-lattice rows (LESS, MAYO, McEliece 2020, Picnic), so I
cannot show a one-way bias. R4 is my lower bound, and it rests on my reading of 15 notes.

### 3. Composition and maturity (`out_sub2.txt`, `out_misc.txt`, `out_final.txt`)

| sub-family | n | core as coded | real (R2) | HR as coded |
|---|---|---|---|---|
| code: Goppa | 4 | 1 | 0 | 0.85 (0.11 to 6.41) |
| code: Hamming quasi-cyclic (MDPC, LDPC, HQC-type) | 10 | 7 | 4 | 4.65 (1.76 to 12.31) |
| code: rank metric | 15 | 10 | 9 | 5.08 (2.15 to 12.01) |
| code: other KEMs | 10 | 8 | 5 | 8.64 (3.34 to 22.36) |
| code: other signatures | 14 | 5 | 4 | 2.83 (0.91 to 8.81) |
| multivariate: UOV family | 12 | 8 | 7 | 5.02 (1.75 to 14.41) |
| multivariate: HFE and Rainbow | 6 | 5 | 4 | 13.40 (3.90 to 46.05) |
| multivariate: other | 10 | 8 | 8 | 16.88 (6.30 to 45.24) |

- Goppa: the single event is the Classic McEliece category relabel. Under R2 it is 0 of 4.
- Late-round or selected code-based candidates (BIKE, Classic McEliece, HQC): 3 of 3 "core-broken" as coded, 0
  of 3 under R2.
- Multivariate is not carried by one sub-type, but the "ten" is carried by non-UOV designs and by four KEMs
  (CFPKM, SRTPI, DME, Giophantus), all broken. Signatures only: multivariate 6.26 (2.02 to 19.47), code-based
  3.31 (0.95 to 11.55). UOV-family signatures against lattice signatures: 4.38 (1.26 to 15.23). Without the type
  covariate, multivariate is 6.92 (3.31 to 14.46).

**Maturity does not explain the lattice record, but it takes a third off multivariate.** Within structured
lattices novelty does nothing (8 of 57 against 2 of 11). Adjusted for novel assumption, blind `own`, prior
designer and no full-scheme theorem:

| model | code-based | multivariate |
|---|---|---|
| as coded + four maturity covariates | 3.99 (2.03 to 7.85) | 6.58 (2.83 to 15.30) |
| same, unpenalised | 4.75 (2.25 to 10.04) | 8.41 (3.32 to 21.31) |
| R2 + maturity | 3.46 (1.53 to 7.85) | 5.82 (2.26 to 14.97) |
| R4 + maturity (lowest I can defend) | 2.26 (1.26 to 4.05) | 3.57 (1.68 to 7.56) |
| not novel and not own, as coded (12/25 vs 8/53; 5/8) | 2.86 (1.19 to 6.89) | 8.42 (2.03 to 34.94) |
| not novel and not own, R2 (6/25 vs 5/53; 4/8) | 1.97 (0.61 to 6.32) | 14.69 (2.24 to 96.56) |

Covariates in the first row: novel 1.99 (1.18 to 3.36), own 1.59 (0.96 to 2.62), prior designer 0.53 (0.32 to
0.87), no theorem 2.24 (1.30 to 3.85). What is left of 4.3 and 10.2 in the strongest honest adjusted model is
about 4.0 and 6.6. For established-assumption code-based candidates and real breaks the interval includes 1.

### 4. Scrutiny and time (`out_time.txt`): the claim holds

- Lattices are not less watched. Events of any class per candidate-year under observation: structured lattice
  4.65, code-based 4.28, multivariate 2.50. Distinct first authors per candidate: 1.21, 1.23, 1.68. NGCC events
  per candidate in 78 days: 8.89, 8.19, 9.00.
- First 78 days: 3.52 (1.57 to 7.87) and 8.18 (2.83 to 23.62). First 365: 4.13 (2.04 to 8.34) and 9.90 (4.07 to
  24.05). After day 78 only: 5.21 (1.89 to 14.36) and 10.92 (3.28 to 36.38). Proportional-hazards test p = 0.30
  and 0.93.
- Censoring differs by family (stopped with no severe event: structured lattice 18 of 68, code-based 9 of 53,
  multivariate 2 of 28) but does not matter: keeping stopped candidates at risk to the end gives 4.11 (2.15 to
  7.86) and 10.12 (4.53 to 22.63); counting post-elimination breaks too gives 3.78 (2.00 to 7.12) and 9.36 (4.23
  to 20.69). 15 severe rows fall after observation; they add one lattice candidate (NTRUEncrypt).

### 5. Independence (`out_indep.txt`): the claim holds

First core events come from 8 attacker groups for 10 lattice candidates, 21 for 31 code-based, 18 for 21
multivariate. One NGCC tracker report is the source for 9 code-based first events.

- DUP/DERIV rows dropped: 3.90 (2.03 to 7.52), 9.93 (4.38 to 22.54)
- one broken candidate per family and attacker (8/66, 20/42, 16/23): 4.11 (1.93 to 8.75), 8.96 (3.60 to 22.31)
- all rows by Bardet, Xiong, Saarinen and Beullens removed: 4.19 (2.07 to 8.48), 9.85 (4.13 to 23.50)
- eleven design lineages collapsed to one unit each: 4.47 (2.23 to 8.96), 9.98 (4.31 to 23.11)

### 6. The design-level null (`out_glue.txt`, `out_misc.txt`): inconclusive, and coding-dependent

- Under S the intervals cannot exclude a halving or doubling for code-based (0.55 to 2.05), nor a fourfold lower
  rate for multivariate (0.25 to 1.29). They do exclude 4.3 and 10.2.
- Other codings: C1 code-based 1.58 (0.89 to 2.82); C2 1.72 (1.00 to 2.96); margin rows treated as glue (which
  is where CLAIM.md's own definition, "undersized parameters", puts them) 2.18 (1.27 to 3.75). Earlier three
  processes under C1: 2.79 (1.14 to 6.82), 13 of 32 against 9 of 33. Multivariate stays near 1 (1.02 to 1.05).
- Is the family difference specific to core? Ratio of the core to the glue hazard ratio, code-based: S 4.00
  (1.59 to 10.06); C1 2.20 (0.89 to 5.45); C2 1.78 (0.71 to 4.45); margin-as-glue 1.77 (0.69 to 4.54). So for
  code-based, "the difference is a difference in core breaks" holds only under S. For multivariate it holds
  under every coding (7.5 to 18, all intervals above 2).
- Signature against KEM is the large effect on glue findings: 5.07 (2.77 to 9.29). "Same rate in every family"
  hides that.
- Masking by an earlier core break is small: 1.21 (0.61 to 2.39) and 0.69 (0.28 to 1.74).

### 7. Replication (`out_halves.txt`)

- The halves are disjoint in candidates and nearly disjoint in attackers (3 shared author keys of 63 and 14).
- They do not replicate the same thing for code-based. Earlier first core events are mostly structural key
  recoveries (8) and rank decoding (4). NGCC's 12 are multi-instance decoding (7) and rank decoding (3); 9 of the
  12 lose under 10% of claimed bits and 7 lose two bits or fewer. Five candidates have nothing but a shortfall of
  at most two bits.
- NGCC with real breaks (R2): code-based 6 of 21 against 2 of 35, 3.92 (0.97 to 15.79), Fisher p = 0.042.
  Multivariate 3 of 6, 23.8 (2.75 to 205.9), p = 0.017. As coded, the multivariate share test is p = 0.077.
- Against my objection: dropping unverified NGCC rows removes four of the five lattice events and raises
  code-based to 12.84 (3.06 to 53.80).
- NGCC multivariate is 6 candidates and 3 events; the interval spans a factor of 35. It is compatible with the
  earlier figure, not a confirmation of it.
- "Three earlier processes" is NIST 2017. Alone: NIST additional signatures 1.27 (0.16 to 10.19) and 3.75 (0.67
  to 21.11), code-based 2 of 6 against lattice 1 of 4; KpqC 2.58 (0.43 to 15.37), one multivariate candidate.

### 8. The reading for someone choosing schemes

- Hazard ratio is not "times as likely". Shares are 0.15, 0.58, 0.75: risk ratios 4.0 and 5.1. Kaplan-Meier
  share with a core event at three years: 0.21, 0.72, 0.93. A multivariate candidate cannot be ten times as
  likely as 0.15.
- The schemes a reader can choose are the selected subset, and the family figure does not describe them:
  Goppa 0 of 4 real breaks; BIKE, Classic McEliece and HQC none; UOV-family signatures about 4 to 5 with an
  interval from 1.3 to 15, and the round-3 events there are category drops.

## (c) Statements in CLAIM.md that are false, unsupported or misleading

1. "an attack on the scheme's underlying mathematics" / "to have its mathematics broken". Misleading. The label
   covers parameter shortfalls down to 0.1 bit and failure-rate findings; 9 of 31 code-based candidates have
   only those. Correct to "a severe result aimed at the hardness problem or trapdoor, parameter shortfalls
   included".
2. "small ridge penalty 0.01". Misleading. It moves 5.15 to 4.26 and 13.56 to 10.21 and is not needed for
   convergence. Report the unpenalised figures beside it.
3. "For design-level severe findings there is no such difference" and "design-level flaws were found at about
   the same rate in every family". Unsupported. Inconclusive under S; under C1, C2 or margin-as-glue code-based
   is 1.6 to 2.2 with intervals touching or excluding 1.
4. "The difference between design families is a difference in breaks of the core mathematics." Supported for
   multivariate under every coding; for code-based only under S.
5. Claim 4, "mix it with findings that strike all families alike". Unsupported, for the reason in 3.
6. "NGCC alone gives 4.6 (1.7 to 12.3) and 12.7 (2.2 to 72.9); NIST 2017 alone 7.4 and 17.6 ... strong core
   breaks (4.7 and 12.7) ... actually run (3.4 and 21.5)", presented as against structured lattices. Inaccurate:
   the reference includes zero-event families. Against structured lattices: 4.46 and 11.61; 6.83 and 15.38; 4.54
   and 11.98; 3.13 (0.94 to 10.40) and 18.97.
7. "The pattern replicates in disjoint halves". Overstated for code-based: the NGCC half is mostly sub-10%
   shortfalls; with real breaks it is 3.92 (0.97 to 15.79). Multivariate in NGCC is 3 of 6.
8. "strong core breaks". The rule admits 127.5 to 127.9 bits as strong. With a 10% loss requirement: 3.09 (1.32
   to 7.21) and 10.02 (3.76 to 26.74).
9. "about four times ... about ten times as likely per unit time". Misleading as a summary: range 2.3 to 5.7 and
   5.2 to 20 across definitions; 4.0 and 6.6 after maturity adjustment; risk ratios 4.0 and 5.1.

### Wording I would require

> Over these four processes, a severe result aimed at a candidate's hardness problem or trapdoor, rather than at
> the construction around it, was recorded more often for code-based and multivariate candidates than for
> structured-lattice candidates: 31 of 53 and 21 of 28 against 10 of 68. The hazard ratios are 5.2 (95% 2.5 to
> 10.6) and 13.6 (5.5 to 33.3), or 4.3 and 10.2 with a ridge penalty of 0.01; across the event definitions we
> tried they range from about 2 to 6 and from about 5 to 20, and about 4 and 7 after adjusting for the novelty of
> the assumption and the designers' record. The direction did not change under any definition, time window,
> censoring rule or removal of attacker groups. This is an exploratory description, not a tested hypothesis.
>
> These events are not all breaks of the mathematics. They include parameter shortfalls: 9 of the 31 code-based
> candidates, among them BIKE, Classic McEliece and HQC, have only a margin or decryption-failure finding of
> under 10% of the claimed bits, and security-estimate reductions of the same size for lattice candidates were
> mostly recorded as not severe; counting those too gives 2.3 and 5.2. The family figures do not describe the
> schemes now selected: no Goppa-code candidate (0 of 4) had more than a margin finding, and for UOV-family
> signatures the ratio against lattice signatures is 4.4 (1.3 to 15.2).
>
> For design-level findings the data do not show a family difference of that size, but they do not show equal
> rates either: code-based 1.06 (0.55 to 2.05) under this coding and 1.6 to 2.2 under the others; multivariate
> 0.56 (0.25 to 1.29). The NGCC process alone agrees in direction (code-based 4.5, 1.7 to 12.0; multivariate 3 of
> 6 candidates), though most of its code-based events are shortfalls of a few bits.

## (d) What I could not check

- Primary sources. I read ledger notes and source identifiers only, not the papers, forum threads or NIST
  reports. The bit counts, dates and quoted NIST language are taken from the ledger.
- Recall of the ledger by family: whether lattice, code-based and multivariate events were found with equal
  completeness.
- My re-levelling is one reader, not blind to family, with thresholds I chose (I report 5%, 10% and 20%). The 15
  rows in R4 and the four manual re-levels are judgement calls. Rows with unknown bit counts stay core by
  default, which favours the claim.
- NGCC rows marked Lead or Probable are unverified; three of the five NGCC lattice core events are among them.
- The authors' script (not given). The subset figures match only under the reference-folding I inferred.
- The paper's "about 2.0 and 2.1"; I checked only this model's 2.4 and 2.7.
- The bootstrap was run for the main model only (300 replicates). Intervals for re-levelled and adjusted models
  are Wald.
- How lifelines scales the penalty internally; I measured its effect instead.
- The quality of the blind `own` coding and of the feature file's novelty flag; I used them as given (4
  candidates lack features and were treated as not novel).
