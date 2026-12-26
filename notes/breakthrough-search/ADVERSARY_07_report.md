# Adversarial review of CLAIM.md (proof statement and core breaks)

## (a) Verdict: WEAKENED

The headline number reproduces and I could not make the process-stratified association go away by recoding the
exposure, changing the outcome definition, cutting follow-up, or dropping families, processes, candidates or
attacker clusters. What does not survive is everything the claim builds on that number:

- the association is mostly design-family composition, and no family-adjusted estimate excludes 1 at the level the
  claim itself declared (99.29%);
- the "warning sign ... about three times the hazard" in the proposed use is the unadjusted figure and adds almost
  nothing to what family and assumption newness already give a selection body;
- claim 2 ("no such association" for design-level findings) is an inconclusive result worded as a null;
- one interval in claim 3 depends on an undisclosed coding choice, and one count in the exposure paragraph is wrong.

Exact re-wording is at the end of section (b).

## (b) Evidence

All numbers below are mine, computed from the package with `code/second_strike.py: load()` and `cluster_of()`,
`lifelines` Cox models, Efron ties. HR = hazard ratio for `full` against not full unless stated; intervals are Wald
95% unless stated. Scripts and raw outputs: `s01`-`s12*.py`, `out02`-`out12.txt` in this directory.

### 1. Reproduction (out02, out03)

| statement in CLAIM.md | claimed | recomputed |
|---|---|---|
| claim 1 | 0.35 (0.21-0.57); events 56/166 and 29/49 | 0.35 (0.21-0.57); 56/166 and 29/49 |
| claim 1, cluster bootstrap | 95% 0.20-0.57; 99.29% 0.16-0.74 (2,000) | 95% 0.20-0.63; 99.29% 0.18-0.71 (500 replicates, 165 clusters, 0 failed) |
| claim 1, Wald at 99.29% | not given | 0.18-0.69 |
| claim 2, glue | 1.17 (boot 0.55-2.38) | 1.17 (Wald 0.63-2.18; boot 0.53-2.28) |
| claim 3, earlier processes | 0.39 (0.23-0.67) | 0.39 (0.23-0.67) |
| claim 3, NGCC alone | 0.23 (0.08-0.64) | 0.23 (0.08-0.64) |
| claim 3, each coder | 0.38 and 0.33 | 0.38 (0.24-0.62) and 0.33 (0.20-0.54) |
| claim 3, lattice left out | 0.44 (0.26-0.73) | 0.44 (0.26-0.73) |
| claim 3, standard / own assumption | 0.26 (0.15-0.46) / 0.55 (0.31-0.97) | reproduces only if the 13 `disputed` assumption codes are counted as `own` (see 2c) |
| claim 4, family covariate | 0.58 (0.34-0.98) | 0.58 (0.34-0.99) with eight family-group dummies |
| claim 4, family strata | 0.77 (0.46-1.28) | 0.77 (0.46-1.28) |

The bootstrap differences are within what 500 replicates allow. Nothing in claims 1 to 4 fails to reproduce.

### 2. The exposure

**(a) Quotes.** 386 of the 430 coder quotes are found verbatim in the specification texts (normalised matching,
out08). The 44 not found are almost all displayed formulas that text extraction breaks. I found no fabricated quote.

**(b) Outcome knowledge.** No coder note mentions an attack, a break or an elimination for security reasons (regex
search, out05). Two weaker leaks: notes on `ngcc-tins` call it a "withdrawn candidate", and for merged schemes
(`nist1-ntru`, `nist1-rollo`, `nist1-round5`, `nist1-ledacrypt`, `kpqc-smaug-t`) the coders knew they were reading a
round-2 document, i.e. that the scheme advanced. The six adjudications do not lean toward the claim: three of the
four adjudicated candidates that had a core event were put in `full` (Gui, RVB, Polar-KEM), one in `component`
(LoongKEM).

**(c) Counts.** The two coders disagree on `theorem` for seven candidates, not six. `nist1-luov` is `component` for
coder A and `none` for coder B, was not adjudicated, and is marked "both passes agree" in `final.csv`. The figure
209 and kappa 0.92 are right for full against not full (binary kappa 0.923; three-level 0.915), so claim 1 is not
affected, but "component 35, none 14" rests on an unadjudicated choice. On `assumption` the coders disagree on 14
candidates (kappa 0.85); `final.csv` leaves 13 as `disputed`, eight of them among `full`. CLAIM.md does not mention
this, and the own-assumption interval depends on it:

| handling of `disputed` | full, standard | full, own |
|---|---|---|
| disputed counted as own (the claimed numbers) | 0.26 (0.15-0.46) | 0.55 (0.31-0.97) |
| disputed counted as standard | 0.26 (0.15-0.45) | 0.61 (0.34-1.08) |
| coder A's assumption codes | 0.27 (0.15-0.46) | 0.58 (0.32-1.03) |
| coder B's assumption codes | 0.25 (0.14-0.44) | 0.59 (0.34-1.05) |
| `assumption_novel` in scheme_features.csv | 0.26 (0.15-0.45) | 0.66 (0.37-1.18) |

Only the claimed variant excludes 1. At 99.29% it is 0.25-1.21. The ordering (standard stronger than own) is
supported: among `full` candidates, own against standard is 2.44 (1.39-4.28).

**(d) My own reading.** I checked 47 specifications against the codebook: 36 of the 49 coded not full (all 14 `none`,
22 `component`) and 11 `full` codes that the coders flagged as close or low confidence. This was a reading of the
passages the coders cite plus keyword hits for theorem and security-notion terms in the same document, not a
cover-to-cover reading (v1-v5.txt).

- All 14 `none` codes hold. Several are the authors' own disclaimer ("We do not have a security proof for VOX", "No
  provable security" for SNOVA, "No formal security proof" for SOLMAE).
- The `full` / `component` line is not applied evenly to bare assertions. The third reader ruled `nist1-rvb` `full`
  on one unsupported sentence ("is IND CCA2 secure because the masking is pure pseudorandom"), reasoning that
  rejecting it "would judge proof quality". Both coders had coded comparable sentences `component`:
  `nist1-compact-lwe` ("Our scheme can achieve IND-CCA2 security"), `nist1-ledakem` ("provides a KEM with ...
  IND-CPA, under the random oracle model"), `kpqc-layered-rollo-i` ("thus, the proposed KEM is also IND-CPA"),
  `addsig-hppc` ("Obtaining such signature is as hard as solving the underlying MQ problem"), `addsig-3wise`,
  `kpqc-mq-sign` ("The existential unforgeability of our scheme follows the security proof of the modified UOV").
  Two more `component` codes meet the codebook's proof-by-citation case as well as `nist1-ntruencrypt`,
  `nist1-ntru-hrss-kem` and `nist1-lac` do: `nist1-hila5` (IND-CCA asserted, "See Section 5 of [Pei14] for ... the
  formal security argument") and `ngcc-triq-kem` ("The IND-CCA2 security follows from the FO reduction, given the
  IND-CPA security of TriQ-PKE").
- Codes I would change: three firmly (`nist1-rvb` to component; `nist1-hila5` and `ngcc-triq-kem` to full), a fourth
  arguably (`kpqc-layered-rollo-i` to full). If instead the third reader's RVB rule is applied to every bare
  assertion, eight `component` codes become `full`.

Result under each recoding (out12, out07):

| coding | events full / not | process strata | process strata + family dummies | family strata |
|---|---|---|---|---|
| final.csv | 56 / 29 | 0.35 (0.21-0.57) | 0.58 (0.34-0.99) | 0.77 (0.46-1.28) |
| my three changes | 56 / 29 | 0.32 (0.19-0.53) | 0.54 (0.31-0.93) | 0.77 (0.45-1.29) |
| my four changes | 57 / 28 | 0.33 (0.20-0.55) | 0.55 (0.32-0.96) | 0.78 (0.46-1.34) |
| RVB rule applied uniformly (8 to full) | 62 / 23 | 0.43 (0.25-0.72) | 0.74 (0.41-1.31) | 0.95 (0.54-1.67) |
| strict: RVB, Gui, Rainbow, RLCE, Guess Again to not full | 51 / 34 | 0.27 (0.17-0.44) | 0.46 (0.27-0.78) | 0.68 (0.41-1.13) |
| all 17 near-full `component` to full | 64 / 21 | 0.30 (0.17-0.52) | n/a | 0.60 (0.33-1.09) |
| `none` against the rest | 76 / 9 | 0.35 (0.17-0.74) | n/a | 0.52 (0.24-1.13) |

The process-stratified association survives every recoding (0.27 to 0.43). The family-adjusted one does not survive
the uniform RVB rule.

**(e) What `full` measures.** It is a property of the document's wording. `full` includes Guess Again ("Proposition 3.
Our encryption scheme is IND-CCA2 secure", unconditional), RVB, SRTPI, pqsigRM and HiMQ-3, while Falcon, Classic
McEliece ("Expected Theorem 1"), UOV and GeMSS are `component` because their authors said what was not yet proved.
`scheme_features.csv` codes `has_security_proof = no` for nine `full` candidates, eight of which had a core event.
I did not use that column as an alternative exposure: it calls labelled theorems "no proof" for broken schemes, so
it looks coded with hindsight.

### 3. Who carries the effect (out09, out11)

- Full against component, `none` dropped: 0.39 (0.22-0.67). Full against `none`: 0.28 (0.13-0.61). Three-level,
  process strata: component against full 2.63 (1.52-4.56), none against full 3.59 (1.66-7.76).
- **Within family strata: component against full 1.14 (0.65-2.01); none against full 2.02 (0.91-4.49).** Once family
  is held fixed, a component-only specification is indistinguishable from a full one; the residual sits in the 14
  `none` candidates (9 core events).
- Leave one family group out: 0.30 to 0.40, every interval below 1. Leave one process out: 0.22 (without NIST-PQC)
  to 0.44 (without NIST-ADDSIG). Leave one candidate out: 0.33 to 0.365. Dropping the 1, 2, 3, 5 largest attacker
  clusters: 0.35 to 0.38.
- Processes alone: NGCC 0.23 (0.08-0.64); KpqC 0.22 (0.04-1.20); NIST-ADDSIG 0.21 (0.08-0.52, lightly penalised fit because the unpenalised one did not converge; 11 of 14
  not-full candidates broken); **NIST-PQC 0.68 (0.31-1.48)**. The largest and longest-followed process shows no clear
  association by itself. Interaction NIST-PQC against the rest 2.65 (1.01-7.01), a post hoc contrast; the 3-df
  heterogeneity test is p = 0.24.
- KEMs 0.29 (0.14-0.61); signatures 0.40 (0.21-0.79). With family strata: 0.65 (0.31-1.36) and 0.81 (0.38-1.71).
- Within family group: code 0.52 (0.21-1.31); multivariate 0.56 (0.18-1.80); other 0.77 (0.14-4.29); unstructured
  lattice 0.16 (0.02-1.14). **Structured lattice, the largest group: 0 core events among 6 not full, 10 among 62
  full.** Symmetric has no not-full candidate.

### 4. Confounding (out10, out11, out12)

Not-full candidates sit in the high-hazard families. Crude core-event share by group: multivariate 21/28, other
9/13, code 31/53, against structured lattice 10/68 and symmetric 4/17. Not full: 12 of 28 multivariate and 9 of 13
other, against 6 of 68 structured lattice and 0 of 17 symmetric.

| adjustment | HR for `full` | 95% | 99.29% |
|---|---|---|---|
| process strata (the claim) | 0.35 | 0.21-0.57 | 0.18-0.69 |
| + assumption novelty (features file) | 0.40 | 0.24-0.65 | |
| + log pages, log authors, prior designer, industry | 0.46 | 0.27-0.78 | |
| + family-group dummies | 0.58 | 0.34-0.99 | 0.28-1.21 |
| + family dummies + novelty + team | 0.57 | 0.33-0.99 | |
| family-group strata | 0.77 | 0.46-1.28 | 0.38-1.55 |
| family strata + novelty + team | 0.82 | 0.48-1.39 | |
| process x family-group strata | 0.60 | 0.33-1.07 | 0.27-1.34 |
| process x family strata + novelty + team | 0.67 | 0.35-1.26 | |
| family x structure strata (21 levels, finest available) | 0.53 | 0.29-0.96 | |
| process x (family x structure) strata | 0.42 | 0.20-0.88 | 0.15-1.16 |

Reading this honestly: the point estimate stays below 1 under every adjustment (0.42 to 0.82), so the association
does not vanish. But it loses half to three quarters of its size on the log scale, its 95% interval includes 1 in most family
specifications, and **no family-adjusted estimate excludes 1 at 99.29%**, the level the claim set for itself. The
one adjusted interval CLAIM.md quotes as excluding 1 (0.34-0.98) has p = 0.047 and moves to 0.69 (0.39-1.23) when
parameter re-estimates and shortfalls of 10 bits or less are removed from the outcome.

For harder outcomes the family-stratified association is gone:

| outcome | process strata | family strata |
|---|---|---|
| first core event (claim) | 0.35 (0.21-0.57) | 0.77 (0.46-1.28) |
| strong core events (practical, or below 128 bits) | 0.42 (0.24-0.75) | 0.91 (0.49-1.68) |
| practical core breaks only | 0.39 (0.19-0.80) | 0.93 (0.42-2.07) |
| any severe event | 0.62 (0.41-0.95) | 0.99 (0.64-1.55) |

Assumption newness is the stronger marker and survives family: `assumption_novel` 2.85 (1.82-4.48) with process
strata, 2.69 (1.61-4.50) with family dummies, 3.05 (1.70-5.49) with process x family strata. Specification length
also predicts (log pages 0.43, 0.24-0.78).

Is claim 4 an adequate statement of limits? It discloses the two key numbers, which is to its credit. It is
soft-pedalled in four ways: it gives 95% intervals for the adjusted estimates while the headline is held to 99.29%;
it does not say that component and full are indistinguishable within family; it does not mention assumption
newness; and the proposed use then recommends the flag with the unadjusted "three times" as if the limit had not
been stated. "With lattice candidates left out (0.44)" in claim 3 reads as a family robustness check and is not
one: the confounding runs through multivariate, other and code, not through lattice against the rest.

### 5. The outcome (out09, out11, out12)

- Core/glue split. Core under coding C1: 0.28 (0.16-0.49); C2: 0.26 (0.15-0.47); S: 0.35. The split is not doing
  the work for claim 1.
- It is doing the work for claim 2. Glue under S: 1.17 (0.63-2.18). **Glue under C1: 0.74 (0.45-1.24); under C2:
  0.77 (0.47-1.27); strong glue events: 0.55 (0.27-1.11).** The sign of the design-level estimate depends on where
  `structural-key-recovery` and `trivial-trapdoor` are put. The bootstrap interval 0.55-2.38 does not meet the
  equivalence band the same code base uses for "no association of practical size" (95% interval inside 0.5 to 2.0,
  `second_strike.py: verdict()`). The data are inconclusive on glue, not null.
- The contrast between the two levels is supported: ratio of core HR to glue HR 0.30 (0.14-0.64) under S, 0.37
  (0.18-0.78) under C1, 0.34 (0.16-0.72) under C2 (stacked cause-specific model, candidate-clustered errors).
- Other outcome definitions, process strata: human-found core events 0.38 (0.23-0.64); excluding
  `parameter-estimate-refinement` 0.38 (0.23-0.63); excluding duplicates 0.33 (0.20-0.54); category drops only 0.49
  (0.24-1.00).
- Events a reduction could not bear on. Every core event attacks the hardness assumption or its parameters, which
  is the hypothesis of a security theorem, not its conclusion. The only core technique a full-scheme statement
  touches is `decryption-failure-reaction` (1 first core event among not full, 4 among full). Of the 29 first core
  events among not-full candidates, 8 hit an assumption the coders call standard (a full statement would rest on
  the same assumption), and 5 are parameter pricing: FlexTree and Classic McEliece (`parameter-estimate-refinement`),
  QCTM (127.7 bits against 128), TriQ-KEM (127.5 against 128), TRINE (506.5 against 512). Among the 56 first core
  events of `full` candidates 14 are of that kind. Removing them leaves 0.38 (0.23-0.65). So the exposure cannot be
  acting through the proof; it marks something else about the submission. CLAIM.md's disclaimer of causation is
  correct and should be stronger.

### 6. Time and censoring (out09, out10)

- Follow-up cut at 30, 78, 180, 365, 730 days: 0.29, 0.25, 0.30, 0.35, 0.37, all intervals below 1 (family strata:
  0.67, 0.59, 0.65, 0.76, 0.78, all intervals include 1).
- The association is concentrated early. Before day 78: 0.27 (0.14-0.51); after: 0.50 (0.23-1.07). Among candidates
  still event-free at day 78 (NGCC excluded): 0.57 (0.26-1.25). Six core events are at day 1 or earlier: 4 of 49 not
  full, 2 of 166 full.
- Not-full candidates leave observation sooner (hazard of elimination, withdrawal or merger for `full`: 0.55,
  0.30-1.01; 34 of 41 non-NGCC not-full candidates never passed round 1, against 49 of 90 full). That shortens the
  time in which a not-full candidate can be broken, so it works against the claim, not for it.
- Attention: `full` candidates have more ledger events of all kinds (mean 5.9 against 3.7). I see no sign that
  not-full candidates were watched more closely. Whether they were attacked first because they looked weak cannot
  be tested with these data.

### 7. Multiplicity and forking paths

- 1 - 0.05/7 = 0.99286, so 99.29% is the right Bonferroni level for a seventh test. Claim 1 has p about 3e-5 and
  would pass a correction for more than a thousand tests. Multiplicity is not its weak point.
- Only claim 1 and four of the claim 3 items pass at 99.29% (earlier processes 0.18-0.82; NGCC alone 0.05-0.94; no
  lattice 0.22-0.88; full-standard 0.12-0.56). Full-own (0.25-1.21), both family adjustments in claim 4, and claim
  2 do not. CLAIM.md reports these at 95% without saying so.
- The choice that matters is the stratum. The declared test stratifies by process only. The same code base adds
  family group as a secondary in its other questions (`GROUPS` in `second_strike.py`), and family is known at
  submission. With family in the model the result at the declared level is inconclusive.
- Cluster definition. Attacker clusters are defined from the outcome (group of the first severe event; event-free
  candidates are singletons). Design-side clusters do not change the interval: robust errors clustered by family
  group 0.23-0.53, by family x structure 0.23-0.53, by process 0.18-0.70.

### 8. The proposed use (out11)

Flag = specification not coded `full` (49 of 215 flagged).

| target | sensitivity | specificity | PPV | risk when not flagged | base rate |
|---|---|---|---|---|---|
| core event ever (unequal follow-up) | 29/85 = 0.34 | 110/130 = 0.85 | 0.59 | 0.34 | 0.40 |
| core event within 78 days | 19/50 = 0.38 | 135/165 = 0.82 | 0.39 | 0.19 | 0.23 |
| core event within 365 days, NGCC excluded | 20/47 = 0.43 | 63/84 = 0.75 | 0.49 | 0.30 | 0.36 |

The flag misses about two thirds of core-broken candidates. A rule that needs no reading at all, "family is
multivariate, other or braid" (42 flagged), has sensitivity 0.36, specificity 0.92, PPV 0.74. Inside those families
the flag separates nothing: core risk 17/22 = 0.77 not full against 14/20 = 0.70 full. Outside them: 12/27 = 0.44
against 42/146 = 0.29.

Added discrimination (process-stratified Cox, concordance):

| base model | C without flag | C with flag | LR test for the flag |
|---|---|---|---|
| type only | 0.542 | 0.596 | p = 0.0001 |
| type + family group | 0.734 | 0.739 | p = 0.051 |
| type + family + assumption novelty | 0.762 | 0.769 | p = 0.047 |
| type + family + novelty + team features | 0.786 | 0.785 | p = 0.050 |

A selection body that knows the family and whether the assumption is new gains about 0.005 in concordance from the
flag. "About three times the hazard" is the figure for a body that knows neither.

### Required re-wording

Claim 1, keep, and add the 99.29% Wald interval (0.18-0.69).

Claim 2, replace with: "For design-level findings the data are inconclusive: hazard ratio 1.17 (bootstrap 95% 0.55
to 2.38) under coding S and 0.74 (0.45 to 1.24) under coding C1. The association with core events is stronger than
with design-level events under every coding (ratio of hazard ratios 0.30, 0.14 to 0.64 under S)."

Claim 3, replace the last sentence with: "It is stronger when the statement rests on an assumption studied before
the submission (0.26, 0.15 to 0.46) than on one the submission introduces (0.55 to 0.66 depending on how 13 disputed
assumption codes are resolved; the interval includes 1 in four of five resolutions)." Add: "In NIST-PQC alone the
ratio is 0.68 (0.31 to 1.48)." Drop "with lattice candidates left out" as evidence about family, or move it next to
the family adjustment.

Claim 4, replace with: "Most of the association is design-family composition. With family group as a covariate the
ratio is 0.58 (95% 0.34 to 0.99; 99.29% 0.28 to 1.21); stratified by family it is 0.77 (0.46 to 1.28); for strong
or practical core breaks stratified by family it is 0.91 and 0.93. No family-adjusted estimate excludes 1 at the
pre-declared level. Within family, specifications with component statements only are indistinguishable from those
with a full statement (1.14, 0.65 to 2.01); the remaining signal is in the 14 specifications with no reduction-style
statement (2.02, 0.91 to 4.49). Whether the assumption is new is a stronger marker and survives family adjustment
(2.69, 1.61 to 4.50). The exposure cannot act through the proof, since core events attack the assumption a proof
takes as given."

Exposure paragraph: "they agree on full against not full for 209 (kappa 0.92); they disagree on the three-level code
for seven, of which six were settled by a third reader and one (LUOV, component against none) was not; assumption
codes are disputed for 13."

Proposed use, replace with: "Within a process, a specification without a full-scheme security statement marks a
group with about three times the core-break hazard, but the marker is largely a restatement of design family: it
adds about 0.005 to concordance once family and assumption newness are known, catches about a third of core-broken
candidates, and is not shown to be informative within a family. It should not be used as a separate warning sign on
this evidence. Design-level flaws were as common among candidates with a full statement (55 of 166) as without
(13 of 49)."

## (c) Statements in CLAIM.md that are false, unsupported or misleading

1. "they agree on 209 ... the six disagreements were settled by a blind third reader". False as worded for the
   coded variable. Seven `theorem` disagreements; `nist1-luov` unadjudicated and labelled "both passes agree".
   Correct for the binary only.
2. "(full 166, component 35, none 14)". Component 35 / none 14 depends on the unadjudicated LUOV row (34 / 15 under
   coder B).
3. "There is no such association for design-level findings: hazard ratio 1.17 (bootstrap 95% 0.55 to 2.38)."
   Unsupported. The interval admits a halving or a doubling, fails the authors' own equivalence band, and the point
   estimate is 0.74 under coding C1, 0.77 under C2, 0.55 for strong glue events.
4. "than on one the submission introduces (0.55, 0.31 to 0.97)". Misleading. Depends on counting 13 `disputed`
   assumption codes as `own`; 0.61 (0.34-1.08) the other way; 0.25-1.21 at 99.29%. The existence of `disputed`
   codes is not disclosed.
5. "level 99.29% because this was the seventh question tested", set beside claims 2 to 4 reported at 95%. Misleading
   by omission. Full-own, both family adjustments and the glue result do not meet 99.29%.
6. "with lattice candidates left out (0.44, 0.26 to 0.73)". Correct number, misleading as placed: it does not
   address the family confounding, which runs through multivariate, other and code.
7. "with design-family group added as a covariate the ratio is 0.58 (0.34 to 0.98)". The number is right to rounding
   (I get 0.34-0.99 with eight group dummies, 0.57, 0.34-0.98 with seven family dummies). Misleading as a limit: at 99.29% it is 0.28-1.21 and it is 0.74
   (0.41-1.31) if the third reader's bare-assertion rule is applied uniformly.
8. "a reliably codable warning sign ... (about three times the hazard)". Misleading. "Reliably codable" holds for
   `none` (14 of 14 confirmed) but the full/component line is applied unevenly to bare assertions (RVB against
   Compact-LWE, LEDAkem, Layered ROLLO-I, HPPC, 3WISE, MQ-Sign). "Three times" is unadjusted for family; adjusted it
   is 1.3 to 1.7 times with intervals that include 1 at the declared level, and within family the component group
   is at 1.14.
9. "a stated reduction is not a sign that design-level flaws are absent". True as a count (55 of 166 `full`
   candidates had a glue event) but presented as following from claim 2, which is inconclusive.

Not false: claim 1 and its intervals; the per-coder, earlier-process and NGCC numbers; the family-stratified 0.77;
the disclaimer of causation.

## (d) What I could not check

- The pre-registration. The package does not contain the document that fixed the test, the stratum or the count of
  seven questions, so "fixed in advance" and the multiplicity level are taken on trust.
- Blindness of the coders. The notes contain no attack knowledge, but a reader who knows the field knows what
  happened to SIKE, Rainbow or Falcon whatever the protocol says, and `final.csv` speaks of "passes", not readers.
- The ledger itself: event dates, classes, bit levels, technique codes and attacker groups in `attacks.csv` and
  `attack_techniques.csv` were used as given. I did not check any event against its source.
- Full specifications. My reading covered the cited passages and keyword hits for 47 candidates, not whole
  documents, and none of the 13 remaining not-full candidates or the roughly 150 uncontested `full` codes.
- The 2,000-replicate bootstrap (I was limited to 500) and therefore the third decimal of the 99.29% limits.
- How `scheme_features.csv` was produced. Its `has_security_proof` column gives 0.36 (0.20-0.66) with family strata
  for yes or partial against no, stronger than the blind coding, but it appears coded with hindsight and I set it
  aside. If it was in fact coded blind, that result would count in the claim's favour and should be examined.
- Whether not-full candidates were attacked sooner because they looked weak.
