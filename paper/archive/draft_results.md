# Two Clocks: results half (Sections 3.3, 4.2–4.3, 5–9), draft v0.2, 2026-12-07

*Continues `paper/draft_front.md`. Numbers follow the final sections of `notes/03-key-results-running.md` (v3.1 corrections, estimator-history FINAL, Monte Carlo with measured India sectors, v3.2 final India numbers) and the current files in `analysis/out/`; departures from earlier versions of the notes are listed at the end of the "Numbers used" appendix, and the consistency pass is logged in `paper/CONSISTENCY-REPORT.md`. Figures are in `paper/figures/`: 1 timeline, 2 KM by cohort, 3 KM by family/group, 4 early (78-day) hazard, 5 RSA-2048 frontier, 6 estimator history, 7 Mosca exposure (two panels), 8 India (two panels).*

---

### 3.3 Descriptive statistics

The ledger holds 246 scheme rows (211 KEM and signature candidates and 35 NGCC hash functions) and 1,102 event rows (Table 1). Implementation findings are the largest class (355 rows), followed by structural flaws (209), side channels (121), practical breaks (115), category drops (106), theoretical breaks (104), estimate drops (71) and refuted claims (21). The 325 rows in the three severe classes reduce to 243 once attacks on earlier versions (`variant` scope), retracted claims and the hash functions are set aside; these 243 rows are the pool from which first severe events are drawn.

**Table 1.** Event rows by process and class (all rows, NGCC hash functions included).

| process | break-practical | break-theoretical | category-drop | estimate-drop | structural-flaw | side-channel | implementation | claim-refuted | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NIST-PQC (2017) | 37 | 37 | 35 | 41 | 56 | 48 | 29 | 13 | 296 |
| KpqC (2022) | 10 | 4 | 7 | 8 | 3 | 3 | 2 | 0 | 37 |
| NIST-ADDSIG (2023) | 21 | 13 | 27 | 17 | 11 | 11 | 7 | 3 | 110 |
| NGCC (2026) | 47 | 50 | 37 | 5 | 139 | 59 | 317 | 5 | 659 |
| total | 115 | 104 | 106 | 71 | 209 | 121 | 355 | 21 | 1,102 |

The NGCC slice supplies 659 of the 1,102 rows, 317 of them implementation findings. This reflects the granularity of the tracker it was built from (one row per finding, including code defects) rather than a per-scheme event density comparable with the earlier processes, whose events were reconstructed after the fact from forum threads, official comments and ePrint. The asymmetry in how events were found is the main threat to the cohort comparison of Section 4.2 and is taken up in Section 8.

**Discoverer.** 508 of the 1,102 rows credit AI assistance, most of them implementation (245) and structural-flaw (94) findings. Among the 243 severe rows, 84 are AI-credited, and all 84 date from 2026: 82 against NGCC candidates and 2 against HAWK. No severe row before 2026 credits a language model or a trained model. Figure 1 shows every severe event from 2017 to 2026 on one time axis, with AI-credited events in red: the 2017–2018 NIST round-1 cluster, the 2023 burst after the additional-signature call, and the 2026 NGCC burst, which is the only one in red.

**Time to first severe event.** Of the 211 candidates, 120 have a first severe event inside their observation window (99 under the strong definition of Section 4.1). The pooled median time from public release to that event is 12 days, and 87% of first events fall within a year. By process, the median is 110 days for NIST-PQC (interquartile range 15–601), 8 days for the additional signatures (1–202), 226 days for KpqC (126–247) and 7 days for NGCC (5–11); 56% of NGCC first events came within a week, against 43%, 17% and 0% for the other three. The NGCC distribution is compressed by construction, since no NGCC scheme has more than 78 days of follow-up.

**Discoverer of the first event.** Of the 50 NGCC schemes with a first severe event, 42 have only AI-credited rows on that date and one more has at least one. In the other three processes the only AI-credited first event is HAWK's (1 of 23 in the additional signatures, 0 of 35 in NIST-PQC, 0 of 12 in KpqC). This is a statement about credit lines, not about whether AI was necessary (Section 8).

**Reliability.** The blind re-coding of 52 event rows and 15 scheme rows (`VERIFICATION.md`, seed 42) found every sampled event to exist; dates agreed within ±7 days for 49 of 52, scope for 47, discoverer for 51, and the scheme fields for 14 of 15 rows. Cohen's κ on event class is 0.67 over the eight classes and 0.89 when `break-theoretical` and `category-drop` are merged; the whole difference lies on that boundary, which the schema does not operationalise and which the NIST/KpqC and NGCC slices resolve in opposite directions for the same evidence. Since the severe set is the union of the two classes, the analysis uses the merged figure. Agreement (agree or minor) was 92% overall but 80% on the NGCC sample (3 disagreements in 15). The four sampled rows with errors are corrected (`CORRECTIONS.md`); the slice-wide NGCC problems the verifier identified (secondary-source citation, rediscoveries recorded as new events, scope wider than the tracker's "Affected" field) are not yet propagated. The sample measures precision, not recall: it was drawn from rows already in the ledger, and its NGCC stratum only from rows already coded severe.

---

### 4.2 Survival results

At the data cutoff no NGCC scheme has more than 78 days of follow-up, so, as set out in Section 4.1, every cohort comparison below uses a common 78-day window. Two corrections were made after an internal adversarial review (`notes/04-review-critique.md`). First, a scheme whose first severe event predates its nominal release date is now an event at half a day rather than being dropped, which restores HILA5 to the NIST-PQC cohort (n = 69). Second, only retracted claims are removed, so HAWK's retracted June 2026 claim no longer counts and its first severe event is the AI-assisted attack of 2026-07-28. The Cox reference cohort is NIST-PQC 2017.

#### 4.2.1 Family and structure

Across all 211 candidates the Kaplan–Meier probability of a severe event within one year of public release is 0.53. Table 2 and Figure 3 give the curves by group. Code-based and multivariate candidates fare worst (cumulative probability 0.92 and 0.95 by five years), structured and unstructured lattices best among the large groups (0.50 and 0.51). The groups differ (log-rank p = 0.008 by group; p = 0.005 by family).

**Table 2.** Kaplan–Meier cumulative probability of a first severe event, by group (all severe events; time from public release).

| group | n | events | 3 mo | 1 y | 2 y | 5 y |
|---|---:|---:|---:|---:|---:|---:|
| structured lattice | 66 | 25 | 0.30 | 0.38 | 0.41 | 0.50 |
| unstructured lattice | 19 | 9 | 0.37 | 0.51 | 0.51 | 0.51 |
| code | 51 | 37 | 0.47 | 0.64 | 0.77 | 0.92 |
| multivariate | 28 | 24 | 0.43 | 0.66 | 0.80 | 0.95 |
| symmetric | 17 | 8 | 0.35 | 0.48 | 0.48 | 0.48 |
| isogeny | 8 | 4 | 0.38 | 0.38 | 0.38 | 1.00 |
| hash-based | 8 | 3 | 0.12 | 0.34 | 0.34 | 1.00 |
| other | 13 | 9 | 0.62 | 0.69 | 0.69 | 0.69 |

*One braid-group scheme (broken) is omitted; see `survival_tables.md`.*

The Cox model (Table 3) adjusts for type and cohort. Relative to structured lattices, code-based candidates have hazard ratio 2.22 [1.40–3.52] and multivariate candidates 2.62 [1.49–4.60]; under the strong definition the ratios are 1.86 [1.13–3.08] and 2.16 [1.18–3.94]. A Cox model stratified by cohort, which gives each cohort its own baseline hazard and so does not need proportional hazards across cohorts, gives similar or larger family effects: code 2.20 [1.39–3.48] (p = 0.001), multivariate 3.02 [1.69–5.39] (p < 0.001) and the residual "other" class 4.08 [1.90–8.77]. These ratios should be read as time-averaged and descriptive: the scaled-Schoenfeld test rejects proportional hazards for code (p = 0.019), multivariate (p = 0.016), KpqC (p = 0.007) and the additional signatures (p = 0.047). The other contrasts are not findings. Signatures versus KEMs (HR 1.46 [0.94–2.27], p = 0.09), unstructured versus structured lattices (1.60 [0.78–3.29]; 1.67 [0.81–3.44] stratified) and the single braid-group scheme (p = 0.11; p = 0.07 stratified) are all within the noise of a table that reports five event definitions, four cohorts and nine groups without multiplicity correction. Rare groups (braid, n = 1; isogeny and hash-based, n = 8 each) are carried as separate covariates under a ridge penalty of 0.05, which shrinks their coefficients towards zero.

**Table 3.** Cox proportional-hazards model, all severe events, full follow-up (reference: structured lattice, KEM, NIST-PQC 2017).

| covariate | HR | 95% CI | p |
|---|---:|---|---:|
| code | 2.22 | 1.40–3.52 | 0.001 |
| multivariate | 2.62 | 1.49–4.60 | 0.001 |
| other | 3.71 | 1.75–7.84 | 0.001 |
| unstructured lattice | 1.60 | 0.78–3.29 | 0.20 |
| signature (vs KEM) | 1.46 | 0.94–2.27 | 0.09 |
| KpqC 2022 | 1.69 | 0.88–3.23 | 0.12 |
| NIST-ADDSIG 2023 | 1.07 | 0.62–1.85 | 0.81 |
| NGCC 2026 | 3.83 | 2.39–6.15 | <0.001 |

#### 4.2.2 Age: early excess hazard, then roughly flat

Table 4 gives the conditional probability of a first severe event in the next year for a scheme that has survived *s* years. The hazard falls sharply between year 0 and year 1 and is roughly flat thereafter; it does not keep falling with age as a clean Lindy pattern would. The *s* = 5 row rests on few schemes at risk. Two mechanisms unrelated to intrinsic robustness contribute to the year-0-to-1 drop. Selection processes keep the schemes that have survived (survivorship), and 49 of 109 departing schemes left without an event, often for reasons adjacent to security (informative censoring; three NIST-PQC schemes have severe events after elimination that the design does not count).

**Table 4.** P(first severe event within the next year | no severe event in the first *s* years), pooled Kaplan–Meier.

| *s* (years) | all severe | strict | strong | AI-credited removed |
|---:|---:|---:|---:|---:|
| 0 | 0.53 | 0.52 | 0.45 | 0.40 |
| 1 | 0.18 | 0.18 | 0.13 | 0.18 |
| 2 | 0.17 | 0.17 | 0.03 | 0.17 |
| 5 | 0.25 | 0.25 | 0.14 | 0.25 |

What the migration model needs is the late-life hazard of a scheme like ML-KEM, which has been public for nine years. Table 5 gives the rate of first severe events after age two, with exact Poisson intervals. Under the strong definition (a practical break, or a cost below 2^128), five schemes had a late first event, over 76.8 scheme-years: SIKE, BIKE, Rainbow, GeMSS and HAWK. **The only late-life event among structured lattices is HAWK**, at age 3.03 years. It was found with AI assistance (2026-07-28) and is a module-LIP signature, not an MLWE/MSIS scheme. Excluding it, MLWE/MSIS/MLWR schemes show no late severe event in 30.4 scheme-years, which is compatible with any rate up to 0.12 per year. Kyber, Dilithium and Falcon supply about 21 of the 31.5 structured-lattice scheme-years, so the effective sample is closer to three schemes than to thirty independent scheme-years.

**Table 5.** Late-life (age > 2 y) rate of first severe events, per scheme-year, exact Poisson 95% CI.

| event set | population | events | scheme-years | rate | 95% CI |
|---|---|---:|---:|---:|---|
| strong | all families | 5 | 76.8 | 0.065 | 0.021–0.152 |
| strong | structured lattice | 1 (HAWK) | 31.5 | 0.032 | 0.001–0.177 |
| strong | MLWE/MSIS/MLWR only | 0 | 30.4 | 0 | 0–0.121 |
| all severe | all families | 9 | 54.3 | 0.166 | 0.076–0.314 |
| all severe | structured lattice | 1 (HAWK) | 30.9 | 0.032 | 0.001–0.180 |

The interval for structured lattices spans more than two orders of magnitude, and Section 7 shows that the sign of the policy conclusion changes inside it. We therefore carry three values forward as scenarios rather than one estimate: the strong-definition point estimate (0.032 per year), its upper 95% bound (0.177), and the all-family all-severe rate (0.166) as a "no structural advantage for lattices" scenario.

#### 4.2.3 Cohort comparison in a common 78-day window

Table 6 is the primary cohort comparison: every scheme is censored at 78 days after public release, the NGCC follow-up at the cutoff, so all four cohorts are compared over the same window (Figures 2 and 4).

**Table 6.** First severe events in the first 78 days after public release, by cohort. Rates per scheme-year with exact Poisson 95% CIs; sensitivity event sets on the right.

| cohort | n | events ≤ 78 d | share | rate [95% CI] | strict | strong | AI-credited removed |
|---|---:|---:|---:|---|---:|---:|---:|
| NIST-PQC 2017 | 69 | 15 | 0.22 | 1.23 [0.69–2.03] | 1.23 | 1.14 | 1.23 |
| KpqC 2022 | 17 | 2 | 0.12 | 0.59 [0.07–2.15] | 0.59 | 0.59 | 0.59 |
| NIST-ADDSIG 2023 | 41 | 15 | 0.37 | 2.58 [1.44–4.25] | 2.58 | 2.34 | 2.58 |
| NGCC 2026 | 84 | 50 | 0.60 | 5.76 [4.28–7.60] | 5.13 | 3.95 | 0.83 |

NGCC's early rate exceeds every earlier cohort's. The rate ratio is 2.24 [1.23–4.29] against the additional signatures, the most similar cohort in era and process; 4.68 [2.59–8.98] against NIST-PQC 2017; and 3.85 [2.42–6.20] against the three earlier cohorts pooled. The KpqC contrast (9.7 [2.6–82]) rests on two events and is uninformative. A Cox model truncated at 78 days, adjusted for group and type, gives NGCC a hazard ratio of 3.57 [2.16–5.90] against NIST-PQC; the full-follow-up model gives 3.83 [2.39–6.15], but because NGCC contributes only early risk sets that ratio is also an early-window estimate, and its proportional-hazards test (p = 0.50) has no late NGCC data to test against.

The contrast weakens under every tightening of the event definition and every plausible shift of origin, but it does not vanish:

- *Strict* (human-confirmed events only): NGCC 5.13; ratio 1.99 [1.09–3.82] against the additional signatures and 4.16 [2.29–8.01] against NIST-PQC. Strict is not an independent check: most NGCC first-event rows carry "human-confirmed" in their notes, so it removes only 2 of 50 events.
- *Strong* (practical, or cost below 2^128): NGCC 3.95; ratio 1.69 [0.90–3.36] against the additional signatures, whose interval includes 1, and 3.47 [1.85–6.88] against NIST-PQC.
- *Practical breaks only*: 1.95 per scheme-year for NGCC against 1.10 and 0.69 [review re-run]; NGCC's practical flag is under-coded, so 1.95 is a lower bound.
- *Origin moved 30 days earlier for NGCC*, in case specifications circulated before the 2026-09-20 publication: 5.76 falls to 3.91 [review re-run]. With the submission deadline as origin for every cohort, the 90-day rates are 1.42 (NGCC), 1.75 (additional signatures), 1.01 (NIST-PQC) and 0.50 (KpqC) (`survival_tables_all_originsub.md`). Under that origin NGCC's 78-day window closes before its candidates were public, so that file's same-window table is not informative.
- *Leave one source out*: dropping the single compilation `eprint:2026/3132` (the Saarinen–Ding report mirroring the ngcc.dev tracker, which supplies 46 of the 57 rows that set an NGCC first event) leaves NGCC with 18 events and 1.21 per scheme-year. That is below the additional signatures' 2.58 and inside the range of the earlier cohorts. Dropping instead all Saarinen-authored rows gives 4.34, all Xiong–Wang rows 4.20, and the Xiong–Wang ePrint `2026/2232` alone 5.36 [review re-run]. Four author groups account for 37 of the 50 NGCC first events.

**AI-credited events.** With every AI-credited severe row removed, NGCC keeps 13 first events in 78 days (0.83 per scheme-year [0.44–1.42]), below both NIST cohorts, a ratio of 0.55 [0.27–1.08] against the pooled earlier cohorts. As Section 4.1 notes, this variant is not a counterfactual. Once AI-assisted findings were posted within days, there was little reason to publish a human duplicate, so the human-only figure is a lower bound on human discovery in a world where AI tools existed, not the hazard NGCC would have had without them. The defensible descriptive statement is that 42 of the 50 NGCC first severe findings were credited only to AI-assisted work.

**What the comparison shows, and what it does not.** In 2026's NGCC process, where AI-assisted analysis was organised at scale, candidates suffered first severe events 2–5 times faster in their first 78 days than candidates in any earlier process: 2.2× the additional-signature rate and 4.7× the NIST-2017 rate. We cannot attribute this difference to AI capability per unit of analyst effort. At least five things changed at once:

1. *Submission maturity.* Many NGCC first events are design-level flaws (keyless decapsulation, universal trapdoors), and we have no covariate for submission quality.
2. *Scrutiny intensity.* NGCC drew organised campaigns, a dedicated tracker and a blind sweep of all candidates, so attention per scheme-day was far higher than in 2017.
3. *Ascertainment.* NGCC events were recorded prospectively by an exhaustive dated tracker, while the earlier cohorts' events were reconstructed from archives.
4. *Source concentration.* The rate depends on one compilation.
5. *A prepared burst.* 28 of the 50 NGCC first events fall within seven days and six within one day of publication.

The additional-signature cohort, with no AI involvement, already shows the same burst shape (10 of 23 first events within a week), which is why it is the more informative comparator.

### 4.3 Estimator-history experiment

We re-ran the two community lattice estimators at 55 commits, 35 of `lattice-estimator` (2021-10 to 2026-11) and 20 of `lwe-estimator` (2017-07 to 2022-05), on the same frozen FIPS 203/204 key-recovery instances, with module structure ignored as in the estimator's own scheme definitions. Only the estimator code changes. Each commit ran in an era-matched Sage container pinned by image digest, with a 900 s timeout per estimate; `lattice-estimator` commits are the first of each quarter, keyword-matched commits (at most one per month) and the head (2026-11-27). The estimate for a parameter set is the minimum over attacks at that commit. The batch comprised 7,051 runs, of which 142 failed: 34 and 78 at early `lattice-estimator` commits whose API differed from our driver, and 30 at `lwe-estimator` commits before 2018 that used an older interface.

Only the ADPS16 core-SVP models are the same closed form in both repositories, so only they span the full period. The 2017-07 `lwe-estimator` point uses a different uSVP success condition (Kyber-512: 2^142.7, against 2^118.8 in 2018) and is not comparable; we therefore take 2018 as the baseline. MATZOV exists only from 2022, so its change is measured from 2022-04-29. Table 7 gives bits of estimated security lost.

**Table 7.** Estimated security (log2) at the 2018 and 2026 estimators, and bits lost, for the frozen parameters.

| parameter set | ADPS16 classical, 2018 → 2026 | bits lost | ADPS16 quantum, bits lost | MATZOV, 2022 → 2026, bits lost |
|---|---|---|---|---|
| Kyber-512 | 118.8 → 115.5 | 3.3 | 1.9 | 0.7 |
| Kyber-768 | 181.9 → 174.3 | 7.6 | 5.1 | 4.6 |
| Kyber-1024 | 255.2 → 241.8 | 13.5 | 10.2 | 8.8 |
| Dilithium-2 | 124.1 → 122.6 | 1.5 | 1.1 | 0.1 |
| Dilithium-3 | 182.2 → 180.2 | 2.0 | 1.2 | 0.0 |
| Dilithium-5 | 252.0 → 245.1 | 6.9 | 5.0 | 4.0 |

Two patterns are visible in Table 7 and Figure 6. First, the erosion is a step, not a drift. The Kyber-512 minimum is 2^118.5 at every `lattice-estimator` commit through 2023 and falls to 2^115.4 at the 2024-02 commit, when dual-hybrid and BDD refinements entered the estimator; the curves for Kyber-768 and Kyber-1024 step at the same commit. At the head the Kyber-512 primal uSVP estimate is still 2^118.6: the loss comes from an added, cheaper attack family, not sharper costing of the original. Second, larger parameter sets lose more: Kyber-1024 loses 13.5 bits against 3.3 for Kyber-512, and Dilithium-5 6.9 against 1.5 for Dilithium-2, though all remain far above their category thresholds. Averaged over eight years, the classical core-SVP loss is about 0.4–1.7 bits per year for ML-KEM and 0.2–0.9 for ML-DSA. This is an order of magnitude below the 9.79 bits per year of GAUGE, which is a different quantity: GAUGE measures improvement in the asymptotic sieving exponent in the literature, whereas ours is the estimator's concrete cost at fixed parameters. Kyber-512's margin over 2^118 under core-SVP is now about 2.5 bits; its MATZOV gate count is 2^139.7.

Two caveats apply. The minimum over attacks mixes attack families across the repository boundary by construction, since the dual-hybrid attack has no `lwe-estimator` counterpart. The Dilithium rows cover the MLWE key-recovery problem only; MSIS forgery is not estimated. Read with Table 5, the experiment shows a small, stepwise erosion of the claimed margin of the deployed lattice standards, with no discrete late-life break.

---

## 5 The Quantum Clock

Table 8 lists the published physical-qubit requirements for factoring RSA-2048 that are comparable in code family, physical error rate (10^-3), cycle time (1 µs) and runtime (at most about a week) (Figure 5). Over 2012–2026 the requirement fell from about 10^9 to 381,000, a factor of about 2,600. A log-linear fit to the six comparable points gives a slope of −0.264 ± 0.035 log10 per year (1.84× fewer qubits per year, a halving about every 1.1 years; 1.6–2.1× across one standard error), with residual standard deviation 0.32 dex. The decline is not smooth. Most of it comes in three steps (Gidney–Ekerå 2019, Gidney 2025, the QLDPC-based Pinnacle architecture of 2026), and the last is a change of architecture rather than a continuation of a trend. Three 2026 estimates outside the comparable set go lower: 120,000 qubits with a one-month runtime, 102,000 neutral atoms at a 1 ms cycle, and 22,593 cat qubits under biased noise.

**Table 8.** RSA-2048 physical-qubit requirement (`data/quantum/rsa2048_frontier.csv`).

| date | estimate | physical qubits | runtime | comparable |
|---|---|---:|---|---|
| 2012-09 | Fowler et al. | 1.0 × 10^9 | ~1 day | yes |
| 2017-03 | O'Gorman & Campbell | 2.3 × 10^8 | unknown | yes (low confidence) |
| 2019-02 | Gheorghiu & Mosca | 1.72 × 10^8 | 1 day | yes |
| 2019-05 | Gidney & Ekerå | 2.0 × 10^7 | 8 h | yes |
| 2025-05 | Gidney | 897,864 | ~5 days | yes |
| 2026-02 | Webster et al. (Pinnacle v2) | 381,000 | 1 day | yes |
| 2026-03 | Cain et al. (neutral atom) | 102,000 | days | partial |
| 2026-09 | Webster–Peham–Cohen | 120,000 | 1 month | partial |
| 2026-10 | Pappalardo et al. (cat qubits) | 22,593 | 3.14 days | partial |

Hardware remains about three orders of magnitude short. The largest gate-based devices in `hardware_milestones.csv` have about a hundred physical qubits (Quantinuum Helios, 98; Google Willow, 105), with 48 error-corrected logical qubits demonstrated on Helios. The largest neutral-atom array (6,100 atoms) has no demonstrated gates.

We do not turn the frontier into a CRQC arrival date. `quantum_fit.md` reports trend-crossing years from 2032.8 to 2061.7, but those years are set by inputs rather than data:

- The capability doubling time (1, 2 or 3 years) is assumed, not fitted.
- The capability baseline is stated in error-corrected units but compared with a physical-qubit requirement.
- Extrapolated to 2035, the requirement trend reaches about 2,400 physical qubits, fewer than two physical qubits per logical qubit at p = 10^-3, and meets a 2,000-qubit floor that is itself below any plausible encoding.

The crossing years are therefore kept in the artifact only. The relevant target for harvest-now-decrypt-later exposure of TLS is the elliptic-curve key exchange, whose requirement is lower than RSA-2048's. An ECC-256 series is in `resource_estimates.csv` but is not yet fitted.

For the model of Section 7, Z_q (years from 2027-01-01 to a CRQC) is lognormal with P(Z_q < 10) = 0.35 and P(Z_q < 20) = 0.75. These are the mid estimates of the Global Risk Institute 2025 expert survey [GRI25]. Optimistic (0.15 / 0.50) and pessimistic (0.50 / 0.90) variants are defined in `quantum_fit.json`, but the Monte Carlo tables reported here use only the mid scenario. Under it the probability that classical-only data recorded in 2027–2037 is exposed is 0.195 for a 2-year secrecy lifetime, 0.344 for 5 years, 0.579 for 10 years and 0.90 for 25 years. Every row of Section 7 inherits this anchor.

---

## 6 The Migration Clock: India's financial and government infrastructure

### 6.1 Population and method

**Entities.** Where an authoritative list exists we used it: RBI's list of scheduled commercial banks and its authorisations for payment aggregators, prepaid issuers, card networks, TReDS, BBPS and white-label ATM operators (both fetched 2026-12-07), and Sahamati's Account Aggregators and member list. The UPI third-party app list (NPCI's page could not be fetched), central and state/UT government portals and financial infrastructure (regulators, exchanges, depositories, bureaus, insurers) are curated secondary lists. About 580 entities were mapped to domains by hand (`data/targets/README.md`); ten had no resolvable host and drop out.

**Hosts.** Each domain was enumerated once through Certificate Transparency (crt.sh). Wildcards and non-production names (uat, dev, test, vpn and similar) were dropped, only labels indicating user- or API-facing services were kept, every name was resolved in DNS, and each entity was capped at 25 hosts, homepages first. The result is 3,399 HTTPS hosts (a main round of 3,007 and a second batch of 392 scanned the same day) and 634 MX hosts. Host roles (homepage, netbanking, API, UPI, mobile backend) are inferred from hostname labels.

**Probes.** `pqscan` makes up to six handshakes per host with OpenSSL 3.5: a browser-like offer, X25519MLKEM768 only, SecP256r1MLKEM768 only, pure ML-KEM-768, classical TLS 1.3, and one HTTP/3 attempt, plus one `HEAD /`. A host counts as PQ if the handshake offering only X25519MLKEM768 succeeds. Mail hosts were to get one SMTP `STARTTLS` connection per configuration (PQ-only, classical); that probe failed (Section 6.2). The scan ran on 2026-12-07 from one residential vantage point in India at a concurrency of 12 hosts. Hosts were attributed to an AS for 2,875 of the 3,399 targets (Team Cymru bulk lookup plus DNS) and classed as CDN/cloud, Indian data centre or hosting company, own AS (an institution's own network) or unattributed.

**Ethics.** Every probe is an ordinary handshake. There is no authentication attempt, vulnerability probe or crawl, and only ports 443 and 25 are used. The User-Agent identifies the research, operators can opt out within 48 hours, and only sector aggregates are published (`SCAN-POLICY.md`).

### 6.2 Results

Of the 3,399 target hosts, 2,405 (71%) completed a TLS handshake (350 failed DNS resolution and 644 did not answer), and **50.0% of the reachable hosts negotiate PQ key exchange** (1,202 of 2,405). The share depends strongly on sector (Table 9, Figure 8). Government hosts are 15.7% PQ: central government 22.2% and state/UT government **6.2%** (7 of 112). Banks are 46.6%, but public-sector banks are **14.8%** (16 of 108), against 47.2% for private banks, 59.6% for foreign banks, 61.6% for small-finance banks and 52.6% for regional rural banks. Financial infrastructure is 54.9% and fintech and account-aggregator hosts 59.8% (payment aggregators 58.3%, UPI third-party apps 63.0%); credit bureaus reach 96.3%. The sub-category ranking in Figure 8 (right panel) puts state/UT government, public-sector banks and central government at the bottom. A few categories with fewer than ten hosts show zero (for example local area banks) and should not be read as sectors.

**Table 9.** Share of reachable hosts completing an X25519MLKEM768 handshake (`analysis/out/india_summary.md`).

| segment | PQ / reachable | PQ share |
|---|---:|---:|
| All hosts | 1,202 / 2,405 | 50.0% |
| Government | 43 / 274 | 15.7% |
| Government, central | 36 / 162 | 22.2% |
| Government, state/UT | 7 / 112 | 6.2% |
| Banks | 354 / 759 | 46.6% |
| Public-sector banks | 16 / 108 | 14.8% |
| Private banks | 137 / 290 | 47.2% |
| Foreign banks | 68 / 114 | 59.6% |
| Small-finance banks | 53 / 86 | 61.6% |
| Regional rural banks | 70 / 133 | 52.6% |
| Financial infrastructure | 179 / 326 | 54.9% |
| Credit bureaus | 26 / 27 | 96.3% |
| Fintech and account aggregators | 626 / 1,046 | 59.8% |
| Payment aggregators | 187 / 321 | 58.3% |
| UPI third-party apps | 104 / 165 | 63.0% |
| *By hosting class* | | |
| CDN/cloud | 1,076 / 1,525 | 70.6% |
| of which Cloudflare | 320 / 326 | 98.2% |
| of which Akamai | 252 / 264 | 95.5% |
| of which Google | 66 / 72 | 91.7% |
| of which AWS | 300 / 620 | 48.4% |
| of which Azure | 13 / 59 | 22.0% |
| Own AS | 41 / 355 | 11.5% |
| Indian data centre / hosting | 8 / 328 | **2.4%** |
| Unattributed | 77 / 197 | 39.1% |

**Hosting decides.** The institution matters less than where the endpoint runs (Figure 8, left panel). Hosts behind a CDN or cloud provider are 70.6% PQ; hosts in an institution's own AS are 11.5%; hosts in Indian data centres and hosting companies are 2.4% (8 of 328). Within that class NIC is 0 of 57, Tata Communications 0 of 81, CtrlS 0 of 31 and Sify 2 of 23; ESDS, Cyfuture and Web Werks are also zero. Government hosts in Indian data centres are 0 of 81 and financial-infrastructure hosts 0 of 57. This reproduces, at larger scale, the CDN-versus-own-network split reported for global banks [PQSecBanks26] and the provider-managed share of PQ [MindTheGap26].

**Managed TLS termination, not "the cloud".** The CDN/cloud class mixes two situations. Where the provider terminates TLS and manages its configuration, PQ is near universal: Cloudflare 98.2%, Akamai 95.5%, Google 91.7%. Where the customer runs its own TLS stack on rented infrastructure, the share is far lower: AWS 48.4% and Azure 22.0%. The lever is who configures the TLS terminator; moving an endpoint to a cloud does not by itself deliver PQ key exchange.

**Transactional endpoints lag homepages.** Homepages are 52.6% PQ, API hosts 53.4% and mobile backends 56.0%, but netbanking-style hosts are 44.3% and UPI hosts **28.4%** (19 of 67). Bank APIs are 41.7%, and government netbanking-style portals are 4 of 50 (8%). Transactional hosts taken together (netbanking, API, UPI, mobile backend) are 48.3%.

**TLS 1.2-only tail.** These hosts cannot offer PQ key exchange without a stack upgrade. They are 32.1% of government hosts, 37.2% of hosts in Indian data centres and 15.5% of bank hosts (16.3% of all reachable hosts).

**Entities.** 66.1% of entities have at least one PQ host but only 30.0% have every reachable host PQ (banks 65.8% and 28.2%; government 35.1% and 8.1%).

**HTTP/3 and certificates.** 12.5% of reachable hosts offer HTTP/3, and 97.3% of those accept PQ key exchange over QUIC. 10.7% accept the SecP256r1MLKEM768 hybrid and none accept pure ML-KEM-768. No leaf certificate uses a post-quantum signature: the leaf keys are RSA-2048 (1,824), ECDSA P-256 (467), RSA-4096 (88), ECDSA P-384 (16) and RSA-3072 (5).

**Mail could not be measured.** The SMTP probe (`STARTTLS` on port 25) timed out for 615 of the 634 MX hosts, and a live re-test against a large mail provider's MX also timed out: the residential ISP throttles or blocks outbound SMTP after a burst of connections (a single test from the same connection on 2026-12-05 had succeeded). We therefore report no mail result. SMTP is left for a second round from a server vantage point.

### 6.3 Reconciling the published India figures

Three published numbers disagree: about 40% of Indian domains [MindTheGap26], 31.2% of Indian TLS services [Censys26], and under 7% for Indian government domains [MindTheGap26]. One scan produces a similar spread by changing only the unit. Hosts: 50.0%. Homepages: 52.6%. Transactional hosts (netbanking, API, UPI, mobile): 48.3%. Entities with at least one PQ host: 66.1%. Entities with all hosts PQ: 30.0%. For government, hosts give 15.7% (central 22.2%, state/UT 6.2%) and fully PQ entities 8.1%. The published 40% and 31.2% sit within the range of our all-India units, and the government figure near our state/UT and entity-level values. We do not claim to reproduce the other panels' populations or collection dates; the claim is that a number for "India" is not defined until the unit (service, domain, entity or host; homepage or transactional; government or all) is stated, and that the spread caused by the unit exceeds the gap between the published figures.

### 6.4 From levels to migration times

Section 7 needs, per sector, the distribution of *Y*, the time until a not-yet-migrated endpoint deploys PQ. Each sector's measured level fixes a logistic curve, with rate *k* = 1.13 per year the pooled median of two web-adoption series (Cloudflare client share, *k* = 1.16, four points; a top-1M panel, *k* = 1.10, three points). The sector rates are an assumption: *k* for CDN-fronted web, *k*/2 for fintech, private and global banks, and *k*/3 for government, public-sector banks and self-hosted hosts. We assert that regulated, self-run infrastructure moves more slowly than CDN customers; no data here measures the ratio. The levels and Y distributions are in Table 10 (`analysis/out/migration_fit.md`).

**Table 10.** Sector levels and migration-time inputs (years from 2027-01-01). Levels are those of the first scan round, used in the fit; see the note below the table.

| sector | level now | rate used | logistic midpoint (y) | Y median (y) | σ |
|---|---:|---:|---:|---:|---:|
| CDN-fronted web | 0.69 | k | −0.8 | 0.7 | 1.20 |
| India fintech / payment aggregators | 0.56 | k/2 | −0.5 | 1.8 | 1.07 |
| India private banks | 0.46 | k/2 | 0.2 | 2.0 | 1.01 |
| Global banks | 0.61 | k/2 | −0.9 | 1.7 | 1.09 |
| India central government | 0.22 | k/3 | 3.3 | 4.5 | 0.81 |
| India public-sector banks | 0.15 | k/3 | 4.5 | 5.3 | 0.72 |
| India self-hosted | 0.08 | k/3 | 6.5 | 6.9 | 0.59 |
| India state governments | 0.04 | k/3 | 8.7 | 8.9 | 0.48 |

The ordering is the result that does not depend on the assumed rate ratios: state governments and self-hosted origins have the lowest measured levels, so they sit furthest out. Under the k/3 assumption, a median state-government endpoint migrates in late 2035. The fitted levels come from the first scan round (3,007 targets). The final round moved them by at most 2.7 points (CDN/cloud 69.0% → 70.6%, payment aggregators 55.6% → 58.3%, private banks 45.9% → 47.2%, public-sector banks 15.4% → 14.8%, central government unchanged at 22.2%), except state/UT government, which rose from 3.6% to 6.2%. Refitting to the final levels moves every median Y by about 0.2 years or less except state government, whose median falls from 8.9 to about 7.5 years (mid-2034 instead of late 2035). Section 7 uses the published fit, so its state-government row is somewhat pessimistic; the Monte Carlo has not been re-run with the refit.

### 6.5 Limitations specific to this measurement

- **One vantage point, one date.** Everything comes from a residential network in India on 2026-12-07. Geography-dependent answers (CDN steering, WAF blocking) are not tested, and 29% of targets did not complete a handshake (350 DNS failures, 644 unreachable), which may be partly vantage-related.
- **No mail result.** The residential ISP throttles outbound SMTP: 615 of 634 MX probes timed out on port 25 and a live re-test confirmed the block. SMTP needs a server vantage point and is left for the next round.
- **Host roles are heuristic.** They come from hostname labels. A "netbanking" host is a portal-style name and not a verified login endpoint.
- **Unattributed hosts.** 197 reachable hosts have no AS attribution (39.1% PQ). If most of them are CDN-fronted, the CDN share rises; the Indian-data-centre result is unaffected.
- **Certificate Transparency gaps.** crt.sh timed out or failed for 48 domains, which contribute only homepage hosts. CT also lists names that once had a certificate, so some hosts are parked or redirect-only.
- **Unresolved entities.** Ten entities had no resolvable host, mostly small PAs and PPIs with a wrong or absent domain. The entity-to-domain mapping is ours.
- **Entity coverage.** Secondary lists (TPAPs, government, financial infrastructure) are incomplete. Entities with many hosts are capped at 25, so large institutions are under-weighted at host level, which is why Table 9 is complemented by entity-level shares.
- **Hostname-based inference throughout.** A host passing the probe shows that the TLS terminator supports X25519MLKEM768, not that the application behind it, or a CDN-to-origin leg, does.

---

## 7 Hazard-Aware Mosca

### 7.1 Model

The model (`analysis/mosca_mc.py`) extends Mosca's inequality with a second clock. Data is recorded continuously over a ten-year horizon starting 2027-01-01 and must stay secret for *x* years (2, 5, 10 or 25). For each sector, configuration and scenario, 100,000 draws are taken of the following random times.

- **Z_q**, years to a CRQC: lognormal, GRI-mid (Section 5).
- **Z_c**, years until the PQ scheme in use suffers a first severe event: exponential with the scenario's late-life hazard λ_c (Section 4.2.2). Because the hazard is constant, the scheme's current age (nine years for ML-KEM) does not enter.
- **Y**, years until the sector deploys its PQ configuration: lognormal with the sector's median and σ (Table 11).
- **R**, years to replace a broken PQ scheme: lognormal with median 4 years (not agile) or 1 year (agile), σ = 0.5.

For data recorded at time *t* with lifetime *x*:

- If *t* < *Y*, the data is protected by classical cryptography alone and is exposed iff *Z_q* < *t* + *x*.
- If *t* ≥ *Y*, the configuration in force decides:
  - classical-only: exposed iff *Z_q* < *t* + *x*;
  - PQ-only: exposed iff the PQ scheme in use at *t* is broken before *t* + *x*;
  - classical+PQ: exposed iff both legs fail before *t* + *x*;
  - PQ+PQ: exposed iff both PQ legs fail before *t* + *x*;
  - classical+PQ+PQ: exposed iff all three legs fail before *t* + *x*.

Exposure is averaged over recording times on a half-year grid (0, 0.5, …, 10).

**Fresh-replacement rule.** When the PQ scheme in use breaks at time *Z*, it is replaced at *Z* + *R*. Data recorded after *Z* + *R* uses a fresh scheme whose own break time is drawn from the pooled *early-life* cumulative hazard of a newly public candidate (`fresh_scheme_cumhaz.json`; strong or all-severe to match the scenario), measured from its deployment at *Z* + *R*. Under the strong curve a fresh scheme has a 0.45 probability of a severe event in its first year. Beyond nine years the late-life constant applies. A replacement therefore cannot be broken before it is deployed, and it carries the infant hazard of Section 4.2.2, not the mature one. Only one replacement is modelled.

**Common-mode rule.** With probability ρ a shared mathematical failure takes both PQ legs at once (the second leg's first break time is set equal to the first's). Otherwise the legs are independent. Their replacements are drawn independently. We report ρ = 0 and ρ = 0.5.

**AI multiplier.** A multiplier scales both the late-life hazard and the fresh-replacement curve. The 2× and 6× rows are stress tests, not measurements: the 6× figure is an early-life ratio for unvetted designs, and nothing in the ledger measures AI acceleration for mature schemes (Section 8).

**Table 11.** Migration-clock inputs for the eight sectors modelled (`analysis/out/migration_fit.json`; levels from Section 6, full table and refit note in Table 10).

| sector | level now | rate used | Y median (y) | σ |
|---|---:|---|---:|---:|
| CDN-fronted web | 0.69 | k | 0.72 | 1.20 |
| India fintech / payment aggregator | 0.56 | k/2 | 1.75 | 1.07 |
| India private bank | 0.46 | k/2 | 1.98 | 1.01 |
| Global bank | 0.61 | k/2 | 1.65 | 1.09 |
| India central government | 0.22 | k/3 | 4.46 | 0.81 |
| India PSU bank | 0.15 | k/3 | 5.28 | 0.72 |
| India self-hosted | 0.08 | k/3 | 6.91 | 0.59 |
| India state government | 0.04 | k/3 | 8.86 | 0.48 |

*k* = 1.13 per year is the median logistic rate of two web-adoption series (4 and 3 points). The sector rates k/2 and k/3 are assumptions; the India levels are measured (Section 6) from one vantage point on one date, and are those of the first scan round (the final round changes the median Y by about 0.2 years or less, except state government: 8.9 → about 7.5 years). The global-bank level is not from our scan. *Y* is the time until a not-yet-migrated endpoint migrates, so the CDN row describes the laggard 10%, not the sector.

### 7.2 Results

Table 12 gives the point-estimate and upper-95% scenarios for 10-year secrecy (Figure 7, left and right panels). Table 13 shows how each configuration moves across the three hazard scenarios. None of these numbers is a forecast. Each is the exposure implied by a stated set of inputs, of which the PQ break hazard is the least certain.

**Table 12.** P(exposure), 10-year secrecy, data recorded 2027–2037; Z_q GRI-mid; no AI multiplier; not agile; ρ = 0. Cells show the point-estimate hazard (λ_c = 0.032/yr) / the upper-95% hazard (λ_c = 0.177/yr).

| sector | classical | PQ-only | classical+PQ | PQ+PQ | classical+PQ+PQ |
|---|---:|---:|---:|---:|---:|
| CDN-fronted web | 0.58 | 0.38 / 0.81 | 0.26 / 0.52 | 0.19 / 0.73 | 0.14 / 0.47 |
| India fintech / payment aggregator | 0.58 | 0.41 / 0.77 | 0.31 / 0.53 | 0.24 / 0.70 | 0.20 / 0.48 |
| India private bank | 0.58 | 0.41 / 0.76 | 0.31 / 0.53 | 0.24 / 0.69 | 0.21 / 0.49 |
| Global bank | 0.58 | 0.40 / 0.77 | 0.30 / 0.53 | 0.23 / 0.70 | 0.20 / 0.48 |
| India central government | 0.58 | 0.45 / 0.69 | 0.39 / 0.54 | 0.34 / 0.64 | 0.31 / 0.51 |
| India PSU bank | 0.58 | 0.47 / 0.68 | 0.41 / 0.55 | 0.36 / 0.63 | 0.34 / 0.52 |
| India self-hosted | 0.58 | 0.49 / 0.64 | 0.45 / 0.56 | 0.42 / 0.61 | 0.40 / 0.53 |
| India state government | 0.58 | 0.52 / 0.62 | 0.50 / 0.56 | 0.47 / 0.60 | 0.47 / 0.55 |

**Table 13.** Range of P(exposure) across the eight sectors, 10-year secrecy, ρ = 0, no AI multiplier, not agile, under three break-hazard scenarios.

| configuration | point (λ_c = 0.032) | upper 95% (λ_c = 0.177) | pooled all families (λ_c = 0.166) |
|---|---|---|---|
| classical-only | 0.58 | 0.58 | 0.58 |
| PQ-only | 0.38–0.52 | 0.62–0.81 | 0.62–0.82 |
| classical+PQ | 0.26–0.50 | 0.52–0.56 | 0.53–0.57 |
| PQ+PQ | 0.19–0.47 | 0.60–0.73 | 0.61–0.74 |
| classical+PQ+PQ | 0.14–0.47 | 0.47–0.55 | 0.48–0.56 |

Three results follow.

**(a) At the point estimate, hybrids help fast movers and barely help slow ones.** For CDN-fronted services, classical+PQ cuts exposure from 0.38 (PQ-only) to 0.26, about 1.5×, and the triple configuration to 0.14, about 2.7×. For self-hosted origins the same reductions are 1.09× and 1.23×. The difference is migration delay. A sector with a multi-year median Y records most of its 2027–2037 data under classical cryptography alone, and no choice of algorithm protects data recorded before deployment. Across sectors classical+PQ exposure runs from 0.26 to 0.50, while within the slowest sector (state governments) the five configurations span only 0.47–0.58. Once Y is a few years, migration delay dominates algorithm choice. This holds whatever the exact value of Y, so it does not depend on the assumed rate ratios k/2 and k/3 of Table 11, although the sector medians do. Crypto-agility (a 1-year rather than 4-year replacement) changes PQ-only exposure by 0.4–1.5 percentage points for 10-year data at the point estimate. Across all sectors, lifetimes and configurations the gain is at most 2.1 points at the point estimate and 8.1 points at the upper-95% hazard. The exposure that matters sits in data that has already been recorded.

**(b) Inside the confidence interval, a lone PQ scheme can be a worse ten-year bet than classical cryptography; hybrids containing a classical leg are not.** At the upper end of the structured-lattice interval (λ_c = 0.177), which the ledger cannot yet exclude, PQ-only exposure exceeds classical-only exposure in every sector (0.62–0.81 against 0.58). So does PQ+PQ without a classical leg (0.60–0.73). Classical+PQ (0.52–0.56) and classical+PQ+PQ (0.47–0.55) stay below classical-only. The pooled all-family scenario gives the same ordering. Two qualifications matter.

- The robustness of classical-containing hybrids is partly structural. Under the model an AND of legs can never be more exposed than its classical leg. The data add the magnitudes and the finding that PQ-only and PQ+PQ cross above classical-only within the interval.
- The crossing is driven in part by an asymmetry in event definitions. The PQ leg fails at a severe cryptanalytic event, which may fall well short of decrypting recorded traffic. The classical leg fails only when a CRQC exists. Section 8 discusses this.

The defensible reading is narrow. The present ledger cannot rule out a break hazard at which deploying a single PQ KEM alone is worse for ten-year data than staying classical, and among the configurations modelled only those that keep a classical leg are no worse than classical-only across the whole interval. This is a quantitative version of the advice to combine PQ with established cryptography [CIRG26]; it does not show that ML-KEM is weak.

**(c) PQ+PQ diversity is worth little once failures are correlated, and the model is generous to it.** At ρ = 0, adding a second PQ leg cuts CDN exposure from 0.38 (PQ-only) to 0.19, but at ρ = 0.5 the reduction is only to 0.28. Classical+PQ+PQ moves from 0.14 to 0.20 between ρ = 0 and ρ = 0.5. Both PQ legs are drawn from the structured-lattice hazard, so the second leg is as robust as the first. A second leg from the code-based family, whose five-year Kaplan–Meier probability of a severe event is 0.92, would make diversity look worse. Z_q is also independent of the PQ legs, whereas the 2026 quantum algorithms for structured lattices [AnthropicLattice26] are a mechanism, however distant from practice, by which a lattice leg could fail when a CRQC arrives.

**AI stress test.** Applying the 6× early-life ratio to a mature scheme, which is an assumption and not a measurement, raises PQ-only exposure at the point hazard to 0.63–0.86. Classical+PQ rises to 0.55–0.58, still at or below classical-only. At 2×, PQ-only exposure (0.57–0.59) is indistinguishable from classical-only. Under the upper-95% hazard combined with 6×, the PQ leg almost surely fails and the classical+PQ hybrid falls back to exactly the classical exposure (0.58), which is the intended failure mode of a hybrid.

**Implications.** For regulators whose sectors migrate slowly (the India state-government, self-hosted, public-sector-bank and central-government rows, with median Y of 4.5 to 8.9 years), the model's message is about Y, not about algorithms. Every year of delay adds a year of recorded data protected only by classical cryptography, and neither hybrids nor agility recover it. For sectors that already deploy, the classical+PQ hybrids now standard in TLS (X25519MLKEM768) are the configuration that stays no worse than classical-only across the hazard interval. Retiring the classical leg is the decision the ledger cannot yet support. For standardisation bodies, the value of a second PQ family depends on how correlated its failures are with the first family's, a quantity the ledger can begin to estimate (Section 8) but which we have not yet measured.

---

## 8 Limitations

**The cohort contrast is not identified as an AI effect.** The 2–5× early-life ratio confounds AI capability with:

- submission maturity, for which there is no quality covariate (proof present, team track record, implementation maturity);
- an organised scrutiny campaign around a dedicated tracker, for which there is no attention covariate (analysts or findings per scheme);
- prospective versus retrospective ascertainment;
- different time-origin conventions;
- a burst that may have been prepared before publication.

The NGCC rate depends on a single compilation (`eprint:2026/3132`, without which it falls to 1.21 per scheme-year) and on four author groups. The comparator cohorts are small (KpqC has two early events). Under the strong definition the contrast with the additional signatures is no longer distinguishable from 1 (1.69 [0.90–3.36]).

**Ascertainment and ledger quality.** Recall was not audited. The verification sample measures precision on rows already in the ledger, and its NGCC stratum covers 15 of 135 severe rows. Minor and early findings against obscure 2017 candidates, and KpqC discussion in Korean or in paginated-away bulletin threads, are likelier to be missing than tracker-recorded NGCC findings, which biases the contrast in the direction of the headline. NGCC findings after the tracker report's 2026-11-20 cutoff (about 170 records) are not ingested, which biases it the other way. The systematic NGCC problems found in verification are fixed only for the four sampled rows: secondary-source citation, rediscoveries recorded as events, over-wide scope, and the dating of some events by ePrint rather than the earlier disclosure. The κ of 0.89 holds only for the merged severe set, because the theoretical-break/category-drop boundary is coded inconsistently across slices. The Bernstein reconciliation checks recall of known breaks for one cohort only, and not their dates.

**AI attribution.** `discoverer` records whether a credit line mentions AI, not whether AI was necessary. Most NGCC first events are by expert cryptanalysts working with AI tools. Parallel discovery happens: HAWK was also broken by a human route two days after the AI-assisted disclosure, and one NGCC flaw was credited to another finder five days before the ePrint that the ledger dates it by. Under a first-finder rule such cases flip labels on a few days' difference. One sampled NGCC row was coded AI-assisted against its primary credit. A three-level recoding (AI-autonomous, human-led with AI tools, human) and an independent-rediscovery flag are not yet done.

**Late-life hazard.** The structured-lattice estimate rests on one event (HAWK). That event is a module-LIP signature rather than an MLWE/MSIS KEM, comes from the AI era, and was found by the method whose effect the AI multiplier is meant to model, so the 6× stress test partly double-counts it. A signature break does not decrypt recorded traffic, so HAWK serves only as a proxy for the hazard of an algebraically structured lattice design. For MLWE/MSIS schemes there are no observed late events, and the effective sample is about three schemes. We report scenarios at the point estimate and the upper bound instead of using a prior (Jeffreys, or a hierarchical model borrowing strength from all lattices), which remains to be done. Retracted claims are matched by text, not by an explicit foreign key.

**Event definition versus exposure.** A severe event, even under the strong definition, includes theoretical breaks of unknown cost and category drops to just below 2^128. Neither decrypts traffic. The classical leg, by contrast, fails only at a CRQC. This asymmetry favours classical-only in Section 7. A "decryption-relevant" PQ event definition (practical, or below about 2^100 for the deployed set) has not been run.

**Statistical method.** Schemes are treated as independent, but events cluster by attacker and paper (one ePrint set eight NGCC first events), so Kaplan–Meier and Cox intervals are anti-conservative. Cluster-robust and cluster-bootstrap intervals are not yet computed. Many contrasts were examined without a pre-registered primary contrast or Holm adjustment, so only those reported above as surviving several definitions should be read as findings. Proportional hazards fail for several covariates. Censoring at elimination is plausibly informative; a competing-risks analysis (Aalen–Johansen, Fine–Gray) with elimination as a competing event is not yet done. The ±30-day time-origin sensitivity for KpqC and the additional signatures was not re-run after the correction of Section 4.2, so the robustness of those two cohorts to their own origin dates is unverified.

**Model structure.** The following model choices are unverified simplifications:

- Z_q and Z_c are independent.
- Common mode acts only between the two PQ legs, through a single parameter ρ that is not estimated from the ledger (the share of first events shared across families by one paper or day would give a first estimate).
- Both PQ legs carry the structured-lattice hazard.
- Only one replacement is modelled.
- Only the GRI-mid quantum scenario has been run.

**Migration clock.** The Y distributions in Section 7 are mostly assumption:

- *k* is fitted to series of four and three points.
- The sector rates k/2 and k/3 are asserted.
- The India levels are measured (Section 6), but the fit used the first scan round; the final round changes the median Y by about 0.2 years or less except for state government (8.9 → about 7.5 years), and the Monte Carlo has not been re-run with the refit.
- Units differ across sectors.
- The logistic assumes eventual full adoption.
- PQ-only is not a configuration the fast sectors actually deploy.

The levels use a single unit of analysis (reachable hosts) from a single vantage point on a single date; an adoption rate needs repeated rounds, which is what turns *k*/2 and *k*/3 from assertions into measurements.

**Mail and the scan vantage point.** SMTP could not be measured: 615 of 634 MX probes timed out on port 25, and a live re-test confirmed that the residential ISP throttles outbound SMTP. The mail leg of the migration clock is therefore unobserved and left for a round from a server vantage point. The same vantage point may explain part of the 29% of HTTPS targets that did not complete a handshake.

**Quantum clock.** The frontier fit has six hand-selected points that mix surface-code and QLDPC architectures, and its trend-crossing years are artefacts of an assumed capability doubling time and a physically implausible floor (Section 5). The RSA-2048 series is the wrong primitive for TLS key exchange, and the ECC-256 series is not fitted.

---

## 9 Conclusion

Migration guidance treats the quantum computer as the only clock and the replacement algorithm as fixed. The PQ Cryptanalysis Ledger lets the second assumption be measured instead.

Across 211 public post-quantum candidates, about half suffered a severe cryptanalytic result within their first year, with code-based and multivariate designs faring worst (Cox hazard ratios 2.2 and 2.6 relative to structured lattices). After the first year the hazard is roughly flat rather than steadily falling. In 2026's NGCC process, where AI-assisted analysis was organised at scale, candidates broke 2–5 times faster in their first 78 days than in any earlier process, an effect we can measure but cannot separate from submission maturity, the intensity and organisation of scrutiny, and how events were recorded. For the deployed lattice standards the record is short and reassuring but statistically thin: no late severe event against an MLWE/MSIS scheme, one late event against a structured lattice (HAWK, found with AI assistance), and a confidence interval wide enough to contain hazards at which a lone PQ scheme is a worse ten-year choice than classical cryptography. The completed estimator history (55 commits, 7,051 runs) shows a small, step-wise erosion of the claimed margin (3.3 bits of core-SVP for ML-KEM-512 and 13.5 for ML-KEM-1024 between the 2018 and 2026 estimators), not a break.

Combining the two clocks with sector migration distributions gives two results that hold across the scenarios we ran. First, configurations that keep a classical leg alongside PQ are never worse than classical-only across the hazard interval, whereas PQ-only and PQ+PQ are not. Second, for sectors whose migration takes more than a few years, delay dominates algorithm choice and agility. The measurement shows where those sectors are: only 6.2% of India's state and UT government hosts and 2.4% of hosts in Indian data centres (0 of 57 on NIC) negotiate PQ key exchange, against 70.6% behind a CDN or cloud provider (98.2% where Cloudflare terminates TLS), which puts the median state-government endpoint's migration between seven and a half and nine years out. Both are scenario results, conditional on stated inputs, and the limitations above say which inputs are weakest. The ledger, estimator history, Monte Carlo and scan aggregates are released so that each can be replaced by better data as it arrives.

---

## Appendix: Numbers used

All paths are relative to the repository root. "[review]" marks a figure recomputed in the adversarial review (`notes/04-review-critique.md`, scripts in the review session's scratchpad, not the repository); "derived" marks arithmetic on the cited file.

| number(s) | used in | source |
|---|---|---|
| 246 schemes (211 KEM/SIG, 35 hash); 1,102 event rows | 3.3 | `data/ledger/VALIDATION.md`; `analysis/out/ledger_descriptives.md` |
| Event rows by process × class (Table 1); 325 severe-class rows (115 + 104 + 106) | 3.3 | `analysis/out/ledger_descriptives.md` |
| 508 AI-credited rows; 245 implementation and 94 structural-flaw AI rows | 3.3 | `ledger_descriptives.md`; `data/ledger/VALIDATION.md` |
| 243 severe rows after filters; 84 AI-credited, all in 2026 (82 NGCC, 2 ADDSIG) | 3.3 | `analysis/out/ledger_descriptives.md` |
| 120 first events; median 12 d; 87% within 365 d; cohort medians/IQR 110 (15–601), 8 (1–202), 226 (126–247), 7 (5–11) d; within 7 d 56/43/17/0% | 3.3 | `analysis/out/ledger_descriptives.md` |
| NGCC first events AI-only 42/50, any AI 43/50; ADDSIG 1/23; NIST-PQC 0/35; KpqC 0/12 | 3.3, 4.2.3 | `analysis/out/ledger_descriptives.md` |
| Verification 52/15 rows; existence 52/52; date 49/52; scope 47/52; discoverer 51/52; schemes 14/15; κ 0.67 / 0.89; agree+minor 92% / NGCC 80% (3 of 15 disagree) | 3.3, 8 | `data/ledger/VERIFICATION.md` §3; `data/ledger/CORRECTIONS.md` |
| NGCC verification covers 15 of 135 severe rows | 3.3, 8 | `data/ledger/VERIFICATION.md` §6 |
| KM P(1 y) pooled 0.53; Table 2 values; log-rank p 0.0077 (group), 0.0052 (family) | 4.2.1 | `analysis/out/survival_tables.md` |
| Cox HRs, CIs, p (Table 3); PH test p (code 0.019, multivariate 0.016, KpqC 0.007, ADDSIG 0.047, NGCC 0.50) | 4.2.1 | `analysis/out/survival_tables.md` |
| Strong-definition Cox: code 1.86 [1.13–3.08], multivariate 2.16 [1.18–3.94] | 4.2.1 | `analysis/out/survival_tables_strong.md` |
| Stratified Cox: code 2.20 [1.39–3.48]; multivariate 3.02 [1.69–5.39]; other 4.08 [1.90–8.77]; unstructured lattice 1.67 [0.81–3.44]; braid p = 0.065 | 4.2.1 | `analysis/out/survival_tables.md` (stratified block) |
| Conditional P(next 1 y) (Table 4) | 4.2.2 | `survival_tables.md`, `_strict.md`, `_strong.md`, `_humanonly.md` |
| 49 of 109 departures censored without event; 3 NIST-PQC post-elimination events | 4.2.2 | [review] §1 #1 |
| Late-life rates, events, scheme-years, CIs (Table 5); HAWK age 3.03 y | 4.2.2 | `analysis/out/late_life.md` |
| Kyber/Dilithium/Falcon ≈ 21 of ~31 scheme-years | 4.2.2 | `notes/03-key-results-running.md`; [review] §1 #4 |
| HAWK first valid event 2026-07-28, LLM-assisted; retracted claim 2026-06-25 / 2026-06-30 | 4.2, 4.2.2 | `notes/03-key-results-running.md`; [review] §0.2 |
| 78-day counts, scheme-years, rates, exact CIs (Table 6) | 4.2.3 | `analysis/out/rate_ratios_78d.md` (also `survival_tables*.md`, same-window table) |
| Rate ratios 2.24 [1.23–4.29], 4.68 [2.59–8.98], 9.69 [2.55–82.2], pooled 3.85 [2.42–6.20] | 4.2.3, 9 | `analysis/out/rate_ratios_78d.md` |
| Strict ratios 1.99 [1.09–3.82], 4.16 [2.29–8.01]; strong 1.69 [0.90–3.36], 3.47 [1.85–6.88]; AI-removed vs pooled 0.55 [0.27–1.08], NGCC 0.83 [0.44–1.42] | 4.2.3, 8 | `analysis/out/rate_ratios_78d.md` |
| 78-d Cox NGCC HR 3.57 [2.16–5.90] | 4.2.3 | `analysis/out/rate_ratios_78d.md` |
| Full-follow-up Cox NGCC 3.83 [2.39–6.15] | 4.2.3 | `analysis/out/survival_tables.md` |
| Strict removes 2 of 50 NGCC events (48 vs 50) | 4.2.3 | `analysis/out/survival_tables_strict.md` |
| Practical-only 1.95 / 1.10 / 0.69 | 4.2.3 | [review] §1 #1; `notes/03-key-results-running.md` |
| NGCC origin −30 d: 5.76 → 3.91 | 4.2.3 | [review] §1 #1; `notes/03-key-results-running.md` |
| Submission-origin 90-d rates 1.42 / 1.75 / 1.01 / 0.50 | 4.2.3 | `analysis/out/survival_tables_all_originsub.md` |
| 46 of 57 first-event rows cite 2026/3132; drop it → 18 events, 1.21/yr; drop Saarinen 4.34; Xiong–Wang 4.20; 2026/2232 5.36; four groups 37 of 50 | 4.2.3, 8 | [review] §0.1, §2 item 4; `notes/03-key-results-running.md` |
| 28 of 50 NGCC events within 7 d; six on 2026-09-21; ADDSIG 10 of 23 within 7 d | 4.2.3 | [review] §1 #1 (28/50 also consistent with 56% in `ledger_descriptives.md`) |
| Kyber-512 ADPS16 2^118.8 (β 407, 2018) → 2^115.5 (β 395, 2026-11-27); usvp 2^118.6 (β 406); MATZOV 2^139.7; ChaLoy21 2^102.8; 2017-07 artefact 2^142.7 | 4.3 | `data/estimator/README.md` "Headline numbers"/caveats; `data/estimator/summary_tables.md` lines 69, 132 |
| 55 estimator commits (35 `lattice-estimator` 2021-10 to 2026-11, 20 `lwe-estimator` 2017-07 to 2022-05); 7,051 runs; 142 failures (34 + 78 + 30); 900 s timeout | 4.3 | `data/estimator/HEADLINE.md`; `data/estimator/README.md` |
| Table 7: ADPS16 classical 2018 → 2026 values and bits lost (3.3, 7.6, 13.5, 1.5, 2.0, 6.9) | 4.3 | `data/estimator/HEADLINE.md` |
| Table 7: ADPS16 quantum bits lost (1.9, 5.1, 10.2, 1.1, 1.2, 5.0); MATZOV 2022 → 2026 bits lost (0.7, 4.6, 8.8, 0.1, 0.0, 4.0) | 4.3 | `data/estimator/HEADLINE.md` |
| Kyber-512 minimum 2^118.5 through 2023, 2^115.4 at 2024-02-25 commit (step) | 4.3 | `data/estimator/summary_tables.md` (per-year minima) |
| Erosion ≈ 0.4–1.7 bits/yr (ML-KEM), ≈ 0.2–0.9 bits/yr (ML-DSA), classical core-SVP over eight years; GAUGE 9.79 bits/yr | 4.3, 9 | derived from `HEADLINE.md` (3.3/8 to 13.5/8; 1.5/8 to 6.9/8); `notes/03-key-results-running.md` |
| RSA-2048 frontier rows (Table 8) | 5 | `data/quantum/rsa2048_frontier.csv` |
| Slope −0.264 dex/yr (1.84×/yr), residual sd 0.32 dex; crossing years 2032.8–2061.7 | 5 | `analysis/out/quantum_fit.md` |
| Slope SE 0.035 dex/yr; ~2,400 physical qubits by 2035; 2,000-qubit floor | 5, 8 | [review] §1 #10; `notes/03-key-results-running.md` |
| 10^9 / 381,000 ≈ 2,600× | 5 | derived from `rsa2048_frontier.csv` |
| Helios 98 qubits, 48 error-corrected logical; Willow 105; 6,100-atom array | 5 | `data/quantum/hardware_milestones.csv` (HM12, HM14, HM07, HM09) |
| GRI-mid 0.35 / 0.75; optimistic 0.15 / 0.50; pessimistic 0.50 / 0.90 | 5, 7 | `analysis/out/quantum_fit.json`, `quantum_fit.md` |
| Classical exposure 0.195 / 0.344 / 0.579 / 0.90 (x = 2/5/10/25) | 5 | `analysis/out/mosca_mc_strong_point.csv` |
| MC parameters: N = 100,000, horizon 10 y, half-year grid, R medians 4 y / 1 y, σ 0.5, ρ rule, fresh-replacement rule | 7.1 | `analysis/mosca_mc.py` (docstring, PARAMS, `simulate`, `draw_fresh`) |
| Fresh-scheme first-year P = 1 − exp(−0.603) = 0.45 | 7.1 | derived from `analysis/out/fresh_scheme_cumhaz.json` ("strong", age 1.0) |
| λ_c = 0.0318 / 0.1771 / 0.1656 | 4.2.2, 7 | `analysis/out/late_life_hazard.json` |
| India scan: 3,399 targets, 2,405 reachable, 350 DNS fail, 644 unreachable; sector, sub-category, role, hosting-class, provider, entity, HTTP/3, SecP256r1MLKEM768, certificate counts (Table 9, Section 6.2–6.3) | 6 | `analysis/out/india_summary.md`; `notes/03-key-results-running.md` v3.2 |
| ASN attribution 2,875 / 3,399 | 6.1 | `notes/03-key-results-running.md` v3.2 |
| TLS 1.2-only all hosts 16.3% (392 / 2,405) | 6.2 | derived from `india_summary.md` (notes say "~15%") |
| MX: 615 / 634 timeouts; ISP SMTP throttling | 6.2, 6.5, 8 | `notes/03-key-results-running.md` v3.2 (`india_summary.md` lists 638 MX hosts, 0 reachable) |
| 48 CT-gap domains; 10 unresolved entities; ~580 entities | 6.1, 6.5 | `data/targets/README.md` |
| Refit Y medians (state 8.9 → ~7.5 y; others ≤ ~0.2 y) | 6.4, 7.1, 8 | `notes/03-key-results-running.md` v3.2; reconstruction of the logistic fit in the consistency pass |
| Sector levels, k = 1.13, Y medians and σ (Tables 10, 11) | 6.4, 7.1 | `analysis/out/migration_fit.md`, `migration_fit.json` |
| Table 12 (ρ = 0) | 7.2 | `analysis/out/mosca_mc_strong_point.csv` / `.md` |
| Table 12 (ρ = 0.5) | 7.2 | `analysis/out/mosca_mc_strong_point_rho0.5.csv` / `.md` |
| Table 13 ranges; upper-95% PQ-only 0.62–0.81, classical+PQ 0.52–0.56, triple 0.47–0.55 | 7.2 | `mosca_mc_strong_point.csv`, `mosca_mc_strong_upper95.csv`, `mosca_mc_pooled_all_families.csv` |
| Hybrid gain ratios 1.5× / 2.7× (CDN), 1.09× / 1.23× (self-hosted) | 7.2 | derived from Table 12 |
| Agility: 0.4–1.5 pts (x = 10, PQ-only, point); max 2.1 pts (point), 8.1 pts (upper 95%) | 7.2 | derived from `mosca_mc_strong_point.csv`, `mosca_mc_strong_upper95.csv` (agile vs not-agile rows) |
| AI 6×: PQ-only 0.63–0.86, classical+PQ 0.55–0.58; 2×: PQ-only 0.57–0.59; upper-95% × 6×: classical+PQ 0.58 | 7.2 | `mosca_mc_strong_point.csv`, `mosca_mc_strong_upper95.csv` |
| Code-based KM P(5 y) 0.92 | 7.2 | `analysis/out/survival_tables.md` |
| ~170 post-cutoff tracker records not ingested | 8 | `paper/draft_front.md` §3.2 |

**Departures from `notes/03-key-results-running.md` (v3).** Each was checked against the current output files:

1. *NGCC vs NIST-PQC rate ratio.* v3 gives 5.0 [2.7–9.8], the review's figure computed before HILA5 was restored (NIST-PQC n = 68). On the corrected tables (n = 69, 15 events) the ratio is 4.68 [2.59–8.98]. The NGCC vs ADDSIG ratio (2.24 [1.23–4.29]) is unchanged. The headline "2–5×" stands.
2. *78-day Cox.* v3/review give 3.73 [2.25–6.18] (pre-correction); the corrected run gives 3.57 [2.16–5.90].
3. *Conditional survival.* v3 gives 0.52 / 0.18 / 0.22 / 0.25. The current `survival_tables.md` gives 0.531 / 0.184 / 0.168 / 0.25; the draft uses the file. The qualitative reading ("roughly flat after year 1") is unchanged.
4. *Agility.* v3 says "1–4 points" and v3.1 "0.7–1.5 (point), 0.8–2.6 (upper 95%)", both computed over an earlier sector set. For 10-year data, PQ-only, across the eight sectors of Table 12 the current MC files give 0.4–1.5 points (point estimate) and 0.3–2.6 (upper 95%); across all lifetimes and configurations the maximum is 2.1 points (point) and 8.1 (upper 95%).
6. *India levels.* All Section 6 numbers are the final v3.2 scan (3,399 targets); the interim round (3,007 targets, 2,151 reachable, 49.2% PQ) is superseded. The migration fit still uses first-round levels (see Table 10 note).
7. *Table 12, self-hosted PQ-only at the upper-95% hazard.* The notes print 0.65; the CSV value is 0.6449, so 0.64.
5. *Strong-definition cohort ratio* (not in v3): NGCC vs ADDSIG 1.69 [0.90–3.36] includes 1; stated in 4.2.3 and Section 8.
