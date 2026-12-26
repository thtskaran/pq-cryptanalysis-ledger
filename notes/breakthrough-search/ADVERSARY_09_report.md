# Adversarial review of the "known technique" claim (adversary 9)

## (a) Verdict: BROKEN

Broken as worded, in three places. What is left standing is stated in the last section.

1. **"So: most."** The numbers reproduce exactly, but the pre-registered criterion (99.44% lower limit above 0.5) is
   passed by 0.025 and does not survive (i) my re-coding of four lines (89 of 132; lower limit 0.49), (ii) leaving out
   candidates whose first event is only a length cap or a parameter shortfall (70 of 109; 0.46), (iii) first events
   that were run or that cut security below 128 bits (48 of 77; 0.42), (iv) first events aimed at the hardness
   problem (45 of 72; 0.42). Leaving out the single largest attacker cluster puts the limit at 0.50 to 0.505.
2. **Claim 4 and "the results that needed something new arrived months later."** The 12 against 144 days is mostly
   which process a candidate is in and what kind of document reported the result. Inside NGCC the order is reversed
   (9 known, 6.5 not). Inside one document type the gap vanishes or reverses.
3. **"A check ... would have removed about seven in ten first severe results."** Not supported by the data: 47 of
   the 93 candidates have a later severe row, 30 of them from a different attacker group with a different technique,
   and none of those later rows is coded.

The break of point 1 by re-coding rests on four judgement calls of mine and fails the threshold by 0.005 to 0.009;
any three of the four leave the limit at 0.495 to 0.505. I therefore put more weight on the fragility than on my own
codes: the verdict "most" changes with three to five codes out of 93, and the coders themselves recorded hesitation
(or wrote that the line could equally be read the other way) on 27 of the 102 known lines (26 candidates).

All scripts and outputs are in this folder (`repro.py`, `sens.py`, `later.py`, `indep.py`, `quotes.py`,
`discovery.py`, `sample.py`, `final.py`, `seeds.py`; tables `rows.csv`, `cand.csv`, `discovery.csv`, `quotes.csv`,
`sample32.csv`, `set2a.csv`; side-by-side coder dumps `dumpc_*.md`; source extracts `ctx_*.txt`).

## (b) Evidence

### 1. Reproduction (everything reproduces)

| quantity | claimed | recomputed |
|---|---|---|
| units / candidates | 145 / 132 | 145 / 132; identical to the loader's first-day severe rows |
| final codes | | known-pitfall 52, known-applied 50, new 42, unclear 1 |
| known candidates | 93 of 132 (0.70) | 93 of 132 (0.7045) |
| cluster bootstrap, 95% | 0.58 to 0.80 | 0.583 to 0.796 (82 clusters, 20,000 replicates, percentile) |
| cluster bootstrap, 99.44% | 0.52 to 0.83 | 0.525 to 0.828 (lower limit 0.523 to 0.528 over six seeds at 100,000) |
| coder agreement, kappa | 128 of 132, 0.93 | 128 of 132, 0.926 (each coder alone: 94 of 132) |
| NGCC / earlier three | 46 of 54 / 47 of 78 (0.48 to 0.72) | same; earlier three 99.44% 0.43 to 0.76 |
| NIST 2017 / add. sig. / KpqC | 22 of 39 / 16 of 26 / 9 of 13 | same |
| within 78 days | 70 of 86 (0.69 to 0.89) | 70 of 86 (0.685 to 0.892) |
| design level / hardness | 48 of 60 / 45 of 72 | same |
| structured lattice / code / multivariate | 26 of 31 / 27 of 40 / 13 of 24 | same |
| median days, known / not | 12 / 144 | 12 / 144 |

`final.csv` equals coder A on the 141 agreed lines and the third reading on the other four. No arithmetic error found.

### 2. The coding

**Quote check (could not break).** I searched every quoted fragment in both coders' evidence fields in the documents
they saved: 262 of 301 (coder A) and 276 of 297 (coder B) fragments are found verbatim; the misses are formatting
(mathematics, apostrophes, line breaks). I found no invented quotation.

**(b) Random sample (could not break).** 32 lines drawn at random (seed 20261227, eight per chunk) from the 112 lines
outside the flagged set below, re-read in the source (tracker finding, forum message, official comment or abstract;
`ctx_sample32.txt`): I agree with the final code on 32 of 32 (20 known, 11 new, 1 unclear). The routine lines are
sound. Two data notes from the sample: `kpqc-gcksign` 138 is dated 2023-12-02 (the TU/e report, which neither coder
could open) while the result both coders actually coded is the kpqc-bulletin post of 2022-12-26, day 25, not day
366; and `ngcc-loom` is coded `new` under rule 3 although its signer is byte-identical to Shuttle's, which is coded
known for the same flaw.

**(a) Flagged lines.** 33 known lines (32 candidates, `set2a.csv`) where a coder records hesitation, names the prior
work "from my own knowledge", or records that the source cites nothing. My decision on each, from the source:

Lines I would re-code (four candidates, all from known to not known):

| line | final | mine | why |
|---|---|---|---|
| `ngcc-rhyme` 614 | known-pitfall | new | Tracker sign-22-4 rates discovery **Hard**. The flaw is an error in the specification's own proof (a closed form presented in Appendix A as an upper bound on the rejection envelope is not one), and the attack exists only for one completion of an enumeration order the specification leaves open; the tracker says the submitted signers are excluded. Feussner's manuscript lists finding the envelope error, the order-dependent sampler and the regression as its contributions, and reports a novelty check that found no earlier report. The pitfall code rests on the kind of error only; rules 2 and 5. Both coders hesitated. |
| `addsig-snova` 87 | known-applied | new | The SNOVA team's official comment of 19 January 2024 attributes to the Ikematsu-Akiyama preprint the observation that SNOVA has a (q, lv, lo) UOV structure for key recovery, and re-does its security analysis because of it. Seeing that structure is the preprint's contribution (rule 2: "If recognising the structure is the source's contribution, code new"). Both coders hesitated; coder B low confidence; neither opened the preprint. |
| `nist1-classic-mceliece` 1017 | known-applied | new | IR 8413 sec. 4.2.2 rests the shortfall on the concrete analyses of its reference [135], the 2021 Syndrome Decoding Estimator, whose abstract says that earlier estimates left out the latest algorithmic improvements and that it derives practical variants of the ISD algorithms itself. That is work published after release (rule 3). Coder B wrote: "If it rests on the 2018+ variants, rule 3 would give new", then decided from own knowledge that it does not, which rule 1 does not allow. |
| `kpqc-redog` 121 | known-applied | unclear | Neither coder read the method: PDF refused, the Hamming-metric account comes from "a search-result excerpt", coder A: "Close to unclear". The codebook defines `unclear` as exactly this. The authors' own bulletin post (dFzY_KLX58w) says the full version's estimates rest on [BBB+23], July 2023, after the KpqC release. Probably known in substance, but not established by the coding. |

Lines I leave as coded but regard as doubtful under rule 5 (13 candidates): `ngcc-shuttle` 633/634 and
`ngcc-morning-atlas` 489 (see (d)); `ngcc-sigurd` 641; `ngcc-flextree` 374 (coder A low confidence, tracker cites
no prior work); `ngcc-uvw-kem` 731 (its last stage follows a forum post of 24 September 2026, after release); `kpqc-ntru-plus` 115
(the paper's title calls the attack novel, coder B low); `addsig-mqom` 1103 (the abstract presents it as the first
attack of its kind on MQOM v2, a design later than the release date used, coder B low); `nist1-himq3` 1072 (the
comment gives as its main observation that there are more equivalent keys than the submission's lemma lists);
`nist1-edon-k` 935 (coder B: "seeing the hidden LRPC structure is the key step"); `nist1-rlce-kem` 944 (the paper's
introduction says RLCE was thought able to resist the earlier distinguisher attacks); `addsig-dme-sign` 23; `addsig-vox` 103; `nist1-hk17` 961 (third reading; the source cites
nothing; I agree with it in substance).

Lines in the flagged set that I confirm as known: `ngcc-uvw-sig` 739 (the 2023 pqsigRM result and Wave are direct
precedents), `kpqc-paloma`, `kpqc-peregrine`, `addsig-kaz-sign` 58, `ngcc-afs-kex`, `ngcc-bag-piglet`,
`ngcc-cheetahkem`, `ngcc-loongkem`, `ngcc-cretake`, `ngcc-mamba-nike`, `ngcc-trine`, `nist1-giophantus`,
`nist1-hila5`, `nist1-lac`, `nist1-srtpi`.

In the other direction I would change nothing under the codebook as written: every `new` line with a possible known
reading is protected by rule 3 or rule 5. In substance, three `new` lines are rule-3 artefacts (`ngcc-loom`,
`addsig-meds`, `addsig-prov`).

**(c) Dates of the prior work.** About 35 named works checked against the saved pages or my own knowledge; all are
dated before the release date used. `ePrint 2026/517` (May, Sá Diogo), which carries six NGCC candidates, was
received 2026-03-13 and revised 2026-06-12 (saved page). Exceptions and caveats: the two lines above (2021
estimator; [BBB+23]); `addsig-vox` cites the authors' own IWSEC 2023 paper for one step (traced in the thread to
2021 work); `ngcc-uvw-kem` relies on a forum post of 24 September 2026. One thing the release-date rule hides: all
84 NGCC candidates have submission date 2026-06-30 and public release 2026-09-20, so "published at release"
includes 82 days of literature no submitter had (for example the Shuttle designers' own ePrint 2026/1991, received
2026-09-12, named as prior work by coder A).

**(d) `known-pitfall` stretched.** On 12 lines (11 candidates: rhyme, shuttle x2, morning-atlas, sigurd, uvw-sig,
bag-piglet, flextree 374, dme-sign, mqom, ntru-plus, paloma) the pitfall code is carried by the *kind* of error
while a coder records that the exploit is the source's own contribution. Feussner's manuscripts say so in their lists
of contributions: for Shuttle, identifying the reversed branch and deriving the covariance estimator, with a
prior-art search that found no earlier report; for ATLAS, the accepted-support formula and the omitted truncation;
for UVW, the pairwise leak. The third reader refused this very pattern on DARTS
("DARTS has rejection sampling and the leak is a branch-asymmetric extra restart that the post reports as its
finding ... Discovery Non-trivial") and on CS. Shuttle, ATLAS and Rhyme have rejection sampling too, with a wrong
sign, an undersized bound and a wrong envelope. They were never adjudicated because both coders made the same call.
The tracker's own discovery rating for the 46 known NGCC candidates (hardest first-day line): Trivial 12, Moderate
18, Non-trivial 12, Hard 2, not found 2 (`discovery.csv`).

**Recomputed under my codes.**

| coding | known | share | 95% | 99.44% |
|---|---|---|---|---|
| as published | 93 of 132 | 0.705 | 0.58 to 0.80 | 0.525 to 0.83 |
| my four changes | 89 of 132 | 0.674 | 0.55 to 0.77 | 0.49 to 0.80 (0.491 to 0.495 over six seeds) |
| + Shuttle and ATLAS by the third reader's DARTS standard | 87 of 132 | 0.659 | 0.54 to 0.76 | 0.49 to 0.79 |
| + seven further doubtful lines (ntru-plus, mqom, himq3, edon-k, sigurd, flextree 374, uvw-kem; 13 down in all) | 80 of 132 | 0.606 | 0.49 to 0.71 | 0.44 to 0.75 |
| my four changes, rule-3 lines counted known | 92 of 132 | 0.697 | 0.58 to 0.79 | 0.52 to 0.82 |
| no change down, rule-3 lines counted known (most favourable) | 96 of 132 | 0.727 | 0.61 to 0.81 | 0.556 to 0.85 |
| every line with recorded hesitation set to new (rule 5 read literally) | 67 of 132 | 0.508 | 0.39 to 0.62 | 0.34 to 0.66 |

**How many changes reach 0.5.** Flipping known candidates at random (40 draws each, 20,000 replicates): one flip
never brings the 99.44% lower limit to 0.5 or below; two flips do in 8% of draws; three in 42%; four in 70%; five in
97%. My four changes reach it (0.49). Any three of my four give 0.495 to 0.505, so the result depends on all four.

### 3. Independence of the two coders

- They worked from separate downloads (different folders and file names), and their quotations are real. I found no
  sign that one copied the other's file. Two notes are word-for-word the same (`nist1-dilithium`, and
  `nist1-pqsigrm`: "The reconstruction of the punctured columns is scheme-specific but presented/described as
  routine"); I cannot tell coincidence from contamination.
- They are the same reader twice. In 120 of the 142 lines where both quote, they quote an overlapping passage. Of 91
  lines both code known with dated prior work, 88 share a cited year and 44 have identical sets of years. Where
  the source cites nothing they supply the same reference from memory (both give "Yuval 1979" on the same eight
  digest-length lines; both add Howgrave-Graham 2003 to LAC; both give the Hill cipher for SRTPI).
- **Same doubtful calls.** Coder A records hesitation on 38 lines, coder B on 36, both on the same 31. On the 43
  lines where either hesitated they agree, known against not, on 39 (91%; chance agreement 51%; kappa 0.81). On the
  other 102 lines they agree on 102. All four candidate disagreements are hesitant lines. Of the 31 lines where both
  hesitated, 16 were resolved to known by both and 11 to new by both.
- What kappa 0.93 shows: that one model, given one brief, reproduces its own judgement, including on the lines it
  finds hard. It is a repeatability figure. It says nothing about whether the shared judgement is right, and an
  error of the model (for example, how wide "a kind of error" is) appears in both files and is never sent to a
  third reading. The third reader sided with `new` in three of the four cases.
- For 15 of the 93 known candidates neither coder opened the source in full (abstract page or a secondary account
  only). Without them: 78 of 132 (99.44% lower limit 0.41).

### 4. What carries the result

| subset | known | share | 95% | 99.44% lower |
|---|---|---|---|---|
| all | 93 of 132 | 0.70 | 0.58 to 0.80 | 0.525 |
| without NGCC | 47 of 78 | 0.60 | 0.48 to 0.72 | 0.43 |
| NGCC only (17 clusters) | 46 of 54 | 0.85 | 0.67 to 0.93 | 0.50 |
| without candidates whose first-day lines are all `generic-bound-cap` or `parameter-estimate-refinement` (23, all known; 14 NGCC) | 70 of 109 | 0.64 | 0.52 to 0.74 | 0.46 |
| the same, earlier processes only | 38 of 69 | 0.55 | 0.42 to 0.67 | 0.37 |
| first event run, or below 128 bits | 48 of 77 | 0.62 | 0.48 to 0.73 | 0.42 |
| first event run (`break-practical`) | 26 of 37 | 0.70 | 0.53 to 0.83 | 0.45 |
| first event a break, not a category drop | 61 of 84 | 0.73 | 0.60 to 0.82 | 0.535 |
| first event aimed at the hardness problem | 45 of 72 | 0.625 | 0.48 to 0.75 | 0.42 |
| the same, earlier processes only | 28 of 52 | 0.54 | 0.39 to 0.68 | 0.33 |
| without the largest cluster (Saarinen 2026, 12 candidates, all known) | 81 of 120 | 0.675 | 0.56 to 0.77 | 0.50 to 0.505 |
| without the three largest (Saarinen, Xiong, Feussner 2026; 35 candidates) | 60 of 97 | 0.62 | 0.51 to 0.72 | 0.46 |
| released 2017 / 2018 / 2022 / 2023 / 2026 | 22 of 37 / 0 of 2 / 9 of 12 / 16 of 27 / 46 of 54 | | | |

The pooled "most" exists only with NGCC, and inside NGCC 26 of the 46 known candidates have a first event that is
a length cap or parameter shortfall (14; typical cost 2^256 against a 384- or 512-bit label), an estimate from the
May and Sá Diogo multi-instance estimator (6; the tracker gives margins of 0.010 bits for TRIKE-7 and 0.067 bits for
QUBE-256 after 2^63 and 2^74 honest ciphertexts under one key, and itself notes that another cost convention could
remove them), or a finding the tracker marks Lead or Probable, not verified (6). Without those three groups in all
processes: 58 of 97 (0.60; 99.44% 0.42 to 0.74). Three NGCC first-day lines are marked "Scope implementation" by
the tracker (Chinith sign-05-1, Sigurd sign-24-1, Polar-KEM kem-29-1) although the ledger schema keeps
implementation findings out of the severe classes.

### 5. The unit

There are 256 severe rows inside observation; the 145 first-day rows are 57% of them and the other 111 are not
coded, so nothing can be said about severe results in general. First events are the earliest results by
construction, and the earliest results are disproportionately checks of lengths, estimates and missing validations.
Candidates with several first-day rows: 11; in four the rows are one paper or one finding entered twice, in two
the same attack found by two groups on one day, in
`ngcc-polar-kem` the three rows split (one new, two known) and the candidate counts as not known. The alternative
"any first-day row known" gives 94 of 132, so the all-rows rule is not a lever.

### 6. Claim 4 (12 days against 144)

| | known: median days (n) | not known: median days (n) |
|---|---|---|
| all | 12 (93) | 144 (39) |
| NGCC | 9 (46) | 6.5 (8) |
| NIST 2017 | 44.5 (22) | 349 (17) |
| additional signatures | 10 (16) | 388.5 (10) |
| KpqC | 246 (9; 240 with the gcksign date corrected) | 142.5 (4) |
| three earlier processes pooled | 57 (47) | 256 (31); Mann-Whitney p = 0.026, post hoc |
| any process, first event within 78 days | 8 (70) | 4.5 (16) |
| earlier processes, first event within 78 days | 8 (24) | 3 (8) |

Half of the known candidates (46 of 93) are NGCC, where nothing can be later than 78 days, against 8 of the 39 not
known. So the pooled contrast is built in to a large extent. Within processes it holds in NIST 2017 and the
additional signatures and is reversed in NGCC and KpqC.

It is also confounded with the kind of document. In the three earlier processes, lines whose source is a paper are
known in 9 of 34 cases; lines whose source is a forum message or official comment in 40 of 50 (Fisher p = 1.3e-6).
Papers arrive later (median day 281 against 17.5). Inside papers the medians are 226 (known) and 306 (not); inside
forum messages 26 (known) and 12 (not). Rule 1 codes from "the source's own account": a paper has to say what is
new in it, a forum message does not. The data cannot separate "new techniques take months" from "results written
up as papers take months and describe themselves as new".

### 7. The proposed reading

- 47 of the 93 known candidates have at least one later severe row (NGCC 23 of 46, NIST 2017 11 of 22, additional
  signatures 9 of 16, KpqC 4 of 9); 30 have a later severe row by a different attacker group with a different
  technique that is not a duplicate; 18 of those include a later row that was run or is below 128 bits; 20 a later
  row at the hardness problem. There are 81 later severe rows on these candidates, none coded, so how many are new
  is unknown. This is a lower bound: known candidates were observed for a median of 77 days after their first event
  (NGCC 69), the others for 308.
- Removing the first result therefore changes the date of the first severe result for at least half of these
  candidates, not whether there is one.
- "Known" is a statement about the literature. Whether a check finds the flaw is another matter: the tracker rates
  14 of the 46 known NGCC first events Non-trivial or Hard to discover; several known lines needed a recognition
  step that the source reports as its finding (section 2d); and for NGCC the literature "at release" is 82 days
  newer than what a submitter had.
- 23 of the 93 are length caps and parameter shortfalls. A check does remove those, but what it removes is a label
  (a 512-bit claim on a 256-bit seed), which is a different thing from a cryptanalytic result.

### 8. Multiplicity and forking paths (could not break)

The analysis choices fixed in advance do not overturn the verdict on the published codes: any-row rule 94 of 132
(lower limit 0.527); `unclear` dropped 93 of 131 (0.531); coder A alone 0.5385, coder B alone 0.535, known only if
both coders say so 92 of 132 (0.516); clusters by author without the year (69 clusters) 0.518; clusters by process
and family (30) 0.536; no clustering 0.59, exact binomial 0.584; the five candidates whose cluster is arbitrary
(two attacker groups on the first day) assigned to the other group 0.523. At 99% the lower limit is 0.538, at 99.9%
it is 0.49. Every one of these passes, by 0.016 to 0.09. The weak points are the codes and the population, not the
statistics. One point of presentation: the interval covers the sampling of attacker clusters only; it contains no
allowance for coding error, which is the larger uncertainty (published 93; my range 80 to 96).

## (c) Statements in CLAIM.md that are false, unsupported or misleading

1. "93 of 132 candidates (0.70) ... 99.44% 0.52 to 0.83. **So: most.**" Unsupported as a confirmed result. Correct:
   "0.70 on the coding as it stands; the pre-registered criterion is met by 0.025 and is not met after three to five
   code changes, without length-cap and parameter-shortfall events (0.46), for events that were run or cut security
   below 128 bits (0.42), or for events aimed at the hardness problem (0.42)."
2. "The coders agree, known against not, on 128 of 132 candidates (Cohen's kappa 0.93)". True and misleading.
   Correct: "Two runs of one model agree on 128 of 132; they hesitate on the same 31 lines and resolve 27 of them
   the same way, so this measures repeatability, not correctness. Coding error is not in the interval."
3. "two coders read the row's source". Not for all lines: for 15 of the 93 known candidates neither coder opened the
   source in full, and for `kpqc-gcksign` the source in the ledger was not opened at all (a different document was
   coded).
4. "First events within 78 days of release: 70 of 86 (0.81)". True; 54 of the 86 are NGCC, where every event is
   within 78 days. Earlier processes: 24 of 32 (0.75; 99.44% 0.53 to 0.94).
5. "Median days from release to the first severe event: 12 when the technique was known, 144 when it was not."
   True and misleading. Correct: add the within-process medians of section 6 and say that the contrast is absent or
   reversed in NGCC and KpqC and inside each document type.
6. "most first severe results against candidates in these processes needed nothing that was not already in the
   literature". Over-stated: holds for the pooled 132 only with NGCC, and "needed nothing" covers lines where the
   exploit was the source's own contribution.
7. "A check of each submission against the published attacks and documented pitfalls, which a submitter or a
   selection body can now run cheaply, would have removed about seven in ten first severe results and about four in
   five of those that arrived within 78 days". Unsupported (section 7). Nothing in the data measures what a check
   finds, at what cost, or what remains after it; at least 47 of the 93 candidates have a later severe result.
8. "the results that needed something new arrived months later". False for NGCC (median 6.5 days, n = 8) and KpqC
   (142.5 against 246); supported only in NIST 2017 and the additional signatures, with the document-type confound.
9. "that have a first severe security event in the ledger". For a quarter of the known candidates (23 of 93) the
   event is a generic length cap or parameter shortfall, and three NGCC lines are implementation-scope findings by
   the tracker's own label; the word "severe" needs that qualification wherever the share is quoted.

## (d) What I could not check

- That the test, the 0.5 threshold, the 99.44% level and the codebook were fixed before the coding: the
  pre-registration file is not in the package.
- Whether the two coders were isolated from each other and which model the third reader was.
- The body of any IACR ePrint paper (abstract pages only, as for the coders); I did not fetch anything new.
- The ledger itself: whether the 132 first severe events are the true first events (the gcksign date is wrong by
  341 days; ALTEQ's 2023-07-18 forgery is filed as `implementation` while the MEDS line that reuses it is severe),
  and the technique codes in `attack_techniques.csv` that sections 4 and 7 lean on.
- NGCC prior work dated 2026 (after my own knowledge ends): I relied on the saved pages for dates and titles.
- The 111 later severe rows: not coded, so the share of all severe results that used known techniques is unknown.

## Wording I would require

> In four public post-quantum processes, 132 candidates have a first severe result in our ledger. Two runs of one AI
> model, working from one codebook and with no human check, coded 93 of them (0.70; attacker-cluster bootstrap 95%
> 0.58 to 0.80) as obtained with a technique or a documented pitfall already published when the candidate was
> released. The pre-registered test for "most" (99.44% lower limit above 0.5) is met narrowly (0.525) and is not
> robust: it fails if three to five of the 93 codes are wrong (an independent re-reading changed four; the coders
> recorded hesitation on 26), without NGCC (47 of 78; 0.43), without first events that are only a length cap or a
> parameter shortfall (70 of 109; 0.46), and for first events that were run or cut security below 128 bits (48 of
> 77; 0.42). We therefore report the share as about two thirds to seven tenths, with coding uncertainty of roughly
> 0.61 to 0.73 on top of the sampling interval, and do not claim "most" as established. Known first events came
> earlier in NIST 2017 (median 44.5 against 349 days) and the additional signatures (10 against 388.5), but not in
> NGCC (9 against 6.5) or KpqC; the pooled 12 against 144 days mostly reflects which process a candidate is in and
> whether the result was a forum message or a paper. The coding covers only the first severe result (145 of 256
> severe rows): 47 of the 93 candidates have a later severe result that is not coded, so the data do not show what a
> check against the published literature would have removed, only that the first result against most of these
> candidates was of a kind such a check is aimed at.
