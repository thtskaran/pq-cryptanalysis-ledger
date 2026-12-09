# Hostile-but-fair review of the empirical work (2026-12-07)

Reviewer stance: USENIX Security / IMC PC member with a statistics background, with a cryptographer co-reviewer. Scope: `notes/03-key-results-running.md` claims, checked against the ledger, `analysis/survival.py`, `analysis/mosca_mc.py`, `analysis/migration_fit.py`, `analysis/quantum_fit.py` and their outputs. Every number marked **[re-run]** was recomputed with the project venv. The check scripts are in the session scratchpad, not the repo. No project file was modified.

---

## 0. Most important facts found while checking (read first)

1. **The NGCC headline rests on one tracker.** 46 of the 57 rows that set an NGCC scheme's first severe event (ties included; 50 schemes) cite `eprint:2026/3132`, the Saarinen–Ding compilation of the ngcc.dev tracker, which was received 2026-11-30. Drop that single source and NGCC falls to **18 events and 1.21 per scheme-year** **[re-run]**. That is inside the pre-AI range, and below NIST-ADDSIG's 2.58 for the same 78-day window. Four author groups (Saarinen, Xiong/Wang, Feussner, Y. Wang) account for 37 of the 50 NGCC first events.
2. **The single late-life structured-lattice event behind the Monte Carlo (Z_c = 0.032/yr) is HAWK**, at 2026-06-25. That row is the *"Guessing Game"* claim, which its authors **retracted on 2026-06-30** (attacks.csv has a `claim-refuted` row). `drop_refuted()` misses it because the refutation note has no back-reference. The real first event is 2026-07-28, which is **LLM-assisted** (the Anthropic / Straznickas–Weis attack). It also falls at age 3.03 y, so the claim "age > 3 y structured lattices: 0 events in 22 scheme-years" becomes **1 event**. HAWK is a module-**LIP** scheme, not MLWE/MSIS. So the hazard applied to ML-KEM is (i) estimated from one non-LWE scheme, (ii) already an AI-era event, and (iii) then multiplied by an extra "AI multiplier".
3. **`build_table` silently drops any scheme whose first event (or censoring date) falls before its time origin** (`survival.py:99`, `T_days >= 0`). Under the main run this removes **nist1-hila5** (broken 2017-12-18, three days before PUBLIC_DATE) from the NIST-PQC cohort; that is why n = 68, not 69. The include-variant run also drops **nist1-walnutdsa** (n = 67). Shifting PUBLIC_DATE by +30 d removes **14 of 41 ADDSIG schemes**, all broken in the first month, and 12 NIST-PQC schemes **[re-run]**. The comment at `survival.py:239`, "sensitivity ±30 days changes nothing material", is therefore false. The bug removes exactly the fastest-broken units from the comparison cohorts, so it biases the comparison *in favour of* the NGCC-is-worse headline.
4. **Severe event ≠ exposure.** The Monte Carlo treats any break-theoretical or category-drop (for example HAWK-512 going from 2^150 to 2^108 gates, or a scheme falling 2^0.3 below its category) as "recorded traffic decrypted". Classical exposure, by contrast, requires an actual CRQC. That asymmetry, not data, drives the "PQ-only worse than classical" results.

---

## 1. The ten most damaging objections, ranked

### #1. The cohort contrast ("AI-era early hazard 3–6x") is not identified: many confounds, one of them AI

**Claim attacked.** Headline 1: NGCC P(severe ≤ 90 d) = 0.60, hazard 5.77 per scheme-year vs 0.5–2.3 for the earlier cohorts; Cox NGCC HR 2.32 [1.33–4.05]; "AI-era early hazard ~3–6x".

**Why it is vulnerable.**
- **Submission quality.** NIST screened 82 submissions down to 69 "complete and proper"; NGCC published 119. The NGCC first events are dominated by design-level flaws: keyless decapsulation (Polar-KEM), universal trapdoors (Facto-DSA), Xiong–Wang's "8 design-level flaws across 84 candidates". A cohort with more immature designs has a higher infant hazard whoever does the looking. We have **no quality covariate** (team track record, presence of a proof, reference-implementation maturity, spec length).
- **Scrutiny intensity is the treatment, not AI capability.** NGCC became the benchmark showcase of 2026. Saarinen's agentic workflow logged 191 findings on 89 candidates in the first week (ePrint 2026/2266). MechCrypto ran a blind sweep of all 119 candidates. ngcc.dev is a dedicated tracker. That is an *organised campaign*, so attention per scheme-day is vastly higher than in NIST round 1. Within the data we cannot separate "AI makes each unit of attention more productive" from "a campaign (enabled by cheap AI) put more attention on these schemes". Only the first could transfer to ML-KEM, which has saturated human attention.
- **The burst is pre-prepared.** NGCC first events have median T = 7 d, and 28 of the 50 events fall within 7 days **[re-run]**. Six land on 2026-09-21, one day after publication. Either specs were available before 2026-09-20 (PUBLIC_DATE wrong) or attackers had tooling staged. Moving the NGCC origin 30 days earlier drops the hazard from 5.76 to **3.91** **[re-run]**.
- **The comparator cohorts already show the same burst without AI.** NIST-ADDSIG (2023, human only) had 10 of its 23 events within 7 days and a 78-day hazard of **2.58** [1.44–4.25] **[re-run]**. In a matched 78-day window the rate ratios are:

  | comparison | rate ratio, 78-d window | 95% CI |
  |---|---|---|
  | NGCC / NIST-ADDSIG | **2.24** | 1.23–4.29 |
  | NGCC / NIST-PQC | **5.02** | 2.73–9.82 |
  | NGCC / KpqC | 9.7 | 2.6–82; only 2 KpqC events, uninformative |

  The scheme-level bootstrap for NGCC / NIST-PQC gives 5.1 [2.7–10.7] **[re-run]**. "3–6x" is really "2–5x, depending on which pre-AI cohort you pick", and the low end comes from the cohort most similar in era and process.
- **Practical-only events shrink the gap.** Restricting to practical (demonstrated) breaks gives NGCC 1.95/yr vs ADDSIG 1.10 vs NIST-PQC 0.69 **[re-run]**, a 1.8–2.8x ratio. Caveat: the NGCC practical flag is under-coded (VERIFICATION §4.3), so 1.95 is a lower bound.
- **Different rules and time origins.** NGCC has no published round structure yet, different IP/anonymity rules, and a different submitter population. Its time origin is the list publication date, while NIST's is the package posting date. Under submission origin the NGCC 90-day hazard is 1.42, vs 1.01 for NIST.
- **Right-censoring at 78 days.** Every NGCC scheme is censored at 78 d, so NGCC contributes *only* to early risk sets. The Cox HR for NGCC is therefore an early-window HR. The proportional-hazards assumption is untestable for NGCC (the PH p = 0.17 test has no late data for this stratum) and is violated for ADDSIG (p < 0.001). Reported "P(≤ 90 d)" for NGCC is really P(≤ 78 d). The "90/180/365-day" NGCC rows in `early_hazard` are the same 78-day number repeated.
- **Informative censoring at elimination.** 49 of 109 eliminated, withdrawn or merged KEM/SIG schemes are censored without an event. Three NIST-PQC schemes have a severe event *after* elimination that is never counted **[re-run]**. Eliminations are often security-motivated (structural flaws, estimate drops), so censoring is informative. This depresses the old cohorts' later hazard and inflates the apparent "Lindy" decline. It does not touch NGCC, which has no eliminations yet.
- **Hash exclusion** (35 NGCC hash functions) is correct but must be stated in the headline. The verification sample, however, includes hash rows (A40, A44, A47), so verification statistics are not specific to the analysed population.
- **Cox baseline is KpqC** (`drop_first=True` puts it first alphabetically; n = 17, 12 events). "HR 2.32 vs KpqC" is the least informative contrast. Against NIST-PQC the full-follow-up model implies about 4.6. In a 78-day-truncated Cox with NIST-PQC as baseline, NGCC HR = **3.73 [2.25–6.18]** **[re-run]**.

**Fix / honest caveat.**
- Report matched-window (78 d) rates and rate ratios against each cohort separately, with exact Poisson CIs, and lead with the ADDSIG contrast (2.2x).
- Add submission-quality proxies (team has prior IACR publications in the area; security proof present; NIST-style completeness) and stratify.
- Add an "attention" covariate: number of distinct analysts or findings per scheme within 78 d, available from ngcc.dev and pqc-forum.
- State plainly: *"The 2026 cohort's early hazard is 2–5x the earlier cohorts', but the comparison confounds AI capability with submission maturity, an organised campaign and a dedicated tracker. We cannot attribute the difference to AI capability per unit of effort."*

### #2. Differential ascertainment and single-source dependence (ledger completeness)

**Claim attacked.** That the ledger is a complete, comparable census ("every public security event") across cohorts, and that verification (κ = 0.89) licenses the severe set.

**Why it is vulnerable.**
- **NGCC events come from an exhaustive, centralised, dated tracker; NIST 2017, KpqC and ADDSIG events were reconstructed retrospectively** from forum threads, official comments and ePrint. Minor and early findings on obscure 2017 candidates are less likely to be recovered; the KpqC bulletin is partly in Korean. Recall therefore differs by cohort in the direction of the headline. This is the classic surveillance-bias problem.
- **Famous schemes are easier to search.** Kyber, Dilithium and Falcon dominate the late-life exposure (see #4) and also have the richest searchable record. This works against the Lindy claim only if minor events are missed for obscure schemes, so it is a mixed bias, but it is unquantified.
- **Single-source dependence.** Dropping `eprint:2026/3132` reduces NGCC to 18 events (1.21/yr). Dropping all Saarinen-authored rows gives 44 events (4.34/yr). The headline is therefore a statement about one tracker's coding of "Critical" findings.
- **Verification design cannot detect misses.** The NGCC sample was restricted to rows already coded severe (VERIFICATION.md §6: "NGCC pool restricted to the three severe classes"). It measures precision, not recall, and says nothing about non-severe rows that should have been severe. It covers only 15 of 135 NGCC severe rows.
- **NGCC was the worst slice**: 3 of 15 disagree, 4 minor, 80% agree+minor, against 92–100% elsewhere. The systematic problems VERIFICATION §4 flagged were **not propagated**: `CORRECTIONS.md` fixes only the 4 sampled rows. Those problems are tracker-date vs secondary-source mismatch, duplicate or rediscovery rows (A39, A41, A44, A49), all-params where the source excludes sets, and downgrading of Probable/Lead findings. The κ = 0.89 also comes from merging two classes the verifier showed are coded inconsistently *between slices* (category-drop in NIST/KpqC vs break-theoretical in NGCC for the same evidence profile).
- **Bernstein reconciliation** checks recall of 33 known breaks in one cohort only. It does not check event *dates*, which are what the survival analysis needs.

**Fix / honest caveat.**
- Apply the §4 fixes to the whole NGCC slice: re-source to ngcc.dev finding IDs, dedupe rediscoveries to the earliest credit, and fix scope from the tracker's "Affected" field.
- Run a **recall audit**: for a random sample of schemes coded "no severe event" in each cohort, search exhaustively and report the miss rate by cohort.
- Report the NGCC headline with and without the 2026/3132-sourced rows.
- Caveat: *"Event ascertainment is prospective and exhaustive for NGCC but retrospective for 2017–2023; differential recall may inflate the NGCC contrast."*

### #3. "AI-found" attribution is not meaningful as a causal label, and the human-only "counterfactual" is not a counterfactual

**Claim attacked.** "Counterfactual with every AI-found event removed: NGCC P(≤ 90 d) = 0.15, hazard 0.83 … AI-assisted cryptanalysis accounts for ~75% of early-life severe events"; and "log-rank p = 0.30 when AI-found events are removed".

**Why it is vulnerable.**
- `discoverer = llm-assisted` records whether the **credit line mentions AI**. It does not record whether AI was necessary. Most NGCC first events are by expert cryptanalysts (Saarinen, Xiong/Wang, Y. Wang) "with AI assistance". The label cannot separate "an expert was faster with AI" from "AI found what no human would have".
- **Crowd-out.** Once AI-assisted findings were posted within days, humans had no reason to publish duplicates. Removing AI rows gives a lower bound on human discovery *in a world where AI existed*, not the no-AI hazard. The 13 surviving human events are not a counterfactual.
- **Parallel discovery happens.** HAWK was broken by the LLM-assisted route on 2026-07-28 and independently by a human (trace-zero) on 2026-07-30. ngcc.dev credits Facto-DSA to MingLLuo five days before the Xiong–Wang ePrint (A41). Under the "first finder" rule these flip labels with a few days' difference.
- **Attribution is noisy.** The verifier found A38 coded llm-assisted when the primary discovery had no AI credit. The "strict" variant is not an independent check either: 45 of the 57 first-event rows (ties included) contain "human-confirmed" in their notes, so strict ≈ all by construction (48 vs 50 events).
- **"p = 0.30" is a full-follow-up log-rank.** In a matched 78-day window with AI events removed, cohorts still differ (p = **0.013**, driven by ADDSIG's 2023 burst). NGCC vs NIST-PQC alone gives p = 0.43 **[re-run]**. The no-AI NGCC rate (0.83) is *lower* than ADDSIG's 2.58, which is itself suspicious: a lower bound, not "inside the range".

**Fix / honest caveat.**
- Recode discoverer into three levels: (i) AI-autonomous, (ii) human-led with AI tooling credited, (iii) human, no AI credited. Code whether a human independently found the same flaw within 30 days.
- Report the share of AI-credited first events (42 of 50 NGCC schemes have only AI-credited first-day rows) as **descriptive**.
- Drop "accounts for ~75%" and the causal word "counterfactual". Replace with: *"84% of NGCC schemes' first severe findings were credited to AI-assisted work; removing them leaves a hazard comparable to earlier cohorts, but this is a lower bound because AI findings pre-empted human ones."*

### #4. The late-life hazard driving the Monte Carlo (0.032/yr) is one event, the wrong kind of event, mis-dated, and AI-era

**Claim attacked.** Headline 2: "structured lattices 0.032/yr [0.001–0.18] (1 event in 30.8 scheme-years); age > 3 y: 0 events in 22 scheme-years". Headline 4 uses Z_c = 0.032 for ML-KEM.

**Why it is vulnerable.**
- **The one event is HAWK** (addsig-hawk, T = 2.94 y as coded). Its dated row is the *retracted* "Guessing Game" claim (2026-06-25, retracted 2026-06-30; attacks.csv row 49). `drop_refuted()` (`survival.py:44-55`) misses it: the refutation note doesn't cite the source or date, and the original's note says "originally claimed", which the regex doesn't match.
- The valid first event is 2026-07-28 (category-drop, LLM-assisted) at T = 3.03 y. Point estimate after the fix is unchanged at 1/30.9 sy. But the "age > 3 y: 0 events in 22 sy" statement becomes **1 event**, and the event is AI-found.
- **HAWK is module-LIP over power-of-two cyclotomics, not MLWE/MSIS.** The `structure = module` tag lumps it with Kyber and Dilithium. For MLWE/MSIS/NTRU schemes past age 2 there are **zero** severe events. The data say "no observed failures in ~28 scheme-years, upper 95% ≈ 0.13/yr", not "0.032/yr".
- **Effective sample is about 3 schemes.** Kyber, Dilithium and Falcon contribute about 21 of the 30.8 scheme-years (each about 7 y beyond age 2) **[re-run]**. These are not independent scheme-years: the three share cryptanalytic attention and assumptions.
- **The CI is the whole story.** [0.001, 0.18] spans the region where the policy conclusion flips. At 0.18 the notes themselves say PQ-only is *worse* than classical-only in fast sectors. A conclusion whose sign depends on where in the CI the truth lies is not supported by the data.
- **"Severe" is the wrong event for exposure** (see §0.4). Category-drop includes losses of a few bits below a category boundary. HAWK-512 at 2^108 gates is not "recorded traffic decrypted". The classical leg needs an actual CRQC, so the two legs use incommensurable definitions of "broken".

**Fix / honest caveat.**
- Fix `drop_refuted` (explicit `refutes_row_id` column instead of substring matching).
- Re-estimate Z_c for an *MLWE/MSIS-only* group and report it as "0 events / ~28 sy; we use a prior" (for example a Jeffreys or Gamma prior, or borrow strength from all lattice schemes via a hierarchical model).
- In the MC, use the **strong** severe definition, or better, a "decryption-relevant" event (practical, or cost below 2^100 for the deployed parameter set) for the PQ leg.
- Present Headline 4 as a function of Z_c over its CI, not at the point estimate.

### #5. Applying a 6x early-life AI multiplier to a 9-year-old standard is not defensible from these data

**Claim attacked.** "AI multiplier 6x (measured early-life ratio applied to a mature scheme, pessimistic): PQ-only 0.86 (CDN)…" (`mosca_mc.py:52-54`).

**Why it is vulnerable.**
- The 6x is an infant-mortality ratio for unvetted designs in their first 78 days, computed against a pre-AI baseline that includes KpqC (2 events). The matched-window ratio against ADDSIG is 2.2x.
- Nothing in the data measures the AI effect on mature schemes, except:
  - HAWK, which is *already* in the 0.032 (double counting);
  - the NIST-PQC cohort in 2026, with **zero** LLM-assisted severe events and one LLM-assisted structural flaw **[re-run]**, despite the same tools being pointed at ML-KEM/ML-DSA (the Anthropic, CryptanalysisBench and MechCrypto efforts).
- The mechanism behind the NGCC effect, cheap discovery of shallow design bugs, is precisely the one that saturates for a scheme that has absorbed 9 years of expert attention.
- The estimator-history result in the same notes (Kyber-512 lost about 3 bits in 8 years) argues against a 6x hazard jump.

**Fix / honest caveat.**
- Drop 6x from the main tables, or relabel it as an **arbitrary stress test**, not "measured".
- If kept, derive the multiplier from AI-era vs pre-AI hazard *among schemes aged > 2 y*. Currently that is 1 event (HAWK), so report it as unidentified.
- Caveat: *"We have no estimate of AI acceleration for mature schemes; the 2x/6x rows are scenarios."*

### #6. Hybrid modelling assumes independence where the paper's own story is common-mode failure, and the code models a different configuration than the table claims

**Claim attacked.** "Dual-PQ hybrid cuts exposure ~3x for fast movers", the table column "PQ+PQ hybrid", and "classical+PQ hybrid".

**Why it is vulnerable.**
- **Z_q is independent of Z_c** in `simulate()`, and the two PQ legs are independent with **identical** hazards (`mosca_mc.py:104-105`, both drawn from 0.032/yr).
- The outline's own motivation, quasi-polynomial *quantum* algorithms for structured lattices, is a mechanism that makes the lattice leg fail *when* the CRQC arrives. That is positive dependence between Z_q and Z_c, exactly where independence understates hybrid exposure.
- The NGCC data show campaign-level common shocks: one ePrint (Xiong–Wang 2026/2232) set the first event for 8 schemes across families on the same day.
- Ruzbahani et al. (competitors.md §1) already give a common-cause hybrid bound. Our model is *less* general than the prior conceptual work on this point, and competitors.md claims "correlated family failures" as a differentiator that the code does not deliver.
- **The "PQ+PQ hybrid" column is a triple hybrid** (classical AND PQ1 AND PQ2, `mosca_mc.py:127-128`). Against classical+PQ the gain is 0.251 → 0.132 = 1.9x, not 3x. With perfect PQ–PQ correlation the gain is 1x. Under independence the second leg should carry its own family's hazard: code-based (HQC/McEliece), whose KM P(severe by 5 y) is 0.92 in our own table. Using 0.032 for both legs is the most favourable choice possible.
- **Replacement logic** (`mosca_mc.py:111-115`):
  - The replacement's break time `Zb` is drawn from t = 0 with the *mature* (age-9) hazard. It should be a fresh scheme starting at `Z + R` with the *infant* hazard, which is the paper's own Headline 1.
  - A replacement can be "broken" before it is deployed (`Zb < Z + R`).
  - Only one replacement is modelled.
  - All three choices understate PQ-only and agility exposure.

**Fix / honest caveat.**
- Add a correlation parameter, either a Gaussian copula on (Z_q, Z_c1, Z_c2) or a common-shock Poisson process (Marshall–Olkin). Report the result as a curve over ρ ∈ [0, 1], and estimate a cross-family common-shock rate from the ledger (fraction of first events shared with another family's first event in the same paper/day).
- Rename the column to "classical+PQ+PQ".
- Draw the second leg from the code-family hazard.
- Model the replacement as `Z + R + Zb_fresh` with the age-0 hazard.

### #7. Code bugs that change numbers or invalidate stated sensitivity checks

Each is real, reproducible, and something an artifact evaluator will find.

| # | location | bug | effect (re-run) |
|---|---|---|---|
| a | `survival.py:97-99` | Units with `T_days < 0` (event or censoring before origin) are **dropped**, not set to an event at t = 0+. | nist1-hila5 removed from the main analysis. walnutdsa also removed in the include-variant run. Under the +30 d PUBLIC_DATE shift, 14/41 ADDSIG and 12/69 NIST-PQC schemes disappear: exactly the fastest-broken ones. The ±30 d sensitivity claim (`:239`) is false. **Biases old cohorts' early hazard downward, in favour of the headline.** |
| b | `survival.py:98-100` | `T_years` is computed *before* the `T_days == 0 → 0.5` fix. | 5 same-day breaks (EagleSign, 3WISE, KAZ-SIGN, Xifrat1, Guess Again) have T_years = 0 in KM/Cox but 0.5 d in `early_hazard`. Minor, but inconsistent. |
| c | `survival.py:51` | Substring matching on date/source in `drop_refuted` **removes attacks the refutation note says still stand**. | DME 2018-10-16 CCA break and 2020-02-25 structural attack are dropped (the note: "the 2018-10-16 CCA attack and the 2020 structural attack stand"). ROLLO/LAKE/LOCKER/Ouroboros-R/RQC 2020-02-14 category-drops are dropped (the note: "overdetermined-case break of the round-2 parameters stands"). 12 rows removed in total, at least 6 wrongly. First-event dates happen not to change for those schemes. |
| d | `survival.py:44-55` | Conversely, it **misses** retractions without back-references. | HAWK 2026-06-25 retracted claim kept: it is the single late-life structured-lattice event (#4). Other schemes with such retractions are unchecked. |
| e | `survival.py:135-143` | `early_hazard` reports NGCC at 90/180/365 d while exposure is capped at 78 d. | Labels misstate the window; the "90-d" comparison is 78 d vs 90 d. |
| f | `survival.py:185-186` | `drop_first=True` makes **KpqC** (n = 17) the Cox baseline. | Reported HRs are vs the smallest, noisiest cohort. |
| g | `survival.py:169` | Header hard-codes "time origin = public release" even for `--origin-submission`; the docstring (`:4`) and outline §4 say "submission". | Reader-facing mislabel in `survival_tables_all_originsub.md`. |
| h | `mosca_mc.py:167` | Prints "zc_cumhaz table: yes (from ledger)" whenever `survival_fit.json` exists, but `use_cumhaz` is never set, so the **constant** 0.032 is used. | Misstated provenance in every MC output file. |
| i | `mosca_mc.py:82-95` | Latent bug in the cumhaz path: `np.interp` on a non-strictly-increasing Nelson–Aalen curve. Tail rate comes from the last 0.25-y window, which is 0 beyond the last structured-lattice event, so it hits the 1e-4 floor. | If enabled, age-9 ML-KEM gets about 1e-4/yr, i.e. near-zero exposure. |
| j | `mosca_mc.py:111-115, 127-128` | Replacement drawn from t = 0 at mature age; PQ+PQ includes the classical leg. | See #6. |
| k | `quantum_fit.py:55` | The requirement floor of 2,000 *physical* qubits is below any plausible encoding of the ~1.4k *logical* qubits it cites. | See #10: the trend crossings are floor/extrapolation artefacts. |

**Fix.**
- Clip negative T to an event at 0+ and report how many units were affected.
- Add an explicit `refutes` foreign key in attacks.csv and drop substring matching.
- Set the Cox reference level to NIST-PQC.
- Fix the labels.
- Add unit tests for `build_table` and `drop_refuted` on the cases above.

### #8. Small n, clustered events, and multiplicity: CIs are too narrow and several "findings" are noise

**Claims attacked.** "Structured lattice HR 0.50, p = 0.067"; "hazard falls steeply with age (Lindy)"; KpqC rates; the long list of variants all "not changing the ordering".

**Why it is vulnerable.**
- **Clustering.** Events are clustered by attacker and paper (Saarinen 12, Xiong 11, Feussner 11 NGCC first events; one ePrint sets 8). Cox and KM treat schemes as independent, so standard errors are anti-conservative. Effective n for NGCC is closer to the number of independent attack lines than to 84.
- **Lindy is not monotone.** The pooled conditional P(break in next year) is 0.52 / 0.18 / **0.22** / 0.25 for s = 0/1/2/5 y. After age 1 the data are flat-to-rising; the s = 5 value rests on very few at-risk schemes. What the data show is "high hazard in year 1, then roughly constant", not "falls steeply with age". Survivorship (NIST keeping robust schemes) and informative censoring (#1) explain part of the drop.
- **Multiplicity.** Five severe definitions × three origins/variants × four cohorts × three windows × nine groups, plus Cox and log-rank. p = 0.067 (structured lattice) and p = 0.096 (SIG vs KEM) are not findings. KpqC rests on 2 early events (CI 0.07–2.15).
- **Rare categories in the Cox model.** Braid (n = 1), isogeny (n = 8) and hash (n = 8) are carried as covariates, and the ridge penalty quietly shrinks them.

**Fix / honest caveat.**
- Cluster-robust (sandwich) Cox SEs, clustering by first-event source/author; also a cluster bootstrap.
- Pre-register one primary contrast (78-day rate ratio, NGCC vs pooled 2017–2023) and label all others exploratory.
- Holm-adjust the family table.
- Rephrase Lindy as "early-life excess hazard, then roughly flat".
- Collapse braid/other/isogeny/hash into "other".

### #9. The migration clock (Y_sector) is mostly assumption, not measurement

**Claim attacked.** The sector Y medians (CDN 0.6 y … PSU bank 4.5 y, self-hosted 6.6 y) and "migration delay dominates algorithm choice once Y ≳ 3 y".

**Why it is vulnerable.**
- **k is fitted from two series with 4 and 3 points** (`migration_fit.py:37-46`, 2 parameters on 3 points for domcop). The Cloudflare series includes two values marked "secondary; verify".
- **The sector rates k/2 and k/3 are asserted**, not fitted (`:54-61`).
- **Sector levels are tiny pilot samples**:
  - PSU 2/9 homepages, Wilson 95% CI [0.06, 0.55];
  - private banks 11/14, CI [0.52, 0.92];
  - government 9/19, CI [0.27, 0.68].
  - For the PSU sector the sampling interval alone moves the Y median from about **2.8 y to 7.6 y**. Using k instead of k/3 gives about 1.5 y.
- **Units differ across sectors.** global_bank 0.61 is "banks with ≥ 1 PQ host" (an organisation-level any-host metric), the India pilots are homepages, and self_hosted is Bitsight origins. The outline's own §6 says the unit of analysis is the crux.
- **The logistic forces 100% eventual adoption** (L = 1).
- **Y is the time for a *not-yet-migrated* endpoint.** For CDN (A0 = 0.90) the MC ignores the 90% already migrated, so the CDN row describes the laggard 10%, not the sector.
- **Most real deployments are classical+PQ hybrids already** (X25519MLKEM768), so "PQ-only" is not a realistic configuration for the fast sectors.

**Fix / honest caveat.**
- Report Y as an assumption-driven scenario. Sweep k ∈ {k, k/2, k/3} and the A0 Wilson interval, and present Headline 4 as a 2-D sensitivity surface.
- Use one unit of analysis (hostnames serving the sector's transactional endpoints) for all sectors.
- Phrase the "delay dominates" result as structural: it follows from the model whenever Y is a multi-year delay, whatever the exact value. That is the defensible version.

### #10. The quantum "crossing" years are artefacts of extrapolation and of a floor

**Claim attacked.** "RSA-2048 requirement halving every 1.1 y"; "crossing 2035 (doubling/2 y + trend) … 2033 … 2050".

**Why it is vulnerable.**
- **The fit has six points**, hand-picked as "comparable": slope −0.264 ± 0.035 dex/yr **[re-run]**, so 1.6–2.1x per year.
- **It mixes surface-code and QLDPC architectures and runtimes from 8 h to 5 days.** The 2026 drop is an *architecture change*, not a trend. One point (O'Gorman & Campbell) is flagged "low confidence".
- **The trend extrapolates the requirement down to ~2,400 physical qubits by 2035** **[re-run]**. That is fewer than two physical qubits per logical qubit at p = 1e-3, which is physically implausible. The 2,000-qubit floor (`quantum_fit.py:55`) is what the capability curve meets. So "2035" is set by the floor and by the *assumed* capability doubling time (C0 = 100, T_double = 1/2/3 y, none fitted).
- **Units are mixed.** C0 = 100 is described as "FT-class / error-corrected" but compared against a physical-qubit requirement.
- **sd = 3 y is judgmental.**
- **Wrong target for TLS.** The relevant classical primitive for TLS HNDL is X25519/ECDH, not RSA-2048, and the ECC-256 requirement is lower.
- The main MC uses the GRI expert anchor anyway, so Headline 3 does not feed Headline 4 except as sensitivity. It should not be a headline.

**Fix / honest caveat.**
- Demote Headline 3 to a descriptive figure: "requirement fell ~1,000x in 14 years, mostly through 3 algorithmic/architectural steps".
- Drop the trend-crossing years or present them only with a physically motivated floor (logical qubits × minimum code overhead) and the explicit statement that the crossing is set by the assumed capability doubling time.
- Add the ECC-256 series.

---

## 2. Additional analyses worth running (feasible from existing data)

Ordered by value per effort. Items 1–4 are small code changes to `survival.py`.

1. **Fix bugs 7a/7c/7d and re-run everything.** Clip T < 0 to an event at 0+; add a `refutes` key to attacks.csv; set NIST-PQC as the Cox reference. Report the deltas (expected: NIST-PQC n = 69 with one more day-0 event; HAWK first event 2026-07-28 AI-assisted; age > 3 y structured lattices = 1 event).
2. **Matched-window analysis.** Administratively censor *all* cohorts at 78 d. Report P(≤ 78 d), rate, exact Poisson CI, and pairwise rate ratios. Most of this is done above: NGCC/ADDSIG 2.24 [1.23–4.29], NGCC/NIST 5.02 [2.73–9.82], 78-d Cox NGCC HR 3.73 [2.25–6.18] vs NIST-PQC.
3. **Bootstrap and cluster-bootstrap CIs** for the 78-d hazard ratios: resample schemes, and separately resample *attack lines* (first-event source/author clusters). Scheme bootstrap NGCC/NIST: 5.1 [2.7–10.7]; the cluster bootstrap will be wider.
4. **Leave-one-source / leave-one-attacker-out** for NGCC: drop 2026/3132 → 1.21/yr; drop Saarinen → 4.34; drop Xiong/Wang → 4.20; drop 2026/2232 → 5.36. Do the same for ADDSIG (pqc-forum day-1 posters) and NIST-PQC. Report the range as the headline's robustness band.
5. **Competing risks.** Use an Aalen–Johansen cumulative incidence function with "eliminated/withdrawn for non-security reasons" as a competing event, plus Fine–Gray, instead of treating elimination as independent censoring. Also a sensitivity analysis assuming eliminated schemes would have been broken at the cohort's late hazard (the worst case for Lindy).
6. **Stratified Cox** (strata = competition), with family/structure/type as covariates. This tests whether the structured-lattice effect survives without the cohort PH assumption. Also run a time-split Cox (0–78 d, 78 d–1 y, > 1 y) to show where the competition effect lives.
7. **PUBLIC_DATE ±30 d done properly** (after fix 7a), plus an NGCC origin at "earliest public spec availability" if any spec was posted before 2026-09-20.
8. **Severity ladders.** Re-run with (i) practical only (NGCC 1.95 vs ADDSIG 1.10 vs NIST 0.69 at 78 d), (ii) strong, (iii) all severe, on the *corrected* NGCC slice. Show the NGCC contrast shrinking as the definition tightens, or not.
9. **Quality-adjusted contrast.** Code 2–3 cheap submission-maturity proxies (security proof present; team has a prior IACR paper on the family; reference implementation passes its KATs) for all 210 schemes and add them to the Cox model. Even a crude proxy that explains part of the NGCC effect is a major result for the limitations section.
10. **Recall audit.** Draw 10 "no severe event" schemes per cohort and search exhaustively; report the miss rate by cohort.
11. **Monte Carlo sensitivity as surfaces, not points.**
    - P(exposure) vs Z_c ∈ [0, 0.18] and vs ρ (copula correlation) ∈ [0, 1].
    - An MLWE-only Z_c prior.
    - The second leg at code-family hazard.
    - A fresh-scheme replacement with infant hazard.
    - A "decryption-relevant" event definition for the PQ leg.
12. **Cross-family common-shock rate.** From the ledger, the share of first events that share a source/date with another family's first event. This gives an empirical handle on ρ for #6.

---

## 3. Verdict

**Claims that survive as stated (with CIs added):**
- The ledger exists and is a real contribution (246 schemes, 1,102 events, with an inter-rater check). It needs the NGCC slice-wide fixes before release.
- Early-life excess hazard: across all cohorts the hazard in the first months is several times the later hazard (pooled P(severe in first year) 0.52 vs about 0.2/yr thereafter).
- Code-based and multivariate candidates fail more often than structured lattices (KM P(severe) at 5 y: code 0.92, multivariate 0.95, structured lattice 0.49; log-rank p = 0.005). State this as *descriptive*: the Cox p = 0.07 is not a finding.
- The NGCC 2026 cohort had a faster early break rate than every earlier cohort in a matched 78-day window: 0.60 vs 0.12–0.37; rate ratio 2.2x vs ADDSIG, 5x vs NIST-PQC; all comparisons except KpqC exclude 1.

**Claims that must be weakened:**
- "AI-era early hazard ~3–6x" → "2–5x, confounded with submission maturity, an organised campaign and tracker-based ascertainment; collapses to 1.2/yr without the single tracker compilation".
- "AI accounts for ~75% of early-life events" / "counterfactual" → descriptive share of AI-credited first findings, with crowd-out and parallel-discovery caveats.
- "Hazard falls steeply with age (Lindy)" → "excess hazard in year 1, roughly flat thereafter; survivorship and informative censoring contribute".
- "Structured-lattice late-life hazard 0.032/yr", "> 3 y: 0 events" → wrong as coded. The one event is HAWK (LIP, AI-assisted, re-dated past 3 y). For MLWE/MSIS-type schemes: zero events in ~28 scheme-years, upper 95% ≈ 0.13/yr.
- All Headline 4 numbers → present as scenario surfaces over Z_c, ρ, Y and event definition. Drop the "6x measured" label. Rename the PQ+PQ column. The only robust qualitative result is structural: once Y is multi-year, data already recorded under classical-only dominates exposure regardless of algorithm choice.
- Headline 3 crossing years → remove or demote to a sensitivity figure. They are set by the assumed capability doubling time and an implausible floor.

**Strongest defensible one-sentence headline:**

> *Across 210 public post-quantum candidates, roughly half suffered a severe cryptanalytic result within their first year (and code-based and multivariate designs fared worst), and in 2026's NGCC competition, where AI-assisted analysis was organised at scale, candidates broke 2–5 times faster in their first 78 days than in any earlier competition, an effect we can measure but cannot yet separate from submission maturity and the intensity of scrutiny.*
