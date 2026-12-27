# Two Clocks: An Empirical Hazard Model for Post-Quantum Migration

Karan Prasad · Obvix Labs Private Limited

Preprint v2.8, 27 December 2026

## Abstract

Migration guidance for post-quantum (PQ) cryptography treats the quantum computer as the only clock and the replacement algorithms as fixed. We measure the second clock. The PQ Cryptanalysis Ledger records 1,299 dated, sourced security events against 250 candidates from four public processes (NIST PQC 2017, NIST additional signatures 2023, Korea's KpqC 2022, China's NGCC 2026). Survival analysis of the 215 key-encapsulation and signature candidates shows that 55% suffer a severe cryptanalytic result within a year of public release (95% CI 43–64%, clustered by attacker), and 41% a strong one (practical, or below 2^128). Code-based and multivariate designs fail 2.0× and 2.1× faster than structured lattices; the code-based excess survives standardising for how new each design's assumption was, the multivariate one does not. Late in life, structured lattices show one strong event (HAWK, first reported with AI assistance) in 34 scheme-years. In the AI-era NGCC cohort, candidates were 3.1× as likely as NIST-2017 candidates to suffer a severe result in their first 78 days, and the novelty of their assumptions does not account for the difference. That comparison is one of many. Coded the same way, six earlier competitions for symmetric primitives (AES 1998 to NIST lightweight 2019) saw between 0% and 39% of their candidates hit within 78 days; over all nine human-era competitions the pooled rate is 24% (90 of 368 candidates) and the nine rates average 22%, against NIST 2017's own 21%, and NGCC's rate is 2.6× the pooled one (attacker-clustered 1.6–3.6) and 1.6× that of SHA-3, the highest. NGCC's own hash-function track was hit no faster than SHA-3's candidates were (0.95×), and with the competition as the unit NGCC is not an outlier among the nine (p = 0.18). NGCC's rate is the highest of the ten cohorts, but how far above the human-era range it lies depends on the comparator and on treating findings by the same few attackers as linked. With attack costs coded for every severe NGCC finding, the excess is 2.1× for strong results and 1.7× for practical breaks; both intervals include 1 once attackers are clustered. Every candidate recorded as unbroken was then searched for missed results: a pre-registered random sample of 39 found four (10%, 95% CI 3–24%), and a census of the other 49 found two, one of them a practical break of submitted qTESLA parameters (2019). All six are corrected. Submission-time features rank candidates by risk better than family alone (AUC 0.80 against 0.58; paired difference 0.22 [0.02–0.41]), but their probabilities do not transfer between processes. Apart from decryption-failure attacks and two broad technique labels, no attack on an underlying hard problem links lattices to another family. A scan of 3,399 hosts in India's banking, payments and government infrastructure finds PQ key exchange on 70.6% of CDN/cloud-hosted hosts but 2.4% in Indian data centres, and 6.2% for state governments. In a hazard-aware Mosca model, a lone PQ scheme is less exposed than classical cryptography on average but more exposed in 15–21% of plausible worlds; hybrids that keep a classical leg cannot be more exposed by construction, and their advantage shrinks to a few points for slow-migrating sectors, where migration delay dominates algorithm choice. After the data were fixed, eleven further questions were pre-registered and tested; none yields a result that should change a decision. Eight were inconclusive, and two passed their tests and were then narrowed or broken by adversarial review. One passed its test and failed the measurement check fixed beside it: the feature versions 2.2 and 2.3 relied on, whether a submission claims a security proof, had not been coded reliably. The seventh re-measured it with two blind readers of all 215 specifications (κ = 0.92): candidates whose specification states full-scheme security had a third of the hazard of a break of their core mathematics (0.37; 0.18–0.77 at the corrected level), but an adversarial re-analysis showed that most of this is design family (0.78 within family, interval including 1), so the statement is not shown to tell a selection body anything the family does not (Appendix J). Data and code are released.

**Keywords:** post-quantum cryptography, cryptanalysis, survival analysis, Mosca's inequality, hybrid key exchange, AI-assisted cryptanalysis, Internet measurement, India

## 1 Introduction

Mosca's inequality [Mosca15] decides when public-key cryptography must be replaced. If data must stay secret for *x* years, migration takes *y* years and a cryptographically relevant quantum computer (CRQC) arrives in *z* years, then *x* + *y* > *z* means data encrypted today will be readable while it still matters. The inequality underlies NIST IR 8547 [NISTIR8547], CNSA 2.0 and most national guidance [Baradziej26]. It has two unstated assumptions: *z* is the only clock, so the replacement algorithms are fixed and safe; and *y* is a planning parameter, not a measured quantity.

2026 strained both. Comparable physical-qubit estimates for factoring RSA-2048 fell from about 10^9 in 2012 [Fowler12] to 381,000 [Pinnacle26]. HAWK, a third-round lattice signature in NIST's additional-signature process, was withdrawn after an AI-assisted attack cut HAWK-256 from 2^64 to 2^38 [HAWKBreak26, AnthropicFRT26]; a human route to a related result followed two days later. AI-discovered quasi-polynomial quantum algorithms for Module-LWE over power-of-two cyclotomics were posted with a Lean formalisation [AnthropicLattice26]. They apply only at ring degree 2^29 and above and affect no deployed parameter set [CIRG26]. Policy moved anyway: a joint ONCD/NSA/CISA statement [JointStatement26], and Cloudflare pulling its fully-PQ target from 2029 to 2027 [Cloudflare26].

These are anecdotes. Migration policy needs the base rate they come from: how often a PQ candidate suffers a serious cryptanalytic event, how that depends on family and age, and whether it changed when cryptanalysis became partly automated. Bernstein's tally of NIST round 1 [Bernstein23] is undated and covers two rounds. The only survival analysis [GAUGE26] rests on ten breaks among 22 hand-picked assumptions. Scenario models describe their PQ-break couplings as "chosen rather than measured" [Grover26].

We treat this as a measurement problem. Our contributions are:

1. **The PQ Cryptanalysis Ledger** (Section 3): every public security event against every complete candidate in four processes, dated to first disclosure, with source, class, scope, cost and discoverer, and a pre-specified audit of what it misses.
2. **Empirical break hazards** (Section 4): by family, structure, age and process, with censoring at non-security elimination, competing-risks and attacker-clustered intervals, and a same-window comparison of the AI-era NGCC cohort with earlier processes under four event definitions, with and without standardising for coded submission maturity. A pre-registered test asks whether submission-time features predict breaks.
3. **A test of cross-family common mode** (Section 5): every severe event coded by attack technique, to ask whether techniques that break one family break another. Every quantitative treatment of hybrids so far assumes this with elicited numbers.
4. **A measured migration level** (Section 6): PQ key exchange across India's regulated financial and government infrastructure, attributed to who terminates TLS. One scan explains why published figures for India disagree.
5. **A hazard-aware Mosca model** (Section 7): the measured hazard with its posterior uncertainty, three quantum-timeline scenarios and sector migration scenarios, used to price classical+PQ hybrids, PQ+PQ diversity and crypto-agility.

Three things we do not claim. We do not claim that AI capability explains the NGCC cohort difference. We do not claim that ML-KEM is weak. And the model's outputs are scenario surfaces, not forecasts. An earlier version of this preprint overstated three results; Appendix I lists every change made after a simulated external review, and the changes in this version.

## 2 Background and Related Work

**Families and processes.** PQ candidates are grouped by hard problem: *lattice* (LWE, LWR, SIS, NTRU), split here into *structured* (module, ring, NTRU) and *unstructured*; *code-based*; *multivariate*; *isogeny*; *hash-based*; *symmetric* (MPC-in-the-head); and a residual *other*. NIST posted 69 complete round-1 submissions on 2017-12-21. It standardised ML-KEM, ML-DSA and SLH-DSA in 2024 and HQC in 2025 [NISTIR8413, NISTIR8545]. Its additional-signature call posted 40 candidates on 2023-07-17 [NISTIR8528, NISTIR8610]. KpqC announced 16 candidates at the end of 2022 [KpqC]. NGCC published 84 public-key candidates and 35 hash functions on 2026-09-20 [NGCC-ICCS26]. It is the first process to open after capable AI cryptanalysis became common, and it drew organised AI-assisted campaigns with a dated public tracker [NGCC-TR2, NGCC-XW26, MechCrypto26].

**Migration-timing models.** Mosca's inequality and its descendants treat the quantum computer as the only clock [Baradziej26]. Shaw's competing-risks model [Shaw26] sets the quantum term to zero once an asset has migrated, so a deployed PQ scheme carries no residual hazard. Grover et al. [Grover26] derive P(ML-KEM broken by *t*) from chosen couplings. Post-AI Cryptography [PostAI26] and GAUGE [GAUGE26] give closed forms for hybrid failure with illustrative or elicited inputs. No prior model fits a PQ break hazard to data or combines one with measured deployment.

**Failure rates of designs.** Bernstein [Bernstein20] defines the probability that a break is published within a given number of months of a proposal and gives one data point, five of the fifteen AES submissions within twelve months. He later [Bernstein23] finds 33 of 69 NIST round-1 submissions broken and shows NIST's round-2 selection did no better than chance at excluding later failures. GAUGE [GAUGE26] fits survival curves to 22 assumption generations whose clock starts at invention. Potvin [Potvin26] fits a pre-registered Kaplan–Meier curve to 67 deployed units (a primitive at one parameter set) clocked from first standardisation, 17 of them with an executed public practical break. Our unit is every candidate in a defined process, clocked from public release. That gives a defined risk set, covariates and an order of magnitude more events. EPSS [EPSS23] predicts software exploitation from disclosure-time features; we found no equivalent for cryptographic designs.

**Hybrids and diversity.** A combiner is secure if any component is [Bindel18], which says nothing about how often both components fail. The case for combining PQ families is made qualitatively [CIRG26, AnthropicOpenAI26]. Quantitative treatments use elicited or illustrative shared-cause parameters: GAUGE elicits 0.1 between lattice and McEliece assumptions [GAUGE26, PostAI26, Alotaibi26].

**AI-assisted cryptanalysis.** CryptanalysisBench [CryptBench26] finds frontier models solving most tasks that have a known practical break within two hours, but finding only two design-level breaks of full-strength schemes without one. HAWK [HAWKBreak26, AnthropicFRT26] is the first late-round break first reported with AI assistance. On NGCC, 244 of 556 tracker findings in two months carry AI-assisted primary credit [NGCC-TR2].

**Deployment measurement.** PQ key exchange spreads through providers. In a 684k-domain panel, 93.9% of PQ-capable endpoints inherit PQ from a CDN or cloud, with India near 40% and Indian government under 7% [MindTheGap26]. Provider predicts support better than sector in the UK [UKSectors26]. Of the world's top-100 banks' hosts, 101 of 110 CDN-fronted hosts are PQ-capable against 4 of 68 on banks' own networks [PQSecBanks26]. Censys puts India at 31.2% of TLS services [Censys26].

## 3 The PQ Cryptanalysis Ledger

**Population.** The ledger has one row per candidate (`schemes.csv`) and one row per security-relevant event (`attacks.csv`). The population is every complete submission accepted into the four processes. Schemes that merged mid-process keep their round-1 rows up to the merge. The merged scheme (NTRU, Round5, LEDAcrypt and ROLLO in NIST PQC; Mirath in the additional signatures; SMAUG-T in KpqC) is a separate unit from the merge date, so pre-merge candidates are not credited with the merged scheme's survival. The 35 NGCC hash functions are recorded but excluded from the analysis, which leaves 215 key-encapsulation (KEM) and signature candidates.

**Events.** Each event row records date, source, authors, class, scope (all, some or one parameter set, or a non-submitted *variant*), claimed and post-attack bits where known, whether the attack was demonstrated, and discoverer: human, ML-assisted or LLM-assisted, by the source's credit line. The event date is the first public disclosure (forum post, ePrint "received", arXiv v1). There are eight classes. A **severe** event is one of the first three, with scope other than *variant*:
- `break-practical`: key, plaintext or forgery recovered for a proposed parameter set;
- `break-theoretical`: an attack below the claimed level that was not run;
- `category-drop`: a parameter set falls below its claimed NIST category;
- `estimate-drop`, `structural-flaw`, `side-channel`, `implementation`, `claim-refuted`.

Rules: elimination for performance adds no event, and the scheme is censored rather than failed. When a class is uncertain, the weaker class is chosen. A retracted claim is dropped. We use three event definitions:
- *all severe*;
- *harmonised*, which also drops severe rows whose known post-attack cost is still 2^256 or more. NGCC accepted claims above NIST's top level, and such a claim can be cut and stay at or above that level, an event no NIST-era scheme could register;
- *strong*, a Bernstein-like criterion: a practical break, or a theoretical break or category drop with a known post-attack cost below 2^128.

**Sources.** Each slice of the ledger has a source note listing every document read, with per-scheme confidence. The sources are official process reports [NISTIR8240, NISTIR8309, NISTIR8413, NISTIR8528, NISTIR8610, TUe23, TUe24, NGCC-ICCS26], NIST's official-comment archives, pqc-forum and kpqc-bulletin threads, ePrint and arXiv histories, the NGCC trackers [NGCC-TR2, MechCrypto26, NGCC-XW26] and vendor disclosures. The tracker report [NGCC-TR2] covers findings to 2026-11-20; those dated from then to the cutoff of 2026-12-07 are taken from a snapshot of the same tracker (190 rows, Appendix A). NGCC severity is mapped by rule from tracker labels (severity, layer, confirmation status). This is a different instrument from the hand-coded earlier slices.

**Attack costs in NGCC.** The strong definition needs a post-attack cost. In v2.1 only 7% of NGCC severe rows had one, against 53% for NIST 2017, so that definition could not register most NGCC findings. The tracker now states an exploitation cost for most severe findings. Two independent passes coded all 119 severe tracker findings from the tracker's own text, under a written codebook: 85 state a cost, 29 of them below 2^128. The passes agreed on which findings state a cost (119 of 119), on the value (84 of 85) and on every below-2^128 call. NGCC now has a cost for 58% of severe rows, against 54% for NIST 2017, 43% for the additional signatures and 32% for KpqC. Two caveats carry into Section 4.3. The costs are the tracker's statements, not ours, and 55 of the 119 hold only under a stated condition (a data requirement, a cost model, or a reading of the specification that the submitted code does not follow); of the 29 below 2^128, 19 are conditional. And the coding exposed an error in v2.1's rule: seven findings it had labelled practical breaks state costs of 2^94 to 2^256, so no break was run. They are now theoretical breaks (Appendix A). A re-reading of all 41 rows still labelled practical breaks, against the tracker's full reports, found three more that were not run on a submitted parameter set: OPS, where only a reduced-size forgery was run, and two hash-function findings. They are theoretical breaks too.

**Table 1.** Ledger summary (KEM and signature candidates; median days to the first severe event among candidates that had one).

| process | candidates | event rows | severe rows | AI-credited severe | first severe event (median days) |
|---|---:|---:|---:|---:|---:|
| NIST PQC 2017 | 73 | 299 | 93 | 0 | 127 |
| KpqC 2022 | 17 | 39 | 22 | 0 | 221 |
| NIST add. signatures 2023 | 41 | 112 | 53 | 2 | 13 |
| NGCC 2026 | 84 | 849 | 104 | 85 | 7 |
| **total** | **215** | **1,299** | **272** | **87** | **15** |

*Event rows include all classes and, for NGCC, the hash functions. NIST PQC counts the 69 round-1 submissions plus four merged successors; the additional signatures count 40 + Mirath and KpqC 16 + SMAUG-T. Severe rows exclude variant scope and retractions.*

**What the ledger shows at a glance.** Every severe event before 2026 is human-credited. All 87 AI-credited severe rows date from 2026: 85 against NGCC candidates and 2 against HAWK (Figure 1). 643 of the 1,299 rows credit AI, mostly implementation and structural-flaw findings in NGCC, where the tracker records code defects one per row.

![Figure 1. Severe cryptanalytic events against post-quantum candidates, 2017–2026, by family; red ticks are AI-credited. Dotted lines mark each process's public release.](figures/fig1_timeline.png)

**Verification, and what it does not show.** The ledger, the severity classes and the technique codes of Section 5 were produced with an AI model (Claude), under the author's direction. The reliability figures below are agreement between two independent AI passes, not human inter-rater reliability. Errors made by similar models can be correlated.
- **Sample check.** A blind re-coding of 52 event rows and 15 scheme rows from the cited sources found every sampled event to exist, with dates within ±7 days for 49 of 52.
- **Class agreement.** Agreement on event class was κ = 0.67 over eight classes and κ = 0.89 for the severe/non-severe split. The difference lies entirely on the theoretical-break/category-drop boundary, which both fall inside "severe".
- **Recall.** The sample measures precision, not recall. Recall was audited separately for this version (below).
- **Reconciliation with Bernstein.** Every NIST round-1 scheme Bernstein marks broken has a dated, sourced severe row.
- **Simulated external review.** A review in the role of a cryptanalyst spot-checked 35 severe rows against the literature and found no missing well-known event among unmerged NIST and additional-signature schemes. It did find the coding inconsistencies corrected in Appendix I.

**Recall audit and census.** Under a protocol written before any search, we drew at random 39 of the 89 candidates that the ledger recorded as having no severe event (12 NIST 2017, 10 additional signatures, 5 KpqC, 12 NGCC). An independent pass searched each candidate's specification history, official reports, forum threads and ePrint record, and every candidate miss was then read at its primary source. **Four of the 39 had a severe result that the ledger lacked or held under a weaker class (0.10, exact 95% CI 0.03–0.24)**; two more are borderline (0.15 [0.06–0.31] if counted). The four are Dilithium (the round-3 level-5 parameters met only level 4, because the message digest was 384 bits; 2021, recorded in FIPS 204 itself); SQIsign (held as an estimate change, although the designers' specification v3.0 raises every parameter set "in reaction to" the 2026 attack); MQOM (key recovery at the 2^64-signature limit of the level-I sets, 2026); and HAETAE in KpqC (a 256-bit message hash caps levels 3 and 5 at 2^128, 2024). None is a practical break and none has a stated cost below 2^128, so no strong-definition result changes. All four were corrected in v2.2 (Appendix A); they are why first-event counts and the broad late-life rates differ from v2.1. The audit is too small to compare processes (1/12, 2/10, 1/5 and 0/12).

The 49 no-event candidates outside the sample (88 in all with the 39: the 89th, HAETAE's additional-signature unit, gained its event from the sample's HAETAE finding and so needed no search) were then searched under the same protocol (24 NIST 2017, 7 additional signatures, 18 NGCC). **Two of the 49 had a severe result the ledger lacked or held out of scope (0.04, exact 95% CI 0.00–0.14)**, fewer than the sample's rate predicted. One changes the analyses. The 2019 forgery attack on qTESLA's "-s" parameter sets, which was run and released as code, had been coded as an attack on a variant; NIST's round-2 report lists those sets among the twelve the team submitted, so qTESLA has a practical break at age 1.3 years. The other is a 2019 decryption-failure attack on NTRUEncrypt's category-5 set (2^217 against a claimed 256 bits); it falls after that unit had merged, so the row is added and no survival figure changes. Cases judged borderline and not counted are listed in Appendix A; one of them is a forgery weakness in LESS that its designers confirmed without stating a cost. Taken together, 6 of the 88 candidates searched had a missed result (0.07 [0.03–0.14]). Every candidate the ledger records as unbroken has now been searched once, but by AI-assisted searchers who could not read ePrint PDFs: the census bounds what such a search finds, not what exists.

A human validation packet (60 stratified rows, protocol and blank verdict columns) is released with the data. Its results will be reported whatever they show.

## 4 How Often Candidates Break

### 4.1 Design

The unit is a candidate in a public process. Its clock starts when the specification became public:
- 2017-12-21 for NIST PQC;
- 2023-07-17 for the additional signatures;
- 2022-12-01 for KpqC;
- 2026-09-20 for NGCC;
- the merge date for merged schemes.

The event is the first severe event. A scheme is right-censored at elimination, withdrawal or merger without a prior event, on the argument that public scrutiny largely stops when a candidate leaves a process, or at the cutoff of 2026-12-07. We report Kaplan–Meier (KM) curves [KaplanMeier58], log-rank tests and a Cox model [Cox72] with group, type and process indicators (reference: structured lattice, KEM, NIST 2017; ridge penalty 0.05). Events cluster by attacker: three NGCC reviewer groups set 33 of the 54 NGCC first events, and the 132 first events come from 84 attacker groups, about 34 effective independent attackers. Intervals are therefore also computed with standard errors clustered on the attacker group of each scheme's first event. Censoring at elimination could be informative, so we also report Aalen–Johansen cumulative incidence with elimination as a competing event, and a worst-case bound that keeps every scheme at risk to the cutoff.

### 4.2 Family, structure and age

The KM probability of a first severe event within a year is **0.55** (attacker-cluster bootstrap 95% CI 0.43–0.64), and **0.41** under the strong definition. Code-based and multivariate candidates fare worst (Table 2, Figure 2; log-rank p = 0.041 across groups). Their Cox hazard ratios relative to structured lattices are 2.0 and 2.1. These hold with attacker-clustered standard errors (1.4–2.9 and 1.2–3.5), in a cohort-stratified model (2.0 and 2.3) and under the strong definition (2.4 and 2.3). Proportional hazards are rejected for KpqC (Schoenfeld p = 0.013) and are borderline for code-based designs (p = 0.061; 0.048 before the corrections of v2.3), so these ratios are time-averaged descriptions. Signatures fail somewhat faster than KEMs under the broad definition (1.65, attacker-clustered 1.08–2.51) but not under the strong one (1.39, p = 0.18). Unstructured versus structured lattices (1.42, p = 0.33) is not distinguishable from 1.

**Table 2.** First severe event by group: KM cumulative probability (all severe; strong definition in brackets) and Cox hazard ratio with attacker-clustered 95% CI.

| group | n | events | 1 y | 5 y | HR [clustered CI] |
|---|---:|---:|---|---|---|
| structured lattice | 68 | 31 | 0.43 (0.20) | 0.66 (0.34) | 1 (ref.) |
| unstructured lattice | 19 | 9 | 0.51 (0.47) | 0.51 (0.47) | 1.42 [0.75–2.69] |
| code-based | 53 | 40 | 0.65 (0.56) | 0.93 (0.71) | 2.03 [1.42–2.89] |
| multivariate | 28 | 24 | 0.66 (0.50) | 0.95 (1.00) | 2.08 [1.23–3.52] |
| symmetric (MPCitH) | 17 | 9 | 0.48 (0.30) | 0.74 (0.30) | 0.96 [0.45–2.06] |
| isogeny | 8 | 5 | 0.38 (0.38) | 1.00 (1.00) | 1.02 [0.51–2.03] |
| hash-based | 8 | 4 | 0.44 (0.25) | 1.00 (0.25) | 0.77 [0.34–1.73] |
| other | 13 | 9 | 0.69 (0.69) | 0.69 (0.69) | 3.37 [1.49–7.60] |

*One braid-group scheme omitted. KM values of 1.00 (isogeny, hash-based, multivariate strong) arise when the last scheme at risk fails (e.g. SIKE; the SPHINCS+ multi-target issue) and should not be read as certainty.*

![Figure 2. Cumulative probability of a first severe event by family and lattice structure (KEM and signature candidates, all four processes).](figures/fig3_km_family.png)

**Competing risks.** Treating non-security elimination as a competing event leaves the one-year figure unchanged (0.55) but lowers the five-year cumulative incidence from 0.85 (1 − KM) to 0.68 [0.60–0.74]. Long-horizon KM values should therefore be read as "if no candidate were ever dropped". The worst-case bound counts events that occur after elimination and adds four first events (five under the strong definition), including Classic McEliece and LUOV. "Scrutiny stops at elimination" is approximately, not exactly, true.

**Assumption novelty.** Families differ in how new their assumptions were at submission: 14 of 22 multivariate candidates rested on an assumption introduced within two years, against 6 of 30 code-based and 6 of 31 structured-lattice candidates. We therefore standardised the one-year risk to a common novelty mix (pre-NGCC KEM and signature candidates, n = 83; Appendix B, Table B1). **The code-based excess does not shrink.** Under the strong definition it is +0.31 unadjusted and **+0.36** standardised (attacker-cluster bootstrap 95% CI +0.11 to +0.57), and it stays above zero after a Bonferroni adjustment for the six contrasts, under source clustering, and with elimination as a competing risk. **The multivariate excess does shrink**, from +0.34 to +0.21, and its interval includes zero (−0.07 to +0.52) under every definition. Multivariate designs break more often, but this ledger cannot separate that from the newness of their assumptions. Three limits apply. The adjustment rests on thin cells: only six code-based and six structured-lattice candidates had novel assumptions, and those twelve supply 59% of the strong code-based contrast. Among candidates with established assumptions alone the strong contrast is +0.22, with an interval that includes zero (−0.04 to +0.46). And the same adjustment for security proofs could not be made with the feature file, in which no structured-lattice candidate of this population lacks one; it has not been redone with the blind coding of v2.6, under which six of them lack a full statement.

**What kind of event (exploratory, added in v2.6).** Table 2 counts any severe event. Split by what the attack is aimed at (the coding of Section 5 and Appendix J: a result against the hardness problem or trapdoor, "core", against every other severe result, "design-level"), the family contrast is much sharper for the first kind. A core result was recorded for 11 of 68 structured-lattice candidates, 31 of 53 code-based and 21 of 28 multivariate ones. In a Cox model stratified by process the hazard ratios against structured lattices are 4.6 for code-based (95% 2.3–9.3; attacker-cluster bootstrap 2.6–11.7) and 11.6 for multivariate (4.8–27.7; 5.0–41.0; 949 of 1,000 bootstrap replicates converged), and 2.8 and 5.3 with the ridge penalty Table 2's model uses. The direction is the same in the three earlier processes (4.6 and 12.7) and in NGCC alone (5.2 and 13.7, the latter on six candidates), under the other technique coding (3.8 and 9.5) and after adjusting for a novel or own assumption, a prior designer and the absence of a full security statement (4.7 and 8.0). This was not fixed in advance: we saw it in a cross-tabulation and then had it attacked by a fresh reviewer, whose verdict was "weakened" and whose corrections are these. First, a core result is not always a break of the mathematics. Eight of the 31 code-based candidates, BIKE and HQC among them, and three of the eleven structured-lattice ones have only margin findings (not run, and less than a tenth below the claimed level). Without margin findings the counts are 8 of 68, 23 of 53 and 21 of 28 (ratios 4.1 and 12.5), and for core breaks that somebody ran they are 1 of 68, 7 of 53 and 11 of 28. Second, the line between a severe result and an estimate change was not drawn identically at the margin: the reviewer found two matched pairs coded differently (Table 3 shows one), and most of the small reductions recorded as estimate changes are lattice ones, though it could not show a one-way bias. Its re-reading that counts all below-target reductions alike brought the unpenalised ratios, on the ledger before the v2.7 correction, down from 5.2 and 13.6 to about 2.5 and 5.8. Third, a family figure does not describe the members now selected: in the reviewer's reading no Goppa-code candidate had more than a margin finding. Fourth, for design-level findings the data show no family difference of that size, but not equal rates either: code-based 1.07 (0.55–2.11) under this coding, 1.63 under the other and 2.2 (1.3–3.9) if margin findings are counted as design-level; multivariate between 0.5 and 1.0. With those limits, the description stands: **what separates the families is the rate at which severe results against their hardness problems and trapdoors were recorded: as hazard ratios against structured lattices, roughly 2 to 5 for code-based and 5 to 14 for multivariate designs over the definitions tried, breaks that were run aside (9.7 and 71 there, resting on a single lattice event) (as shares of candidates, about four and five times), and a structured-lattice candidate's severe events were mostly of the design-level kind (24 of the 31 with any severe event had one; one of 68 had a core break that was run).**

**Age.** The probability of a first severe event in the next year is 0.55 at release and 0.23, 0.18 and 0.33 after one, two and five years (0.41, 0.16, 0.03 and 0.14 under the strong definition). The hazard falls sharply after year one and is roughly flat thereafter. The five-year row rests on few schemes. Survivorship and informative censoring both contribute to the drop.

**Late life.** The deployed standards are nine years old, so what the migration model needs is the rate of first severe events after age two (Table 3). Under the strong definition five schemes had a late first event in 79.0 scheme-years: SIKE, BIKE, Rainbow, GeMSS and HAWK. The only structured-lattice event is **HAWK at 3.03 years**. It was first reported with AI assistance on 2026-07-28; a human route to an attack in dimension 3n/4+1 followed on 2026-07-30. HAWK is a module-LIP signature, not an MLWE/MSIS scheme, and it decrypts no traffic. Module LWE/SIS/LWR schemes (the ML-KEM and ML-DSA designs and their relatives) show no late strong event in 19.1 scheme-years. Under the broad definition they show one, which the recall audit added: in 2021, at age 3.1 years, Dilithium's round-3 level-5 parameters were found to meet only level 4, because the message digest was 384 bits. It was fixed before standardisation and is recorded in FIPS 204. Under a decryption-relevant definition (practical, or below 2^100), structured lattices show no late event in 35.5 scheme-years, upper limit 0.10 per year.

**Table 3.** Late-life (age > 2 y) rate of first severe events per scheme-year: exact two-sided 95% CI and Jeffreys posterior mean.

| definition | population | events / scheme-years | rate [95% CI] | Jeffreys mean |
|---|---|---:|---|---:|
| strong | all families | 5 / 79.0 | 0.063 [0.021–0.148] | 0.070 |
| strong | structured lattice | 1 / 34.5 | 0.029 [0.001–0.162] | 0.043 |
| strong | module LWE/SIS/LWR | 0 / 19.1 | 0 [0–0.194] | 0.026 |
| all severe | all families | 12 / 45.9 | 0.261 [0.135–0.456] | 0.272 |
| all severe | structured lattice | 2 / 24.1 | 0.083 [0.010–0.300] | 0.104 |
| all severe | module LWE/SIS/LWR | 1 / 11.2 | 0.089 [0.002–0.497] | 0.134 |
| all severe, IR 8413 re-estimates coded consistently | structured lattice | 4 / 19.1 | 0.209 [0.057–0.536] | 0.235 |

The last row matters. NIST IR 8413 [NISTIR8413] re-estimated several finalists in 2022. The ledger coded the re-estimates for Classic McEliece and SIKE as category drops (severe), but the MATZOV dual-attack re-estimate for Kyber, Saber and Dilithium as an estimate drop. Coded consistently as severe, the all-severe late-life lattice rate rises from 0.083 to 0.209, not clearly below the pooled all-family rate (0.261). Under the strong definition nothing changes, because MATZOV's Kyber-512 figure (2^137.5 gates) is above 2^128. **The late-life advantage of structured lattices therefore rests on the strong definition, one event and 34 scheme-years, of which Kyber, Dilithium and Falcon supply about 60%.**

The estimator-history experiment (Appendix C) re-ran 55 historical commits of the community lattice estimators against frozen ML-KEM and ML-DSA parameters. It finds a single step in the minimum estimated cost (3.3–13.5 bits for ML-KEM, 1.5–6.9 for ML-DSA), at the 2024-02 commit where dual-hybrid paths entered the estimator. The primal uSVP estimate is unchanged at 2^118.6 for Kyber-512. This measures the estimator's attack coverage, not a cryptanalytic break.

### 4.3 The AI-era cohort

No NGCC candidate has more than 78 days of follow-up, so cohorts are compared over each scheme's first 78 days (Table 4; Figure 6 in Appendix B). Hazards are front-loaded: 28 of 54 NGCC first events fall within a week. A constant-rate model inflates ratios, because schemes that fail early contribute almost no person-time. We therefore lead with risk ratios: the share of candidates with a first event by day 78. No cohort has administrative censoring before day 78, so these are directly identified.

**Table 4.** Risk of a first severe event within 78 days of public release, NGCC relative to earlier cohorts; attacker-cluster bootstrap (5,000 replicates) 95% CIs.

| definition | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [cluster CI] | NGCC / 2017 [cluster CI] |
|---|---:|---:|---:|---|---|
| all severe | 54/84 | 15/41 | 15/73 | 1.76 [0.97–3.14] | 3.13 [1.67–6.08] |
| harmonised | 44/84 | 15/41 | 15/73 | 1.43 [0.73–2.71] | 2.55 [1.22–5.14] |
| strong | 34/84 | 14/41 | 14/73 | 1.19 [0.52–2.41] | 2.11 [0.88–4.52] |
| practical breaks only | 20/84 | 8/41 | 10/73 | 1.22 [0.36–3.85] | 1.74 [0.49–5.01] |

The rate ratios behind the earlier "2–5× faster" headline (2.43 against the 2023 signatures, 5.5 against NIST 2017) are larger than these risk ratios for the reason above.

What the table supports:
- Under the broad definition NGCC candidates were **3.1× as likely as NIST-2017 candidates** to suffer a severe result in their first 78 days (2.5× harmonised), and the interval excludes 1 after clustering by attacker.
- The contrast with the 2023 signatures (1.4–1.8×) does not survive clustering.
- **Strong results: about 2×, not established.** v2.1 could not test this, because the tracker recorded almost no costs. With costs coded (Section 3), 34 of 84 NGCC candidates had a strong first result, 2.1× NIST 2017. The unclustered interval excludes 1 (Katz 1.23–3.61); the attacker-clustered one does not (0.88–4.52). The estimate depends on the cost rule (Appendix B, Table B2): 1.4 with v2.1's coding, 1.8 if every cohort is held to 2^120, to allow for gate-count conventions, and 1.6 if NGCC findings whose cost holds only under a stated condition are set aside.
- **Practical breaks: about 1.7×, not established.** After the mislabelled rows were corrected (seven in v2.2, OPS in v2.3), 20 of 84 NGCC candidates had a practical break, against 10 of 73. Both intervals include 1 (Katz 0.87–3.47; clustered 0.49–5.01). The "2.1×, Katz interval excluding 1" of v2.1 rested on those seven rows.

**Other human-era baselines (v2.5, extended in v2.6).** One baseline is thin. Two independent passes dated the first severe result against every first-round candidate of three earlier open competitions, from the organisers' comment archives and round reports [NISTIR7620, NISTIR8268], mailing lists and the SHA-3 Zoo's page histories, under one written definition (Appendix J, attempt 6; the passes agree on 164 of 165 candidates). For v2.6 the same was done for three more: AES 1998 [NISTAES99], eSTREAM 2005 [eSTREAM08] and the Password Hashing Competition of 2014 [PHC14] (Appendix J, attempt 8; the passes agree on all 73 candidates). Within 78 days of publication a severe result had appeared against 20 of 51 SHA-3 candidates (2008), 16 of 57 CAESAR submissions (2014) and 13 of 56 NIST lightweight candidates (2019). The SHA-3 figure needs one caution, added in v2.6. Its clock starts when NIST posted the accepted candidates, 40 days after the submission deadline, and many submitters had published their designs in between: ten of the twenty results are dated in those 40 days and count as day 0 under the rule written before coding. Started at the submission deadline for every candidate, the clock gives 19 of 51 within 78 days (0.37), so the figure does not rest on that rule; counting only results after NIST's posting gives 10 of 51 (0.20), or 10 of the 41 candidates not already hit (0.24), which leaves out the first 40 days of scrutiny. No CAESAR or lightweight result is dated before its origin. Of the three added competitions, 2 of 15 AES candidates, 6 of 34 eSTREAM candidates and none of the 24 password-hashing candidates had a severe result within 78 days; the readers left out, by the same rule, two AES results (DEAL, FROG) that NIST's own report calls major attacks but that fall under the codebook's exclusions, and with them AES would be 4 of 15.

| cohort | year | candidates | severe result within 78 days | risk | NGCC's risk as a multiple |
|---|---:|---:|---:|---:|---:|
| Password Hashing Competition | 2014 | 24 | 0 | 0.00 | |
| AES | 1998 | 15 | 2 | 0.13 | 4.8 |
| KpqC | 2022 | 17 | 3 | 0.18 | 3.6 |
| eSTREAM | 2005 | 34 | 6 | 0.18 | 3.6 |
| NIST PQC | 2017 | 73 | 15 | 0.21 | 3.1 |
| NIST lightweight | 2019 | 56 | 13 | 0.23 | 2.8 |
| CAESAR | 2014 | 57 | 16 | 0.28 | 2.3 |
| NIST additional signatures | 2023 | 41 | 15 | 0.37 | 1.8 |
| SHA-3 | 2008 | 51 | 20 | 0.39 | 1.6 |
| NGCC, KEM and signature | 2026 | 84 | 54 | 0.64 | |
| NGCC, hash functions | 2026 | 35 | 13 | 0.37 | |

Three things follow. First, NGCC's rate is the highest of the ten cohorts, 1.6 times the highest human-era one. Second, the nine human-era cohorts differ widely among themselves (0.00 to 0.39; mean 0.22, standard deviation 0.12), so the size of the "AI-era excess" is mostly a choice of comparator: 3.1× against NIST 2017, 2.6× against all 368 human-era candidates pooled (90 hit; Katz 2.1–3.3; attacker-clustered 1.6–3.6), 2.15× against the three symmetric competitions of v2.5 pooled (Katz 1.62–2.86; attacker-clustered 1.24–3.20), 1.64× against SHA-3 (Katz 1.12–2.39; clustered 0.91–3.17). At the 99.17% level this comparison was pre-registered at, the clustered interval for the three-competition pooled ratio includes 1 (0.94–3.71), because three groups set 33 of NGCC's 54 first events as the bootstrap assigns them (Section 4.1 also counts 33, assigning jointly credited events differently) and all 54 come from 19 groups, while the 49 events of the three earlier competitions come from 34 groups. With the competition as the unit, the level at which "this competition was different" can be asked without counting the same attackers many times, NGCC as a whole (67 of its 119 first-round candidates, 0.56) is not an outlier among the nine: t = 1.48 on 8 degrees of freedom on the logit scale (p = 0.18) and 2.20 on the raw scale (p = 0.06; Appendix J, attempt 8). Third, in the one like-for-like comparison there is no excess: NGCC's 35 hash-function candidates were hit at the rate SHA-3's were eighteen years earlier (13 of 35 against 20 of 51, or 19 of 51 with SHA-3's clock started at its submission deadline; ratio 0.95, Katz 0.55–1.64). A hash function and a signature scheme are different objects, and SHA-3 had its own tracker and a community primed by the breaks of MD5 and SHA-1, so none of this shows that AI made no difference. It shows that a mobilised human community produced an early break rate of the same order in 2008, and that NIST 2017, the baseline behind this paper's headline, sits in the middle of the nine human-era cohorts: fifth from the lowest, and close to their mean. Version 2.5, with six cohorts, called it a low baseline; three more competitions correct that.

**A longer window.** The tracker kept publishing after the cut-off. Following NGCC to day 95 (2026-12-24) with those later findings, three more candidates gain a first severe event (57 of 84). The earlier cohorts' first 95 days are long complete, so the comparison stays like for like. The ratios rise slightly: against NIST 2017, 3.30 [1.86–6.39] for all severe and 2.30 [1.02–4.83] for strong, an interval whose lower end sits at 1 (it was 0.96 in v2.2 with the same counts), with practical breaks unchanged; against the 2023 signatures, 1.85 [1.04–3.38] for all severe. Nothing changes in kind.

**Is it submission maturity?** One explanation for the NGCC excess is that its submissions were less mature. The feature file codes one marker of maturity that we can stand behind: whether the candidate rests on an assumption introduced by the submission or within two years before it. NGCC is not different on that score (22 of 84 candidates, 26%, against 20 of 69 in NIST 2017, 29%), and standardising on it changes nothing: applying NIST 2017's 78-day risk in each novelty stratum to NGCC's own mix gives a ratio of **3.1** (attacker-cluster interval 1.8–5.8; crude 3.0 in the same candidates), and 2.1 [1.0–4.2] for strong results. Against the 2023 signatures, half of which rested on novel assumptions, the standardised ratio is 2.4 [1.4–4.9]. Coded novelty does not explain the excess. Maturity that the ledger does not code (review before submission, team experience) may.

**The same standardisation on what specifications state (added in v2.6, not pre-registered).** Attempt 7 of Appendix J produced a reliable coding of every specification (two blind readers, κ = 0.92 and 0.88) in place of the proof feature withdrawn below. It gives three strata: no full-scheme security statement; a full statement resting on assumptions studied before the submission; a full statement resting on an assumption of the submission's own. By this marker NGCC is the most mature of the four cohorts (76 of 84 specifications state full-scheme security, 45 of them on earlier assumptions; NIST 2017 has 51 of 73 and 37), and its excess is largest where the submissions look best: 28 of those 45 NGCC candidates had a severe result within 78 days, against 4 of 37 in NIST 2017 and 3 of 16 among the 2023 signatures. Applying each earlier cohort's stratum risks to NGCC's mix gives a standardised ratio of **3.3** against NIST 2017 (attacker-cluster interval 1.7–7.9; crude 3.1) and 2.5 against the 2023 signatures (1.2–5.8; crude 1.8). For strong results the ratios are 2.3 (1.0–6.0) and 1.8 (0.7–4.5), which include 1 as before. What a specification claims therefore does not explain the excess and, if anything, enlarges it. The direction of the statement v2.2 made survives a proper measurement; its size (6.4) does not.

**An independent replay (added in v2.6).** One piece of outside evidence bears on the same question. CryptanalysisBench [CryptBench26] gave five frontier models two hours each against 63 candidates of NIST's 2017 process, 45 of which it classes as having no published practical attack (its Appendix F; the label is the benchmark's: of the candidates its public task list puts in that class, our ledger holds a practical break for five, DAGS, RankSign and DME on all parameters and qTESLA and Rainbow on some). At full strength the agents won the security game against ten of the 45. The authors class one as a flaw in the design (KINDI, whose chosen-ciphertext argument fails because decapsulation does not re-encrypt; they know of no earlier report), two as weaknesses that an underspecified design admits (LIMA, which accepts non-canonical ciphertext encodings, and DAGS, whose three random oracles share one hash), and seven as bugs in the reference code (EMBLEM, Ramstake, Ding Key Exchange, HiMQ-3, LAKE, LOCKER, pqNTRUSign), which in their words "break a codebase, not the primitive". None attacks a hard problem. (Over its whole task set the benchmark counts two genuine design flaws, KINDI and one lightweight cipher; we count its two specification weaknesses as design-level too, as our coding does.) These results come from one source and have not been confirmed independently; they post-date the candidates' elimination and enter none of our analyses (the ledger holds KINDI's as a structural-flaw row and has no row for the others). They matter here for two things they imply. First, flaws of the design-level kind were present in the 2017 submissions and went unreported for eight years. The ledger records a design-level severe finding for 3 of the 73 NIST 2017 candidates within 78 days and for 10 while they were under observation; a shallow automated pass over 45 of them then found three more. Part of the distance between that record and NGCC's (39 of 84 within 78 days) is therefore detection and not weaker submissions. The replay cannot say how large a part: two agent-hours are a far weaker instrument than the 2026 reviewers, and the 45 are survivors. Second, against designs that had already been through human scrutiny the agents found nothing at the level of the mathematics. The 2026 record agrees as far as it goes: NGCC's 78-day rate of core results (25 of 84) is 1.8 times NIST 2017's with an interval that includes 1 and the same as that of the 2023 signatures (12 of 41; ratio 1.02, attacker-clustered 0.47–1.97), while its rate of design-level findings is 2.4 times theirs (1.04–7.7); for core results that were run the ratio to NIST 2017 is 0.76 (Appendix J, attempt 1). Neither source establishes it, and both point the same way: what AI-assisted review has demonstrably added so far is early, large-scale detection of design-level flaws. The exception on record is HAWK, whose mathematics fell in July 2026 to an attack first reported with AI assistance (Section 4.2), after three years of human study and with resources far beyond a two-hour agent run; one such case is why this is a statement about the record so far and not about what the tools can do.

*Withdrawn from v2.2 and v2.3.* Those versions also standardised on whether a submission claimed a full security proof, and reported that the gap widened to 6.4× because NGCC submissions claimed proofs more often (71% against 45%) and that "a claimed proof marked the survivors of earlier processes; it did not in NGCC". A blind re-coding of that feature from the submitted specifications, for 64 candidates drawn at random, agrees with the feature file on 72% of them (Cohen's κ = 0.40; Appendix J). In the re-coded sample the difference between cohorts is absent (15 of 24 NGCC candidates and 15 of 22 NIST-2017 candidates state a full proof, where the feature file has 19 and 10). The proof feature is not reliable enough to carry a result, and all three statements are withdrawn. The full blind coding of v2.6 does show a difference between cohorts under its sharper definition (76 of 84 NGCC specifications state full-scheme security against 51 of 73 in NIST 2017), so the sample's null reflected its size and the old definition; the comparison is redone above with the new coding, and the old size is not recovered. Table B3 keeps the strata for the record.

Of NGCC's 54 first severe events, 45 are credited only to AI-assisted work. Removing every AI-credited event leaves 16 candidates with a first event, below both NIST cohorts. That is not a counterfactual: once AI-assisted findings were posted within days, there was little reason to publish a human duplicate. We cannot separate AI capability from four other factors:
- submission maturity beyond the novelty of the assumption;
- the intensity and organisation of scrutiny (a dedicated tracker and campaigns in the first week);
- prospective versus retrospective ascertainment;
- source concentration: one tracker (its report [NGCC-TR2] and later snapshot) supplies 50 of the 61 rows that set an NGCC first event.

The defensible statement is: **the 2026 cohort drew more early severe findings per candidate than any earlier open competition we could measure, by a factor between 1.6 and 3.1 against the five earlier cohorts of forty candidates or more and of 2.6 against all nine pooled (3.6 to 4.8 against three smaller ones; none of the 24 password-hashing candidates was hit), and not at all for hash functions. For strong results and for practical breaks the excess is about 2× in the point estimates, and neither is established once findings by the same few attackers are treated as linked.**

### 4.4 Can breaks be predicted at submission?

Selection committees bet on which candidates will survive, but only submission-time properties are known when they do. We pre-registered a test (see `PREREGISTRATION.md` in the artifact). Features were coded from submission documents without access to the attack tables:
- *hard*, rule-verifiable features: authors, institutions, specification pages, assumption age, proof presence and model, reference code, a constant-time claim, family and structure;
- *soft* judgement calls, treated as an upper bound because a coder who knows which schemes broke can leak that knowledge.

All splits are temporal, and **a cohort enters a test window only if it has been observed for the whole window**. An earlier version violated this rule: it admitted NGCC's early breaks into a 365-day test set while its survivors were dropped (Appendix I).

Trained on NIST 2017 and KpqC and tested on the 2023 signatures at one year (n = 39), the hard-feature logistic model reaches **AUC 0.80 [0.65–0.92]** against 0.58 for family alone; the paired bootstrap difference is 0.22 [0.02–0.41], and a permutation null gives p ≈ 0.010 (300 permutations). Trained on NIST 2017 alone, it reaches 0.78 [0.62–0.91] against 0.51. At 78 days, tested on the 2023 and NGCC cohorts together (n = 125), it reaches 0.70 [0.62–0.79] against 0.57. The pre-registered "useful" criterion (AUC ≥ 0.70, lower limit > 0.60, margin ≥ 0.05) is met. One deviation is logged: the pre-registration named the 2023 and 2026 cohorts as the primary test set, but NGCC has only 78 days of follow-up, so the 365-day primary test can use only the 2023 cohort. The high-risk profile is what cryptographers would guess: a short specification, no proof, no constant-time claim, an exotic structure and a single institution.

The pre-registered calibration gate requires every bin with at least 10 schemes to be within ±0.1. It fails at one year on the 2023 test, with two populated bins. It fails on the pre-AI split at 78 and 365 days (the 180-day cell passes, with one populated bin) and on every split that includes NGCC, where predictions trained on 2017 are far too low. Against the one outside outcome we have, the ten 2017 candidates with no published practical attack that an independent AI replay later beat, the score is not shown to discriminate (area under the curve 0.55 on 45 candidates, ten of them beaten; Appendix J, attempt 11): what it is shown to rank is exposure to public cryptanalysis within a year, not where a later review will find a flaw. The gate is a necessary condition, so **no per-algorithm hazard index is published**. The usable result is a ranking for triage, not a probability. It is not evidence about ML-KEM, ML-DSA or SLH-DSA, which lie outside the training distribution. Details are in Appendix F.

## 5 Do PQ Families Fail Together?

A PQ+PQ hybrid is robust only if two families rarely fail together. We coded each severe event with one primary technique from a fixed vocabulary of 31 codes, by what the attack exploits rather than its cost metric. A blind second AI pass recoded 60 rows (technique κ = 0.91). Each technique is classed as *assumption-level* (it attacks the hard problem or its algebraic structure: lattice reduction, information-set decoding, MinRank, Gröbner bases, subfield structure) or *design-level* (a scheme-specific mistake that leaves the problem intact: a proof gap, a missing check, an undersized parameter, leaky signing). The question is then: what share of family A's assumption-level breaks used a technique that has also broken, at assumption level, at least two distinct schemes of family B? A second version requires the B break to fall within ±1 year, which is closer to the simultaneous failure a hybrid fears. Counting is at scheme level, retracted claims are removed, and intervals come from a joint bootstrap over schemes.

The earlier version of this preprint reported lattice→code ρ ≈ 0.2–0.5 and lattice→multivariate 0.68. Review showed that both rested on coding choices:
- decryption-failure attacks were counted as assumption-level, although a decryption-failure rate set too high is an undersized parameter;
- one FuLeeca row was coded by its cost metric (lattice reduction) rather than its mechanism (leaked-signature learning);
- retracted claims were included;
- a single scheme in B could link every A event that shared its label.

With these corrected (Figure 3, Appendix E):

- **Lattice → hash-based, isogeny, symmetric/MPCitH: 0.** No technique that broke a lattice scheme at assumption level has broken two or more schemes of these families (the single hash-based assumption-level event shares the generic meet-in-the-middle label with lattice attacks).
- **Lattice → code: 0, or 0.19 [0–0.36] if decryption failures count as assumption-level.** The only shared mechanism is decryption-failure exploitation. It recurs in both families' early-round noisy KEMs (LAC and NTRUEncrypt's ss-ntru set on the lattice side; LEDApkc, McNie and BIKE on the code side), which makes it a parameter-selection weakness. No severe decryption-failure event exists against ML-KEM, Saber or FrodoKEM.
- **Lattice → multivariate: 0.19–0.23 at any time, 0 within a year.** The link is a single label, "subfield/subring structure", that groups HAWK and two NGCC lattice KEMs with the LUOV and VOX subfield attacks. These are related ideas, not one transferable attack.
- The lattice side has only 13–16 assumption-level scheme–technique pairs, so every interval is wide.

![Figure 3. Known-technique common mode between PQ families: share of A's assumption-level breaks whose technique also broke ≥ 2 schemes in B. Grey: decryption failures counted as attacks on the hard problem; blue: counted as parameter mistakes; diamonds: co-failure within ±1 year. Lines: 95% joint scheme-cluster bootstrap.](figures/fig9_diversity.png)

**Reading.** Apart from decryption failures, one shared structural label (subfield structure) and generic meet-in-the-middle, whose transfer is a coding judgement, no assumption-level technique links lattices to another family; co-failure within a year is zero from the lattice side and 0.06 from the multivariate side. That is consistent with the "different math" argument for hybrids. It is not evidence of independence: it counts only techniques already found, on about a dozen lattice breaks, and says nothing about an attack that has not yet been discovered. The Monte Carlo's common-mode parameter ρ is therefore a scenario input, not a measurement. Section 7 reports ρ ∈ {0, 0.2, 0.5, 0.7}.

## 6 The Migration Clock: India's Financial and Government Infrastructure

### 6.1 Population, probes and ethics

**Targets.** Where an authoritative list exists we used it: RBI's scheduled commercial banks, its payment-system authorisations, and Sahamati's account aggregators and members. UPI third-party apps, central and state/UT government portals, and financial infrastructure (regulators, exchanges, depositories, bureaus, insurers) come from curated secondary lists. About 580 entities were mapped to domains by hand; ten had no resolvable host. Each domain was enumerated once through Certificate Transparency. Non-production names were dropped, only user- or API-facing labels were kept, and each entity was capped at 25 hosts, homepages first. Host roles (homepage, netbanking, API, UPI, mobile backend) are inferred from labels. The scan covered 3,399 HTTPS hosts: the 3,355 in the final target lists plus 44 from an earlier list version, almost all private-bank hosts.

**Probes.** `pqscan` (OpenSSL 3.5; curl with ngtcp2) makes five TLS handshakes per host, each offering a different key-exchange configuration, plus one `HEAD /` and two HTTP/3 attempts. **A host counts as PQ when a browser-like offer (X25519MLKEM768, X25519, P-256, P-384) negotiates X25519MLKEM768**, i.e. when the server selects the hybrid by default. A handshake offering only X25519MLKEM768 agrees on 1,185 of the 1,202 PQ hosts. No host accepted the PQ-only offer while declining PQ for a browser-like one. Hosts were attributed to a provider class from their autonomous system (2,752 of 3,399; 2,721 with an AS number) and classed as CDN/cloud, Indian data centre or hosting company, own AS, or unattributed. The scan ran on 2026-12-07 from one residential vantage point in India, 12 hosts in parallel.

**Ethics.** Each probe is an ordinary handshake or `HEAD` request on port 443, with no authentication, vulnerability probing or crawling; a timed-out handshake is retried once. Two departures from good practice are recorded:
- The User-Agent named the research but carried no contact URL, so operators could not find the opt-out policy from their logs.
- An earlier version of that policy understated the number of connections per host; `SCAN-POLICY.md` carries a dated correction.

An SMTP probe of 638 mail exchangers was stopped after the residential ISP throttled port 25. No institutional ethics review was sought; the probes are of the kind routinely sent by browsers. Only sector-level aggregates are published. Raw per-host results are not released, because a per-host list of TLS 1.2-only government and bank endpoints is a target list.

### 6.2 Results

Of the 3,399 hosts, 2,405 completed a TLS handshake. **1,202 (50.0% of reachable hosts; 35.4% of all targets) negotiate PQ key exchange.** Hosts of one institution share infrastructure, so Table 5 gives 95% intervals from a bootstrap over entities.

**Table 5.** Share of reachable hosts negotiating X25519MLKEM768, 2026-12-07 (entity-clustered bootstrap 95% CI).

| segment | PQ / reachable | share [95% CI] |
|---|---:|---|
| all reachable hosts | 1,202 / 2,405 | 50.0% [45.2–54.7] |
| government, central | 36 / 162 | 22.2% [14.9–30.6] |
| government, state/UT | 7 / 112 | 6.2% [1.0–13.6] |
| public-sector banks | 16 / 108 | 14.8% [7.5–24.4] |
| private banks | 137 / 290 | 47.2% [28.3–65.2] |
| payment aggregators | 187 / 321 | 58.3% [45.8–69.5] |
| *hosting:* CDN/cloud | 1,076 / 1,525 | 70.6% [65.9–75.2] |
| own AS | 41 / 355 | 11.5% [6.9–17.5] |
| Indian data centre / hosting | 8 / 328 | 2.4% [0.7–4.9] |
| *role:* homepage | 610 / 1,159 | 52.6% [48.4–57.0] |
| netbanking-style | 211 / 476 | 44.3% [33.8–55.0] |
| UPI | 19 / 67 | 28.4% [16.7–40.7] |

**Hosting decides, and within hosting, who terminates TLS.** Hosts behind a CDN or cloud are 70.6% PQ, hosts in an institution's own AS 11.5%, and hosts in Indian data centres and hosting companies 2.4%. The National Informatics Centre is 0 of 57, Tata Communications 0 of 81 and CtrlS 0 of 31. The CDN/cloud class splits by who configures the TLS terminator. Where the provider does, PQ is near universal: Cloudflare 98.2%, Akamai 95.5%, Google 91.7%. Where customers run their own stack on rented machines, it is not: AWS 48.4%, Azure 22.0%. Clustering on provider instead of entity widens the CDN/cloud interval to 49–93%, but leaves Indian data-centre hosting at 0.4–6.5%. This reproduces at larger scale the provider effect reported for global banks [PQSecBanks26] and UK sectors [UKSectors26]. What is new is a pattern consistent with a split between provider-managed and customer-managed TLS termination, and its weight in a national regulated sector (Figure 4). The scan infers this from the hosting AS of the first IPv4 address and does not observe termination directly; it cannot, for instance, tell a cloud provider's managed load balancer from a customer-run server.

![Figure 4. India, 7 December 2026: share of reachable hosts negotiating PQ key exchange by sector and hosting class (top) and by sub-category with at least 20 hosts (bottom).](figures/fig8_india.png)

**Transactional endpoints and the upgrade tail.** UPI hosts (28.4%) and netbanking-style hosts (44.3%) lag homepages (52.6%); government netbanking-style portals are 4 of 50. 16.3% of reachable hosts, and 32.1% of government hosts, speak only TLS 1.2 and cannot offer PQ key exchange without a stack upgrade. No leaf certificate uses a PQ signature: there are 1,824 RSA-2048 and 467 ECDSA P-256 certificates.

**Why published India figures disagree.** Published estimates are about 40% of domains [MindTheGap26], 31.2% of TLS services [Censys26] and under 7% of government domains [MindTheGap26]. One scan reproduces this spread by changing only the unit:
- 50.0% of hosts;
- 52.6% of homepages;
- 48.3% of transactional hosts;
- 66.1% of entities with at least one PQ host, and 30.0% with every host PQ;
- for government, 15.7% of hosts but 8.1% of entities fully PQ.

A figure for "India" is undefined until its unit is stated.

### 6.3 From one snapshot to migration scenarios

A snapshot gives levels, not rates. To give the model a migration-time distribution *Y* per sector, we place each sector's measured level on a logistic curve and **assume** its rate:
- *k* = 1.13 per year for CDN/cloud-hosted services (the median of two web-adoption series, fitted to four and three points);
- *k*/2 for banks and fintech;
- *k*/3 for government, public-sector banks and self-hosted infrastructure.

Median *Y* runs from 0.7 years (CDN/cloud) to 4.5 (central government), 5.4 (public-sector banks), 7.1 (self-hosted) and 7.5 years (state governments). The slow-sector rate is the dominant input. At *k*/2 the state-government median is 5.0 years; at *k*/5 it is 12.5. Only the ordering of sectors is measured. Section 7 averages over *k* ∈ {0.6, 1.13, 1.9} and slow divisors {2, 3, 5}, and a second scan round is what would turn these into measurements.

## 7 Hazard-Aware Mosca

### 7.1 Model

Data is recorded continuously from 2027 to 2037 and must stay secret for *x* = 10 years (2, 5 and 25 in the artifact). For each sector and configuration, 100,000 worlds draw four quantities:
- *Z_q*, years to a CRQC: lognormal from the Global Risk Institute's 2025 survey [GRI25], mid scenario P(<10 y) = 0.35, P(<20 y) = 0.75, plus optimistic and pessimistic variants;
- *Z_c*, years until the deployed PQ scheme suffers a first strong event: exponential with the late-life hazard of Section 4.2;
- *Y*, years until the sector deploys PQ (Section 6.3);
- *R*, years to replace a broken scheme: median 4 years, or 1 if agile.

Data recorded before *Y* is protected only by classical cryptography and is exposed iff *Z_q* < *t* + *x*. Afterwards, classical-only is exposed iff *Z_q* < *t* + *x*; PQ-only iff the scheme in use breaks before *t* + *x*; and a hybrid only if every leg fails. A broken scheme is replaced after *R* by a fresh one, which carries the early-life hazard of a newly public candidate (pooled Nelson–Aalen), not the mature one. With probability ρ, one failure takes both PQ legs at once.

The late-life hazard enters three ways:
- the point estimate (0.029/yr);
- its two-sided 95% upper limit (0.162/yr);
- the **posterior predictive**, where each world draws a hazard from the Jeffreys posterior Gamma(1.5, 34.5) shared by both PQ legs.

### 7.2 Results

**Table 6.** P(exposure) of 10-year secrets recorded 2027–2037; GRI-mid; not agile; ρ = 0. For each sector, three values of the structured-lattice late-life hazard: point estimate (0.029/yr), posterior predictive (Jeffreys, shared by both PQ legs) and upper 95% limit (0.162/yr). Classical-only exposure is 0.58 in every row.

| sector (median *Y*) | hazard | PQ only | cl.+PQ | PQ+PQ | cl.+PQ+PQ |
|---|---|---:|---:|---:|---:|
| CDN/cloud-hosted (0.7 y) | point | 0.36 | 0.25 | 0.17 | 0.13 |
| | posterior | 0.41 | 0.28 | 0.24 | 0.18 |
| | upper 95% | **0.80** | 0.51 | **0.70** | 0.45 |
| India private banks (1.9 y) | point | 0.39 | 0.30 | 0.23 | 0.20 |
| | posterior | 0.43 | 0.32 | 0.29 | 0.24 |
| | upper 95% | **0.75** | 0.52 | **0.67** | 0.47 |
| India public-sector banks (5.4 y) | point | 0.46 | 0.41 | 0.36 | 0.34 |
| | posterior | 0.48 | 0.42 | 0.40 | 0.37 |
| | upper 95% | **0.67** | 0.54 | **0.62** | 0.51 |
| India state governments (7.5 y) | point | 0.49 | 0.46 | 0.43 | 0.42 |
| | posterior | 0.51 | 0.47 | 0.45 | 0.43 |
| | upper 95% | **0.63** | 0.55 | **0.60** | 0.53 |

*Bold: more exposed than classical-only (0.58).*

![Figure 5. Hazard-aware Mosca: exposure of 10-year secrets by sector and configuration. Bars span the late-life hazard from its point estimate to its upper 95% limit; dots mark the posterior predictive; dashed line: classical only.](figures/fig7_mosca_sectors.png)

**(a) Hybrids with a classical leg cannot do worse than classical, by construction.** In the model a hybrid fails only if every leg fails, and data recorded before migration is classical-only, so classical+PQ and classical+PQ+PQ can never be more exposed than classical-only. We confirmed this numerically across:
- hazard: point, posterior, upper limit, KEM-only, all-family pooled;
- quantum timeline: GRI optimistic, mid, pessimistic;
- migration rate: nine (*k*, divisor) combinations;
- AI stress multipliers of 2× and 6×.

The data add the magnitudes: how much a classical leg saves relative to PQ-only, and that PQ-only and PQ+PQ do not share the guarantee (Figure 5). The guarantee is only as good as the model: hybrid-specific failures (combiner flaws, bugs in the hybrid code path, downgrade attacks) are not modelled.

**(b) A lone PQ scheme is better than classical on average, worse in a minority of plausible worlds.** Under the posterior predictive, PQ-only exposure is 0.41–0.51, against 0.58 for classical. The break-even late-life hazard is 0.066–0.077 per year. The posterior puts 15–21% probability above it, 10–13% if only the zero-event structured-lattice KEM record is used, and 36–50% if lattices are assumed no better than the pooled all-family rate. In a slow-CRQC world (GRI optimistic), PQ-only is no better than classical even under the posterior predictive (0.33–0.37 against 0.33). The earlier claim that a lone PQ KEM "can be a worse ten-year bet than classical" is true only in this tail. The defensible statement is that the ledger cannot exclude it, and that keeping a classical leg removes the question.

**(c) For slow sectors, migration delay dominates algorithm choice.** Hybrids cut CDN/cloud exposure from 0.36 (PQ-only) to 0.25 (classical+PQ, 1.4×) and 0.13 (triple, 2.7×). For self-hosted origins the same cuts are 1.08× and 1.21×. A sector with a multi-year median *Y* records most of its 2027–2037 data under classical cryptography alone, and no later algorithm choice protects it. For state governments the five configurations span 0.42–0.58. Averaged over the migration-rate uncertainty, classical+PQ exposure is 0.28 for CDN/cloud-hosted services and 0.47 for state governments, with ranges of 0.26–0.31 and 0.33–0.57 across the nine scenarios. Crypto-agility (1-year rather than 4-year replacement) changes 10-year PQ-only exposure by 0.6–1.5 points at the point hazard and at most 2.8 points at the upper hazard (7.8 points at most for any configuration and horizon).

**(d) PQ+PQ diversity is worth what ρ allows.** At ρ = 0 a second PQ leg cuts CDN/cloud exposure from 0.36 to 0.17. At ρ = 0.2, 0.5 and 0.7 the PQ+PQ exposure is 0.21, 0.26 and 0.30, so it reaches classical+PQ (0.25) near ρ = 0.5. Classical+PQ+PQ moves only from 0.13 to 0.21 across the same range. Section 5 finds no known-technique support for ρ above 0.2 between lattice and code KEMs (0.19 at most, and only if decryption failures are counted as assumption-level), but cannot exclude it for undiscovered techniques. A classical leg costs little and makes ρ irrelevant to the worst case.

**AI stress test.** Multiplying the late-life hazard by 6, a round figure just above the 78-day rate ratio of the AI-era cohort to NIST 2017 under the broad definition (5.5, Section 4.3), raises PQ-only exposure to 0.65–0.85 at the point hazard. Classical+PQ rises to 0.55–0.57, still at or below classical-only. This is a stress test. Nothing in the ledger measures AI acceleration for mature schemes, and Section 4.3 cannot establish one even for new schemes under the strong definition.

**Implications.**
- **For regulators of slow sectors** (state and central government, public-sector banks, self-hosted infrastructure): the lever is *Y*. Every year of delay adds a year of recorded data protected only by classical cryptography.
- **For India specifically**: the measurements point to endpoints hosted in Indian data centres (NIC, Tata Communications, CtrlS) and to customer-run cloud endpoints, more than to the sectors as such.
- **For deployers**: the classical+PQ hybrids now standard in TLS (X25519MLKEM768) cut exposure substantially for fast migrators and carry no downside in the model. Retiring the classical leg is the decision the evidence cannot yet support.

## 8 Limitations

**Ledger.** Every candidate recorded with no severe event has been searched once for missed results. The sample audit found four of 39 and the census two of the other 49, so 6 of 88 (7%, exact 95% CI 3–14%) had one, and one of the six was a practical break. All are corrected. The searches, like the ledger and both coding passes, were AI-assisted, and the searchers could not read ePrint PDFs: a result that exists only there, with no forum thread and no trace in a specification's change log, would still be missing. Three of the six were findings the ledger already held but classed, scoped or attributed too weakly (SQIsign reclassified, qTESLA rescoped, HAETAE held only under its additional-signature unit), and only the no-event candidates were searched for that kind of error. The verification sample was drawn from rows already in the ledger. The human validation packet is the remedy for AI-only coding, and its results are pending. The NGCC tracker published a further 204 findings between the cutoff and 2026-12-24, 14 of them severe under the rule used here; they enter only the 95-day sensitivity analysis, because the three earlier processes were not re-searched past the cutoff.

**The NGCC slice.** It is rule-mapped from tracker labels, cites the tracker more than primary sources, and has slice-wide issues (rediscoveries, scope wider than the tracker's "Affected" field) that were corrected only in sampled rows. The rule has three known weaknesses. It files a finding by the tracker's layer, so about 17 Critical findings in which the submitted code caps security through a narrow hash or seed are `implementation` rows, where the earlier slices would often record a category drop. It took the tracker's "Confirmed" to mean that an attack was run, which the cost coding showed to be wrong for seven of the ten practical-break rows that state a cost; a re-read of every row still labelled a practical break then found three more that were not run (Appendix A). And it dates a finding by the tracker's filing date, which in one audited case lagged first disclosure by 73 days. NGCC costs are the tracker's own statements, and 55 of the 119 hold only under a stated condition.

**Classes and costs.** Bit figures are mixed between gate counts and bit-security claims across slices. The severe-class boundaries are judgements, and Table 3 shows that one coding choice moves the lattice late-life rate by a factor of 2.5 under the broad definition.

**Survival analysis.** The novelty adjustment of the family contrast uses one judgement-coded feature that is not independent of family, on cells as small as six candidates; it tests one confounder, not submission maturity in general. The maturity-standardised cohort comparison uses that feature and, since v2.6, the blind coding of what specifications state (κ = 0.92): the proof claim of the feature file failed a blind re-coding (κ = 0.40, Appendix J), and the results that leaned on it are withdrawn. The other submission-time features have not been re-coded blind; the prediction model of Section 4.4 uses all of them, the proof claim included, and its test-set ranking should be read with that in mind. Schemes are not independent: attacker clustering is handled for the Cox model, the one-year KM figure and the cohort ratios, but not for every table, and the cohort-ratio clusters use the attacker of each scheme's first all-severe event for every definition. Proportional hazards fail for several covariates. Many contrasts were examined without multiplicity correction; only those that survive clustering and several definitions are stated as findings. The late-life estimates rest on one event and about three deployed lattice schemes.

**AI attribution.** The discoverer field records credit lines, not necessity. Parallel human discovery occurred (HAWK), and a three-level recoding (AI-autonomous, human-led with AI tools, human) has not been done.

**Common mode.** The analysis counts only known techniques, coded by an AI pass with a codebook whose categories partly follow schemes. The assumption/design split was introduced after the first run and is disclosed in the pre-registration log.

**Prediction.** Features were coded by one coder, partly from background knowledge, and the test sets have 39–125 schemes.

**Measurement.** One residential vantage point, one date, and 29% of targets unreachable. The scanner attributed each host by its first IPv4 address only. No mail measurement.

**Model.** The model makes these simplifications:
- *Z_q* and *Z_c* are independent;
- only one replacement is modelled, and a sector may deploy a scheme already broken before *Y*, a small bias against PQ;
- the migration rates are assumptions;
- the PQ leg fails at a strong cryptanalytic event that may not decrypt traffic, while the classical leg fails only at a CRQC. This asymmetry favours classical-only;
- hybrid-specific failure modes (combiner flaws, implementation bugs, downgrade) are not modelled, which favours the hybrids.

## 9 Conclusion

Across 215 public post-quantum candidates, about half suffered a severe cryptanalytic result within their first year. Code-based and multivariate designs failed fastest (for multivariate designs this cannot be separated from the newness of their assumptions), and the hazard was roughly flat after year one. Structured lattices show a low late-life rate, but that rests on one strong event, 34 scheme-years and how NIST's 2022 re-estimates are coded. In the AI-era NGCC process, candidates were 3.1× as likely as NIST-2017 candidates to suffer a severe result in their first 78 days, and the novelty of their assumptions does not explain it; against nine human-era cohorts, six of them competitions for symmetric primitives coded for this study, NGCC's rate is the highest, by 2.6× over the nine pooled and 1.6× over SHA-3 2008, while NIST 2017 sits close to their mean and NGCC's hash-function track shows no excess; for strong results and practical breaks the excess is about 2× but not established once attackers are clustered. A search of every candidate the ledger recorded as unbroken found 6 of 88 carrying a missed or under-classified result, one of them a practical break. Features knowable at submission rank which candidates will receive a public severe result, which a selection process could use to direct review, but they do not yield transferable probabilities, and on the one outside outcome we have they are not shown to rank the candidates that an AI replay later beat (ten events). Apart from decryption failures and two broad technique labels, no attack on an underlying hard problem links lattices to another family.

Combined with measured deployment and quantum-timeline scenarios, the model says three things. A lone PQ scheme is less exposed than classical on average but more exposed in a minority of plausible worlds. Keeping a classical leg removes that risk at, in the model, no cost. And for sectors that take more than a few years to migrate, delay dominates algorithm choice and agility. In India's regulated sectors, the strongest correlate of PQ deployment is the hosting arrangement: 70.6% of CDN/cloud-hosted hosts negotiate PQ key exchange, against 2.4% in Indian data centres and 0 of 57 on NIC. The ledger, analysis code, model and scan aggregates are released so that each input can be replaced by better data.

**AI use.** This work was carried out with substantial AI assistance (Claude, Anthropic). AI was used for literature search, ledger construction and coding, the second-coder passes, the recall audit, analysis code, simulated peer review and drafting. The author directed the work and is responsible for every claim. Human validation of the ledger is pending (Section 3).

## References

- [Alotaibi26] Alotaibi, Fetais, Al-Kuwari, "Correlated Failures in Hybrid Post-Quantum and Quantum Key Distribution: A Formal Security Model", arXiv 2611.39984, 2026-11-29.
- [AnthropicFRT26] Anthropic Frontier Red Team, "Discovering cryptographic weaknesses with Claude", 2026-07-28. https://www.anthropic.com/research/discovering-cryptographic-weaknesses
- [AnthropicLattice26] Anthropic, "Galactic quasi-polynomial quantum algorithms for integral and module lattices" and companion papers with Lean 4 formalisation, 2026-11-30. https://github.com/anthropics/formal-math/tree/lattice-papers/lattices
- [AnthropicOpenAI26] Anthropic and OpenAI, "Joint statement from Anthropic and OpenAI on recent advances in cryptography", 2026-12-05. https://www.anthropic.com/news/joint-statement-cryptography
- [Baradziej26] S. Baradziej, "The cost of waiting: a decision-theoretic synthesis of early versus late post-quantum migration under uncertainty", Front. Quantum Sci. Technol. 5:1918786, doi:10.3389/frqst.2026.1918786, 2026-08-21.
- [Bernstein20] D. J. Bernstein, "Cryptographic competitions", Journal of Cryptology 37:7, 2024; ePrint 2020/1608.
- [Bernstein23] D. J. Bernstein, "Quantifying risks in cryptographic selection processes", ePrint 2023/1838.
- [Bindel18] N. Bindel, J. Brendel, M. Fischlin, B. Goncalves, D. Stebila, "Hybrid Key Encapsulation Mechanisms and Authenticated Key Exchange", PQCrypto 2019; ePrint 2018/903.
- [Censys26] Censys, "How ready is the Internet for the post-quantum transition?", 2026-12-03. https://censys.com/blog/how-ready-is-the-internet-for-the-post-quantum-transition/
- [CIRG26] Cryptographic Integrity Research Group, "Initial Assessment of Anthropic's Findings on Lattice Cryptography", 2026-11-30. https://cirg.org/statements/1/
- [Cloudflare26] Cloudflare, "Post-quantum cryptography is still safe", 2026-12-01, editor's note 2026-12-03. https://blog.cloudflare.com/pq-is-still-safe/
- [Cox72] D. R. Cox, "Regression models and life-tables", J. R. Stat. Soc. B 34(2), 1972.
- [Damgard07] I. Damgård, "A 'proof-reading' of some issues in cryptography", ICALP 2007, LNCS 4596.
- [CryptBench26] J. Fluri, A. Shafran, N. Carlini, M. Jagielski, M. Nasr, O. Dunkelman, E. Ronen, F. Tramèr, "CryptanalysisBench: Can LLMs do Cryptanalysis?", arXiv 2607.18538v2, 2026-07-29.
- [EPSS23] J. Jacobs, S. Romanosky, O. Suciu, B. Edwards, A. Sarabi, "Enhancing Vulnerability Prioritization: Data-Driven Exploit Predictions with Community-Driven Insights", arXiv 2302.14172, 2023.
- [eSTREAM08] S. Babbage, C. De Cannière, A. Canteaut, C. Cid, H. Gilbert, T. Johansson, M. Parker, B. Preneel, V. Rijmen, M. Robshaw, "The eSTREAM Portfolio", ECRYPT, April 2008; and the eSTREAM project pages and report series, https://www.ecrypt.eu.org/stream/.
- [Fowler12] A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland, "Surface codes: towards practical large-scale quantum computation", arXiv 1208.0928, 2012.
- [GAUGE26] B. Gupta, S. Rana, "GAUGE: A Formal Framework for Measuring Cryptographic Security under Heterogeneous Adversary Cost Models", arXiv 2609.17281v1, 2026-09-15.
- [NISTAES99] J. Nechvatal, E. Barker, D. Dodson, M. Dworkin, J. Foti, E. Roback, "Status Report on the First Round of the Development of the Advanced Encryption Standard", J. Res. NIST 104(5), 1999.
- [Peikert21] C. Peikert, messages in the thread "Looseness, security risks, and LWR vs. LWE", NIST pqc-forum, 18–22 June 2021.
- [PHC14] Password Hashing Competition, candidates, finalists report and discussion list archive, 2014–2015. https://www.password-hashing.net/
- [Potvin26] J. Potvin, "How Long Encryption Lasts, and How Much of Today's Web Traffic Could Be Read Later: A Preregistered Survival Analysis and Exposure Estimate", Zenodo preprint v1.0, doi:10.5281/zenodo.25174084, 2026-12-14.
- [Gidney25] C. Gidney, "How to factor 2048 bit RSA integers with less than a million noisy qubits", arXiv 2505.15917, 2025.
- [GidneyEkera19] C. Gidney, M. Ekerå, "How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits", arXiv 1905.09749, 2019.
- [GRI25] Global Risk Institute (M. Mosca, M. Piani), "Quantum Threat Timeline Report 2025".
- [Grover26] N. Grover et al., "A Scenario-Based Evaluation of CRQC+AI Vulnerability Spectrum for TLS 1.3 Cryptographic Dependencies", arXiv 2608.23785v3, 2026-11-28.
- [HAWKBreak26] Z. Straznickas, S. Weis, "HAWK-n Key Recovery Reduces to SVP in Dimension n/2+1", ePrint 2026/1593 (pqc-forum disclosure 2026-07-28).
- [JointStatement26] ONCD, NSA and CISA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities", 2026-12-02. https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
- [KaplanMeier58] E. L. Kaplan, P. Meier, "Nonparametric estimation from incomplete observations", J. Am. Stat. Assoc. 53, 1958.
- [KpqC] KpqC competition pages, https://www.kpqc.or.kr/competition.html ; bulletin https://groups.google.com/g/kpqc-bulletin
- [MechCrypto26] Wang, Cao, Wu, Li, Gao, "MechCrypto: Agent-Assisted Cryptanalysis of the First-Round NGCC Candidates", ePrint 2026/3050.
- [MindTheGap26] N. Wickramasinghe, F. Li, S. Jha, A. Shaghaghi, "Mind the Gap: Policy vs Reality in Post-Quantum TLS Deployment", ACM IMC 2026, arXiv 2607.29005.
- [Mosca15] M. Mosca, "Cybersecurity in an era with quantum computers: will we be ready?", ePrint 2015/1075.
- [NGCC-ICCS26] ICCS, "NGCC: First-Round Candidate Public-Key Cryptographic Algorithms", 2026-09-20. https://www.niccs.org.cn/niccs/Notice/pc/content/content_2100875480644800512.html
- [NGCC-TR2] M.-J. O. Saarinen, J. Ding, "NGCC Round 1: Independent Report on The First Two Months of public evaluation in the NGCC program", ePrint 2026/3132. https://ngcc.dev/ngcc-dev-tr2.pdf
- [NGCC-XW26] Z. Xiong, M. Wang, "Cryptanalysis of the ICCS NGCC Round-1 Public-Key Candidates", ePrint 2026/2232 (AI-assisted, per its abstract and artifact).
- [NISTIR7620] NIST IR 7620, "Status Report on the First Round of the SHA-3 Cryptographic Hash Algorithm Competition", 2009.
- [NISTIR8240] NIST IR 8240 (round 1 status report), 2019.
- [NISTIR8268] NIST IR 8268, "Status Report on the First Round of the NIST Lightweight Cryptography Standardization Process", 2019.
- [NISTIR8309] NIST IR 8309 (round 2 status report), 2020.
- [NISTIR8413] NIST IR 8413-upd1 (round 3 status report), 2022.
- [NISTIR8528] NIST IR 8528 (additional signatures, round 1), 2024.
- [NISTIR8545] NIST IR 8545 (round 4 status report), 2025.
- [NISTIR8547] NIST IR 8547, "Transition to Post-Quantum Cryptography Standards", final, 2026-10-27.
- [NISTIR8610] NIST IR 8610 (additional signatures, round 2), 2026.
- [Pinnacle26] Webster et al., "Pinnacle", arXiv 2602.11457v2, 2026-05-05.
- [PostAI26] Ruzbahani, Yazdinejad, Karimipour, "Post-AI Cryptography: Is Cryptographic Security Ready for AI-Driven Cryptanalysis?", arXiv 2612.00760, 2026-12-01.
- [PQSecBanks26] PostQuantumSecurity.org, "Is Your Bank Ready for Quantum Computers? We Checked the World's 100 Largest", October 2026. https://www.postquantumsecurity.org/publications/top100banks-pqc-report.html
- [Shaw26] A. Shaw, "Cost of Delay for Post-Quantum Migration", arXiv 2610.09029v1, 2026-10-06.
- [TUe23] "Report on evaluation of KpqC candidates", ePrint 2023/1853.
- [TUe24] "Report on evaluation of KpqC Round-2 candidates", ePrint 2024/2077.
- [UKSectors26] K. Loizou, E. Ghadafi, "Measuring Post-Quantum TLS Deployment Across UK Internet Sectors", arXiv 2608.02147, 2026.

## Appendix A: Ledger Details

**Event classes by process.** Of the 1,299 rows, the classes are:

| class | rows |
|---|---:|
| implementation | 504 |
| structural-flaw | 235 |
| side-channel | 127 |
| break-theoretical | 120 |
| category-drop | 115 |
| break-practical | 106 |
| estimate-drop | 71 |
| claim-refuted | 21 |

NGCC supplies 849 rows, 466 of them implementation findings, because its tracker records one row per finding including code defects. Earlier slices were reconstructed from forum threads, official comments and ePrint. Per-process counts are in `analysis/out/ledger_descriptives.md`.

**NGCC rule mapping.** For each of the 569 finding records parsed from the tracker report [NGCC-TR2] (the report's own summary counts 556), and for the 190 later records taken from the tracker itself (dated 2026-11-22 to 2026-12-07; `data/ledger/NGCC_UPDATE.md`), severity, layer, status and credit line were parsed:
- side-channel and implementation layers map to those classes;
- design-layer Critical findings that were independently confirmed map to `break-practical`, `category-drop` or `break-theoretical` by wording;
- lower severities map to `estimate-drop` or `structural-flaw`;
- withdrawn findings map to `claim-refuted`;
- a row mapped to `break-practical` whose tracker record states a post-attack cost of 2^80 or more is `break-theoretical` (v2.2; seven rows, with stated costs of 2^94 to 2^256). The tracker's "Confirmed" means that a finding was reproduced, not that the attack was run at full size.

Tracker findings dated after the analysis cutoff of 2026-12-07 (204 records to 2026-12-24) are classified in the artifact and enter only the 95-day sensitivity analysis of Section 4.3.

**NGCC attack costs.** `data/ledger/ngcc_costs/` holds the codebook, both coders' sheets and the agreed values for the 119 severe tracker findings (105 to the cutoff, 14 after it). The cost is the smallest work figure the tracker states for a proposed parameter set, in bits; a finding with no stated work figure has none. The two passes agreed on whether a cost is stated for 119 of 119 findings, on its value for 84 of the 85 that state one (the other was settled from the tracker text), and on the below-2^128 call for all. They agreed on the conditional flag for 99 of 119; disagreements were resolved towards "conditional".

**Recall audit.** `notes/recall-audit-2026-12-25/` holds the protocol, the seeded sample, the four searcher reports and the adjudication with the passages read. Confirmed misses by process, of candidates sampled: NIST 2017 1 of 12, additional signatures 2 of 10, KpqC 1 of 5, NGCC 0 of 12. The borderline cases, not applied, are RYDE (a 2024 attack takes the level-I set from 147 to 138 bits against a 143-bit floor, a comparison neither the authors nor NIST draw) and Phoenix (a forum result of 2026-09-30 that the tracker filed on 2026-12-12, after the cutoff). The corrections add three rows (Dilithium, MQOM, HAETAE in KpqC) and reclassify two (SQIsign; HAETAE's additional-signature unit, which held the same finding as a structural flaw). Five candidates gain a first severe event, and first events rise from 126 to 131 of 215.

**Recall census.** The same directory holds the census protocol, the list of the 49 candidates, four searcher reports and `CENSUS_RESULTS.md`. Confirmed: qTESLA (the 2019-04-14 break of the -s sets is rescoped from variant to some-params; the shortfall of the heuristic sets is reclassified from structural flaw to category-drop, at 50 bits against a 95-bit target in the team's own slides) and NTRUEncrypt (a row added, dated after the unit's merge). First events rise from 131 to 132 of 215. Borderline and not counted: LESS (the row is added as a structural flaw, because no source states a cost; counting it would give the additional signatures 27 first events instead of 26), Round5, KINDI, LIMA, a 2022 dual-attack paper on Kyber that the ledger's documented coding choice treats as an estimate change, and four NGCC rows the searcher rated low. The sample audit's two borderline cases are decided: RYDE stays an estimate change (neither its designers nor NIST state a shortfall, unlike SDitH), and Phoenix stays dated at the tracker's date (dated at the forum post, NGCC would have 55 first events instead of 54). Of the 25 design-layer findings rated Critical or High that the tracker dated after the cutoff, Phoenix is the only one that was public for the same candidate before it.

**Practical-break re-read.** All 41 NGCC rows classed as practical breaks were read again, the 22 tracker findings in the tracker's full report text and the other 19 in the ledger's notes of their sources. Three do not report a run on a submitted parameter set and are now theoretical breaks: OPS sign-17-1 ("direct enumeration gives the bounds above without requiring the full searches to be run"), CHAMP hash-04-7 ("no full-size collision was computed by this method") and a UHash second preimage at about 2^464. Two are flagged and kept: NIIKE's run distinguisher on the raw shared key, which is not a key recovery, and Rhyme's run key recovery against a signer written from the specification rather than the submitted one.

**Human validation packet.** `data/ledger/human_validation/` holds 60 severe rows drawn at random (seed 2027), stratified by process: 20 NIST PQC, 10 KpqC, 10 additional signatures and 20 NGCC. For each row a cryptanalyst records:
- whether the date is right;
- whether the class and severity are right;
- whether the technique code is right;
- whether the attack is assumption- or design-level;
- whether the AI/human attribution is right;
- any earlier severe result the ledger lacks.

## Appendix B: Survival Details

**Sensitivity variants.**
- *Strict* keeps human-found or independently confirmed events. It removes only 4 of 54 NGCC first events, because most NGCC notes say "human-confirmed".
- *Human-only* removes every AI-credited event. It is a lower bound on human discovery, not a counterfactual.
- *Submission origin* clocks every scheme from the submission deadline.

**Origin sensitivity.** Moving each cohort's public date by ±30 days changes the 78-day rate (events per scheme-year) as follows:

| cohort | 30 days earlier | as published | 30 days later |
|---|---:|---:|---:|
| NIST 2017 | 1.08 | 1.15 | 1.36 |
| KpqC | 0.87 | 0.93 | 1.00 |
| 2023 signatures | 2.13 | 2.58 | 2.68 |
| NGCC | 3.91 | 6.28 | 11.84 |

The "later" column is not meaningful for NGCC, whose events cluster in its first week. Under an origin 30 days earlier, NGCC still exceeds every earlier cohort.

**Cox model, full follow-up** (all severe; reference structured lattice, KEM, NIST 2017):
- NGCC 4.26 [2.68–6.77], attacker-clustered [2.49–7.30];
- KpqC 1.89 [1.00–3.55], clustered [1.17–3.03];
- additional signatures 1.10.

Because NGCC contributes only early risk sets, its hazard ratio is an early-window estimate.

**Novelty-standardised family contrast.** Table B1 gives the one-year risk of a first event in each family minus that of structured lattices, before and after standardising to the observed mix of established and novel assumptions (57 and 26 of the 83 candidates with a coded `assumption_novel`; four have none). Cells (established / novel): code-based 24 / 6, multivariate 8 / 14, structured lattice 25 / 6. Intervals are percentile intervals from 5,000 bootstrap replicates that resample whole attacker groups, or whole sources, of each scheme's first event under that definition.

**Table B1.** One-year risk difference against structured lattices, pre-NGCC KEM and signature candidates: unadjusted, standardised for assumption novelty, and the standardised value's attacker-cluster bootstrap intervals (95%, and Bonferroni for six contrasts).

| contrast | unadj. | std. | 95% CI | Bonferroni |
|---|---:|---:|---|---|
| all severe, code | +0.21 | +0.30 | +0.08 to +0.51 | −0.00 to +0.57 |
| all severe, multiv. | +0.30 | +0.21 | −0.15 to +0.54 | −0.24 to +0.65 |
| strong, code | +0.31 | +0.36 | +0.11 to +0.57 | +0.00 to +0.63 |
| strong, multiv. | +0.34 | +0.21 | −0.07 to +0.52 | −0.17 to +0.62 |
| practical, code | +0.24 | +0.25 | +0.02 to +0.48 | −0.10 to +0.53 |
| practical, multiv. | +0.31 | +0.22 | −0.04 to +0.51 | −0.11 to +0.63 |

Aalen–Johansen estimates with non-security elimination as a competing event agree with these estimates to within 0.002, because few candidates leave within a year. Leaving out one process at a time, the standardised code-based contrast ranges over +0.35 to +0.39 (strong) and +0.14 to +0.38 (all severe). Resampling whole sources in place of attacker groups gives Bonferroni intervals of +0.01 to +0.64 (strong, code-based) and −0.01 to +0.57 (all severe, code-based). Among candidates with established assumptions alone, the code-based contrast is +0.22 (−0.04 to +0.46) under the strong definition and +0.05 (−0.23 to +0.34) under all severe: both intervals span zero (the first one's lower end was −0.00 in v2.2 and +0.00 in v2.3), so the standardised excess leans on the twelve novel-assumption candidates. The all-severe rows moved in v2.2 because the recall audit gave one more structured-lattice candidate (HAETAE) a severe result within its first year. An automated re-analysis of the v2.1 artifact (Argus Lab, December 2026) first ran this check with a different clustering, by the first-listed analyst of each first event; there, on the v2.1 ledger, the all-severe code-based interval reached zero (Bonferroni lower limit −0.04) while the strong one did not. We therefore treat the strong-definition code-based contrast as the robust result and the others as descriptive.

The corresponding adjustment for security proofs is not identified. By `has_security_proof` (yes / partial / no) the population is: code-based 11 / 14 / 5, multivariate 3 / 8 / 11, structured lattice 21 / 10 / 0. With no structured-lattice candidate lacking a proof, the effect of a proof cannot be separated from family. (As of v2.4 the feature itself is known to be unreliable: Appendix J.)

**Table B2.** The strong definition and the cost rule: risk of a first strong result within 78 days, NGCC relative to earlier cohorts (attacker-cluster bootstrap 95% CI).

| cost rule | NGCC | NGCC / 2023 | NGCC / 2017 |
|---|---:|---|---|
| v2.1 coding (no tracker costs) | 23/84 | 0.80 [0.27–1.75] | 1.43 [0.46–3.24] |
| coded costs, below 2^128 (Table 4) | 34/84 | 1.19 [0.52–2.41] | 2.11 [0.88–4.52] |
| coded costs, below 2^120 in every cohort | 29/84 | 1.09 [0.42–2.37] | 1.80 [0.67–3.95] |
| below 2^128, conditional NGCC costs set aside | 25/84 | 0.87 [0.28–1.86] | 1.55 [0.49–3.48] |

*The earlier cohorts have 14/41 and 14/73 in every row except the third, where the 2023 signatures have 13/41. The first row applies v2.1's cost coding to the corrected ledger.*

**Table B3.** First severe results within 78 days by coded maturity stratum (events / candidates), and the cohort comparison standardised to NGCC's mix of strata. *The proof half of these strata is not reliable (Section 4.3, Appendix J); the table is kept for the record, and the comparison that stands is the one standardised on novelty alone, given below it.*

| stratum | NIST 2017 | 2023 signatures | NGCC |
|---|---:|---:|---:|
| established assumption, no full proof | 5/20 | 2/3 | 14/20 |
| established assumption, full proof claimed | 1/29 | 1/18 | 23/42 |
| novel assumption, no full proof | 9/18 | 9/14 | 3/4 |
| novel assumption, full proof claimed | 0/2 | 3/6 | 14/18 |

Standardised ratio, NGCC observed over the risk expected from the earlier cohort's strata (crude ratio in brackets): against NIST 2017, 6.4 [2.9–15.6] for all severe (3.0), 4.9 [1.9–12.8] for strong (2.0) and 5.3 [1.4–27.5] for practical breaks (1.6); against the 2023 signatures, 2.0 [1.1–6.6], 1.4 [0.6–5.3] and 1.3 [0.4–19.3]. Four NIST-2017 merged successors have no coded features and are left out, which is why the crude ratios differ slightly from Table 4. Intervals are attacker-cluster bootstrap intervals over the 86–95% of replicates in which every stratum NGCC occupies is also occupied in the earlier cohort.

Standardised on assumption novelty alone (added in v2.4): against NIST 2017, 3.09 [1.80–5.81] for all severe (crude 2.96), 2.10 [0.97–4.24] for strong (1.99) and 1.77 [0.54–4.72] for practical breaks (1.64); against the 2023 signatures, 2.45 [1.38–4.89], 1.78 [0.81–3.78] and 1.60 [0.47–5.61]. Novel-assumption candidates: 20 of 69 in NIST 2017, 20 of 41 in the 2023 signatures, 22 of 84 in NGCC.

![Figure 6. Kaplan–Meier cumulative probability of a first severe event by process cohort, clocked from public release (left: first year; right: full window; shaded: 95% CI).](figures/fig2_km_cohorts.png)

## Appendix C: Estimator History

We re-ran 55 commits of the community estimators (35 of `lattice-estimator`, 2021-10 to 2026-11; 20 of `lwe-estimator`, 2017-07 to 2022-05) in era-matched Sage containers, on frozen FIPS 203/204 key-recovery instances. That is 7,051 runs, of which 142 failed on API mismatches. Only the ADPS16 core-SVP models span the whole period; the 2017-07 point uses a different uSVP condition and 2018 is the baseline.

**Table C1.** Estimated security (log2) at the 2018 and 2026 estimators.

| parameter set | ADPS16 classical 2018 → 2026 | bits lost | MATZOV 2022 → 2026, bits lost |
|---|---|---:|---:|
| Kyber-512 | 118.8 → 115.5 | 3.3 | 0.7 |
| Kyber-768 | 181.9 → 174.3 | 7.6 | 4.6 |
| Kyber-1024 | 255.2 → 241.8 | 13.5 | 8.8 |
| Dilithium-2 | 124.1 → 122.6 | 1.5 | 0.1 |
| Dilithium-3 | 182.2 → 180.2 | 2.0 | 0.0 |
| Dilithium-5 | 252.0 → 245.1 | 6.9 | 4.0 |

All of the loss is one step, at the 2024-02 commit, when dual-hybrid and BDD attack paths entered the estimator. The primal uSVP estimate for Kyber-512 is 2^118.6 at the head, against 2^118.8 in 2018. The heuristics behind dual-sieve attacks have been disputed (the ledger records the refutation as `claim-refuted`). The table therefore measures the estimator's attack coverage. It is not a rate of cryptanalytic progress, and it is not comparable to GAUGE's 9.79 bits per year for the asymptotic sieving exponent.

![Figure 7. Minimum estimated attack cost for ML-KEM parameter sets (ADPS16 classical core-SVP) by estimator commit date, frozen FIPS 203 parameters.](figures/fig6_estimator_history.png)

## Appendix D: Quantum Resource Frontier

A log-linear fit to the six comparable RSA-2048 estimates (2012–2026; surface or QLDPC code, 10^-3 error rate, 1 µs cycle, about a day of runtime) gives −0.264 ± 0.035 log10 per year. That is 1.84× fewer physical qubits per year, a halving about every 1.1 years. The decline comes in three steps (2019, 2025, 2026), and the last is a change of architecture. Hardware is about three orders of magnitude short: the largest gate-based devices have about 100 physical qubits, and 48 error-corrected logical qubits have been demonstrated. Trend-crossing years depend on an assumed capability doubling time and are kept in the artifact only. The model takes CRQC arrival from expert survey scenarios [GRI25].

![Figure 8. Physical qubits required to factor RSA-2048 in published resource estimates, 2012–2026. Blue: comparable assumptions; grey: other hardware models or runtimes.](figures/fig5_rsa2048_frontier.png)

## Appendix E: Common-Mode Codings

**Table E1.** Share of A's assumption-level breaks whose technique also broke ≥ 2 schemes in B, by coding. C1: decryption failures assumption-level; C2: design-level; C3: C2 with Giophantus (an indeterminate-equation scheme filed as multivariate) moved to "other". Brackets: 95% joint scheme-cluster bootstrap.

| pairing | n_A (C1/C2) | C1 any time | C2 any time | C3 any time | C2 within ±1 y |
|---|---|---|---|---|---|
| lattice → code | 16 / 13 | 0.19 [0–0.36] | 0 | 0 | 0 |
| code → lattice | 24 / 17 | 0.29 [0–0.44] | 0 | 0 | 0 |
| lattice → multivariate | 16 / 13 | 0.19 [0–0.33] | 0.23 [0–0.42] | 0.23 [0–0.40] | 0 |
| multivariate → lattice | 17 / 17 | 0.24 [0–0.40] | 0.24 [0–0.38] | 0.19 [0–0.33] | 0.06 |
| lattice → hash, isogeny, symmetric | 16 / 13 | 0 | 0 | 0 | 0 |
| code → multivariate | 24 / 17 | 0.04 | 0.06 [0–0.18] | 0.06 [0–0.19] | 0 |

The original analysis (`analysis/out/diversity*.md`) is kept for provenance. It counted events rather than schemes, used a single-scheme link threshold, included retracted claims and coded FuLeeca by its cost metric. Its lattice→code 0.50 and lattice→multivariate 0.68 are superseded.

## Appendix F: Prediction Details

All splits test only cohorts observed for the whole window (Table F1).

**Table F1.** Test-set AUC [95% bootstrap CI], penalised logistic regression on hard features against the family-only baseline.

| train → test (window) | n | base rate | family only | hard features | calibration gate |
|---|---:|---:|---|---|---|
| NIST 2017 + KpqC → 2023 signatures (365 d) | 39 | 0.51 | 0.58 | 0.80 [0.65–0.92] | fail |
| NIST 2017 → 2023 signatures (365 d) | 39 | 0.51 | 0.51 | 0.78 [0.62–0.91] | fail |
| NIST 2017 + KpqC → 2023 + NGCC (78 d) | 125 | 0.55 | 0.57 | 0.70 [0.62–0.79] | fail |
| pre-NGCC → NGCC (78 d) | 84 | 0.64 | 0.60 | 0.68 [0.56–0.81] | fail |

For the first row, the paired bootstrap difference against family-only is 0.22 [0.02–0.41] and the permutation null has its 99th percentile at 0.79 (p ≈ 0.010). A Cox model on the same features reaches a concordance of only 0.59: features discriminate *whether* a candidate fails within a year far better than *when*. Gradient boosting did not improve on the penalised logistic model. Of the 246 schemes with coded features, 108 have low-confidence features, mostly NGCC schemes whose affiliations the specifications omit.

![Figure 9. Predicting a severe event from submission-time features: test-set AUC (bootstrap 95% CI) for the family-only baseline and logistic models, across temporal splits that include only cohorts observed for the whole window. Dashed line: the pre-registered 0.70 threshold; dotted line: chance.](figures/fig10_predict.png)

## Appendix G: Additional Model Results

**Quantum scenarios** (posterior-predictive hazard, ρ = 0, 10-year secrets). Classical / PQ-only / classical+PQ exposure:
- *CDN/cloud-hosted*: slow CRQC 0.33 / 0.37 / 0.16; GRI-mid 0.58 / 0.41 / 0.28; fast CRQC 0.75 / 0.43 / 0.36.
- *State governments*: slow CRQC 0.33 / 0.33 / 0.26; GRI-mid 0.58 / 0.51 / 0.47; fast CRQC 0.75 / 0.63 / 0.61.

**Common-mode scenarios** (point hazard). PQ+PQ / classical+PQ+PQ exposure for CDN/cloud-hosted services at ρ = 0, 0.2, 0.5 and 0.7:
- PQ+PQ: 0.17, 0.21, 0.26, 0.30;
- classical+PQ+PQ: 0.13, 0.15, 0.19, 0.21.

For public-sector banks the same are PQ+PQ 0.36, 0.38, 0.41, 0.42 and classical+PQ+PQ 0.34, 0.35, 0.37, 0.38, against classical+PQ 0.41.

Full tables are in `analysis/out/mosca_mc_*.md` and `robustness.md`.

## Appendix H: Reproducibility

Everything is regenerated by `analysis/run_all.sh`, which runs the scripts in the order in the README:
- tracker update, cost coding and audit corrections (new in v2.2), census corrections (new in v2.3);
- ledger merge;
- survival variants;
- late life;
- 78-day ratios;
- migration fit;
- Monte Carlo scenarios;
- robustness;
- common mode (`diversity_robust.py`);
- prediction;
- the v2.2 analyses (novelty-standardised contrast, strong-definition sensitivity, 95-day window, maturity-standardised cohorts);
- the pre-registered analyses of Appendix J (added in v2.4 to v2.8; about 30 minutes of bootstrap, of about 45 for the whole pipeline);
- figures.

`paper/NUMBERS.md` maps every number in this paper to the output file it comes from. Raw per-host scan data is not released.

## Appendix I: Changes After Simulated Review

Before this version, three independent AI reviewers (a cryptanalyst, a statistician and a measurement referee) reviewed v1 and the code. Their findings changed the following:

1. **Prediction test-set leak (fixed).** v1's 365-day test set kept NGCC candidates that broke and dropped those that had not, because no NGCC scheme had a year of follow-up. Its AUC of 0.84, top-20% precision of 1.0 and calibration failure were artefacts. v2 tests only fully observed cohorts (Section 4.4).
2. **Strong definition (fixed).** The code counted theoretical breaks of unknown cost as "strong", contrary to the text; 99 strong first events become 83. The NGCC excess disappeared under the corrected definition; v2.2 revises this again once NGCC costs are coded (item 3 of the v2.2 list below).
3. **Merged successors (fixed).** NTRU, Round5, LEDAcrypt and ROLLO were described as separate units but were absent. They are now included, with 41 post-merge events re-pointed, adding the ROLLO and LEDAcrypt breaks.
4. **Common mode (withdrawn and rebuilt).** v1's lattice→code 0.2–0.5 and lattice→multivariate 0.68, and the policy claim built on them, are withdrawn (Section 5).
5. **Cohort ratios.** v1's "2–5× faster" used rate ratios on front-loaded hazards without attacker clustering. v2 reports risk ratios with clustered intervals under three definitions.
6. **"A lone PQ KEM can be worse than RSA."** v1 rested this on the upper 95% limit alone. v2 integrates the posterior: true in 14–20% of plausible worlds for structured lattices, and in slow-CRQC scenarios.
7. **Lattice late-life coding.** The inconsistent coding of NIST IR 8413 re-estimates is now reported (Table 3).
8. **India measurement.** The PQ definition was misdescribed in v1 (it is server selection under a browser-like offer). Entity-clustered intervals were added, target counts reconciled and the scan policy corrected.
9. **Also fixed:** the MLWE population label; the provenance of the fresh-replacement curve; the migration fit, now on final scan levels with the slow-sector rate varied; references verified and completed.

A second-round review of v2 then led to these further corrections: Mirath is clocked from its merge date; a practical-breaks-only cohort comparison was added and the strong-definition result reworded (the NGCC tracker rarely records costs); the common-mode and classical-leg statements were reworded (the latter holds by construction); attacker-clustering figures were recomputed on the v2 event set; Figure 1 now plots the same event set as Table 1; the prediction section reports a paired test against family-only and logs a deviation from the pre-registration; and a dozen numbers were corrected.

**Changes in v2.2 (25 December 2026).** Each number that moved is traced to one of these changes in `data/ledger/CORRECTIONS.md`.

1. **NGCC window completed.** v2.1 took its tracker rows from a report whose period ends on 2026-11-20 but analysed every cohort to 2026-12-07, so the last 17 days of the 78-day NGCC window were under-recorded. The 190 tracker findings dated in that gap are now in the ledger. Seven are severe, and four candidates gain a first severe event (BRA, CEDRUS+C, COMPASS-KEM and ZEN; the last two on unconfirmed estimates a few bits below a 384- or 512-bit level). NGCC first events go from 50 to 54 of 84, and the all-severe risk ratio against NIST 2017 from 2.90 to 3.13. All 569 earlier tracker rows were re-checked against the tracker: none was withdrawn or re-dated.
2. **Recall audit and four corrections** (Section 3, Appendix A). Three rows added (Dilithium 2021, HAETAE in KpqC 2024, MQOM 2026) and two reclassified (SQIsign; HAETAE's additional-signature unit). The ledger has 1,296 rows against v2.1's 1,103, and first severe events go from 122 to 131 of 215 with item 1. Because three of the five affected candidates are structured lattices, the family hazard ratios fall from 2.3 and 2.7 to 2.1 and 2.2; the broad late-life rate for structured lattices rises from 0.031 to 0.081 per year (Table 3); and the one-year prediction AUC falls from 0.87 to 0.83. Nothing changes under the strong definition, in the strong late-life hazard, or in the migration model's inputs.
3. **NGCC attack costs coded** (Section 3). v2.1 concluded that the NGCC excess "disappears" under the strong definition while noting that the tracker rarely recorded costs. With costs coded by two passes, 34 NGCC candidates have a strong first result within 78 days, not 26, and the ratio against NIST 2017 is 2.11 [0.84–4.46], not 1.61 [0.44–3.72]. The pooled one-year strong probability moves from 0.38 to 0.41. The harmonised definition now removes more NGCC events (44 of 84 remain; v2.1 had 47 of 84), because more rows have a known cost at or above 2^256.
4. **Seven "practical breaks" were not practical.** v2.1's rule read the tracker's "Confirmed" as "attack run". Seven such rows state costs of 2^94 to 2^256 and are now theoretical breaks. NGCC candidates with a practical break within 78 days go from 24 to 21, and the ratio against NIST 2017 from 2.09 (Katz 1.07–4.07) to 1.83 (Katz 0.92–3.62). v2.1's statement that the practical-break excess had a Katz interval excluding 1 is withdrawn.
5. **New analyses.** Family contrast standardised for assumption novelty (Section 4.2, Table B1; first run by an automated re-analysis of the v2.1 artifact, Argus Lab, and re-implemented here on the artifact's own survival code); the cost-rule sensitivity of the strong definition (Table B2); NGCC followed to 95 days; and the cohort comparison standardised for coded maturity (Table B3).
6. **Two code defects.** A withdrawn tracker record could retract a different finding from the same source; no v2.1 number was affected, and the 95-day run exposed it. The competing-risks step failed on tied event times once the data changed; it now runs, with the same v2.1 result.
7. **Stale figures.** Table 3 of v2.1 gave 80.4 and 55.9 scheme-years where the artifact's own output gave 79.6 and 55.1.
8. One forum sender's e-mail address was removed from the ledger notes.

**Changes in v2.3 (25 December 2026).** Items 19 to 24 of `data/ledger/CORRECTIONS.md`.

1. **Recall census** (Section 3, Appendix A). The 49 no-event candidates that the v2.2 sample did not draw were searched under the same protocol. qTESLA gains a first severe event: a practical break at age 1.3 years that the ledger had held as an attack on a variant, although the broken parameter sets were submitted ones. A second qTESLA row is reclassified, and rows are added for NTRUEncrypt (severe, but after the unit's merge) and LESS (not severe). The ledger has 1,298 rows and 271 severe rows on KEM and signature candidates, and first severe events go from 131 to 132 of 215. Because qTESLA is a structured lattice, the family hazard ratios move from 2.10 and 2.23 to 2.05 and 2.12, and the two-year probability for structured lattices from 0.48 to 0.53. v2.2 estimated that the unsampled candidates held "about five" missed events; the census found two.
2. **Practical-break re-read** (Section 3, Appendix A). Three more NGCC rows labelled practical breaks were not run on a submitted parameter set: OPS and two hash-function findings. NGCC candidates with a practical break within 78 days go from 21 to 20 of 84, and the ratio against NIST 2017 from 1.83 to 1.74.
3. **The two borderline cases of the v2.2 audit are decided** (Appendix A). Neither is applied. The check of tracker dating that Phoenix prompted found no other case among 25 findings.
4. **Intervals.** The corrections add attacker groups, so the attacker-clustered bootstrap intervals move in the second decimal throughout. Two interval ends that sat just below a boundary in v2.2 now sit just above it with unchanged counts (the 95-day strong ratio, 0.96 to 1.02; the established-assumption contrast, −0.002 to +0.005). We read neither as a result.
5. **What follows from qTESLA's event.** qTESLA now leaves the risk set at 1.3 years. The structured-lattice late-life exposure falls from 35.1 to 34.5 scheme-years (the strong rate stays 0.029 per year, its upper limit moves from 0.159 to 0.162; the broad rate from 0.081 to 0.083), and the model's figures move by at most a point (Table 6; "14–20% of plausible worlds" becomes 15–21%). The probability of a first severe event in the year after surviving one moves from 0.22 to 0.25. The log-rank p across groups moves from 0.027 to 0.037, and the Schoenfeld test no longer rejects proportional hazards for code-based designs (0.048 to 0.064). In Section 5, NTRUEncrypt's decryption-failure row moves lattice → code under coding C1 from 0.15 to 0.20.

**Changes in v2.4 (26 December 2026).** No ledger row changed.

1. **A pre-registered search, five attempts, no result** (Appendix J). The scripts and outputs are in the artifact, and the log of every attempt is `notes/breakthrough-search/LOG.md`.
2. **The proof feature failed a blind re-coding** (κ = 0.40 on 64 candidates). Withdrawn: the maturity-standardised ratio of 6.4, the statement that NGCC submissions claim proofs more often (71% against 45%), and "a claimed proof marked the survivors of earlier processes; it did not in NGCC". Section 4.3 now standardises on assumption novelty alone (3.1 against NIST 2017, where the crude ratio is 3.0). The abstract and conclusion say "novelty of their assumptions" where they said "maturity features".
3. **Related work.** Potvin's pre-registered survival analysis of 67 deployed primitives appeared on 14 December 2026 and is now cited.

**Changes in v2.5 (26 December 2026).** No row of the post-quantum ledger changed.

1. **An outside baseline.** The first severe result against each first-round candidate of SHA-3 2008, CAESAR 2014 and NIST lightweight 2019 was coded by two passes (`data/ledger/competitions/`) and compared with NGCC (Section 4.3; Appendix J, attempt 6). The pre-registered test did not pass. The abstract, Section 4.3 and the conclusion now say that the 3.1× headline is against a low baseline, that the ratio is 2.15 against the three pooled and 1.64 against SHA-3, and that NGCC's hash track shows no excess over SHA-3.
2. **The adversarial review of attempt 5** is reported in Appendix J; its verdict was "weakened".
3. **Reproduction.** The full pipeline, including the six search analyses, was re-run on 26 December and reproduced every data and output file of this version byte for byte. (As first written, this item described the v2.4 run, which predates the sixth analysis; corrected in v2.6.)

**Changes in v2.6 (27 December 2026).** No row of the post-quantum ledger changed.

1. **Corrections from an independent check of every number changed since v2.3** (258 numbers; 250 matched). The two that matter: ten of the twenty early SHA-3 results are dated before NIST posted the candidates and count as day 0 under the rule written before coding, which Section 4.3 now states with the alternatives (19 of 51 from the submission deadline; 10 of 51 after the posting only); and the statement that NIST's count of lightweight forgeries agreed with ours rested on a coincidence of totals and is rewritten. Smaller ones: "none passed its test" (one did), "the slow case" (KpqC is lower), the range of multiples in the defensible statement, 44 cases for 42 + 2, the two counts (33 and 35) of first events set by three groups, Potvin's unit, and three stale references to "this version".
2. **The proof statement, measured** (`data/ledger/proof_statement/`; Appendix J, attempt 7). Two blind readers coded what all 215 specifications state (κ = 0.92). The pre-registered test passed (hazard ratio of a core break 0.35 for specifications that state full-scheme security); the adversarial review narrowed it to an association that is mostly design family. Reported as that.
3. **The cohort comparison standardised on the new coding** (Section 4.3), in place of the feature withdrawn in v2.4. With the two blind-coded features the standardised 78-day ratio is 3.3 (1.6–8.0) against NIST 2017 and 2.5 (1.2–5.4) against the 2023 signatures; the 6.4 of v2.2 is not recovered.
4. **Three more human-era baselines** (`data/ledger/competitions2/`; Section 4.3; Appendix J, attempt 8): AES 1998, eSTREAM 2005 and the Password Hashing Competition 2014. With nine competitions NIST 2017 sits at the human-era mean; the statement of v2.5 that it was a low baseline is corrected in the abstract, Section 4.3 and the conclusion. The pre-registered competition-level test did not pass (p = 0.17).
5. **An independent replay** (Section 4.3): what CryptanalysisBench's agents found in 45 unbroken candidates of 2017, and what that implies for the comparison of cohorts.
6. **What kind of event, by family** (Section 4.2; `analysis/core_by_family.py`): an exploratory split of the family contrast into results aimed at the hardness problem and design-level results, with the corrections of an adversarial review (`notes/breakthrough-search/ADVERSARY_FAMILY_report.md`).
7. **Reproduction.** The full pipeline (`bash analysis/run_all.sh`, 42 steps including the eight search analyses, run through the memory cap) was re-run after the last analysis was added. It exits 0 and reproduces every data and output file of this version, the pre-registered tables of attempts 7 and 8 included.

**Changes in v2.7 (27 December 2026).** One row added to the ledger (item 25 of `data/ledger/CORRECTIONS.md`).

1. **GCKSign's first severe event re-dated.** The ledger dated it at a report of December 2023 that we could not open. The result is a post to the KpqC bulletin of 26 December 2022 (key recovery at 2^65, 2^56 and 2^121 in the core-SVP model against claims of 2^125, 2^183 and 2^267, accepted by the designers three weeks later), which now has a row of its own. GCKSign's first severe event moves from day 366 to day 25 after public release, KpqC's 78-day count from 2 to 3 of 17, and every figure that depends on them was regenerated; most changes are in the second decimal or smaller. The exceptions are the KpqC rows, the hazard ratios for core results by family (Section 4.2: 5.2 and 13.6 become 4.6 and 11.6), the prediction model, which is trained on KpqC (one-year AUC 0.83 to 0.80; the calibration gate now fails on the primary cell), and the established-assumption contrast, whose interval now spans zero. Three figures in the abstract follow from the KpqC row: NGCC's multiple of the pooled human-era rate (2.7× to 2.6×, with 90 instead of 89 of 368), the mean of the nine rates (21% to 22%, so NIST 2017 is close to that mean, no longer at it) and the competition-level p-value (0.17 to 0.18). Part of the movement in attacker-clustered intervals has a second cause, found while this version's numbers were being checked: ten candidates have two attacker groups on the day of their first severe event, and the analysis chose between them with a sort that did not keep ties in ledger order, so adding one unrelated row reassigned eight of them. The sort is now stable; the counts of Section 4.3 (33 of NGCC's 54 first events from three groups, 19 groups in all) are the stable ones. No conclusion depends on the choice, but every attacker-clustered interval printed before v2.7 carried that arbitrary tie-break. The error was found by the adversarial reviewer of attempt 9 and read at the source. It is of a kind the recall audit could not see, because the candidate was not recorded as unbroken.
2. **Attempt 9** (Appendix J; `data/ledger/known_technique/`): the share of first severe results obtained with techniques already published at release. Passed its pre-registered test narrowly and was broken as a claim by adversarial review; reported as a description.
3. **Reproduction.** The full pipeline (44 steps) was re-run on the corrected ledger and exits 0; the outputs of this version are those of that run.

The pre-registration, the review triage (`notes/review-2026-12-07/TRIAGE.md`) and all superseded outputs are kept in the artifact.

**Changes in v2.8 (27 December 2026).** No change to the ledger or to any earlier number.

1. **Attempt 10** (Appendix J; `data/ledger/attack_record/`; `analysis/attack_record.py`): whether a design team's prior attack record predicts a first severe result, on the 131 candidates of the three earlier processes. Inconclusive: hazard ratio 0.33 with a 99.5% attacker-cluster interval of 0.07–1.43; 118 of 131 teams have such a record.
2. **Attempt 11** (Appendix J; Section 4.4; `data/ledger/replay_benchmark/`; `analysis/replay_score.py`): the risk score of Section 4.4 against the ten candidates an independent AI replay beat. Inconclusive: area under the curve 0.55, p = 0.32. One sentence added to Section 4.4 to say so.
3. **Reproduction.** `analysis/run_all.sh` runs 46 steps (32 lines in the script; the survival script runs eight times and the Monte Carlo six).

## Appendix J: The Pre-Registered Search After v2.3

After v2.3 we asked whether the ledger could support a result that changes a decision, and tested eleven questions in turn. For each, the question, the data, the test and the meaning of yes and no were written and committed before anything was computed (`notes/breakthrough-search/PREREG_01` to `11`; the log is `LOG.md`). Each attempt had one primary test, judged at the 99% level for the first five (a Bonferroni allowance for five attempts), at 99.17% for the sixth, 99.29% for the seventh, 99.375% (p below 0.00625) for the eighth, 99.44% for the ninth, 99.5% for the tenth and p below 0.0045 for the eleventh. None is established. They are reported here because a search that shows only its success cannot be judged. Our own figures below are from the ledger of this version; figures quoted from the adversarial reviewers are theirs, computed on the ledger as it stood when they reviewed (before the correction of v2.7).

**Attempt 1. What kind of findings make up the AI-era excess? Inconclusive.** We classed each candidate's first severe event within 78 days as an attack on the core mathematics or as a design-level finding (an undersized digest or seed, a missing check, a proof or transform gap, leaky signing, a protocol flaw), under the split of Section 5 (coding C1) and under a stricter one that also counts key recovery from exposed structure as core (coding S). The test was whether the design-level share is higher in NGCC than in the three earlier processes together. It is higher in the point estimate, 36 of 54 against 16 of 33 under C1 and 34 of 54 against 10 of 33 under S, but the 99% attacker-clustered intervals for the difference include zero (−0.18 to +0.51, and −0.05 to +0.64). Described without a test: under coding S, 39 of 84 NGCC candidates had a design-level severe finding within 78 days against 3 of 73 in NIST 2017 (11×, clustered 4.1–39.6), while 25 of 84 against 12 of 73 had a core one (1.8×, 0.8–4.0); for practical breaks the core ratio is 0.76 (7 of 84 against 8 of 73). The pooled earlier group hid a difference between its parts (design share 3 of 15 in NIST 2017 and 6 of 15 in the 2023 signatures). Having seen that, we did not test NGCC against NIST 2017 alone.

**Attempt 2. Does a first severe result predict an independent second one? Inconclusive.** A second event counted as independent if it came later, from a different attacker group, by a different technique. In a Cox model stratified by process, the hazard of such a second event relative to a first event at the same age is 0.73 (99% interval 0.41–1.22; 37 second events among 131 candidates observed after a first). We had expected a ratio of 2 to 4. The data give no support to "one strike predicts another", and cannot establish the opposite.

**Attempt 3. Do design-level findings predict a later break of the core mathematics? Inconclusive.** Hazard ratio 1.15 (99% interval 0.30–3.49), on 13 exposed events. The question cannot be answered here.

**Attempt 4. Would the largest parameter set have saved a deployer? Inconclusive.** A larger parameter set is often chosen as a hedge against cryptanalysis. For the 92 candidates that had a strong first event before the v2.7 correction (GCKSign, the 93rd, is not coded; its largest set was put at 2^120.6, below 2^128), two independent passes read the primary sources and coded the fate of the highest-security parameter set (agreement 0.91, κ = 0.85; the 42 cases not coded "falls" by both, and two coded "falls" with different security levels, were read a third time). Among the 84 candidates that offered more than one security level, the top set fell below 2^128 in 42, kept 2^128 or more in 25, and is unknown in 17, because no source evaluates it. Counting the unknown cases as survivors, the share not fallen is 0.50, and its one-sided 99% limit of 0.63 is above the 0.5 that "the hedge usually fails" needed; the share that survived outright is 0.30, far from the 0.5 that "the hedge usually works" needed. Described without a test: where the first strong event was a break that was run, the top set survived in 2 of 36 cases and fell in 27; where it was an estimate below 2^128, it survived in 23 of 48. A deployer of the largest set would have kept 128 bits in something between three and five of every ten strong breaks, and almost never when the break was one that someone actually ran. This says nothing about incremental attacks that leave every set above its level, where a larger set keeps its margin by construction.

**Attempt 5. What does a claimed security proof predict? Passed its test, then failed the measurement check: not established.** The test asked whether candidates that claimed a full reduction (`has_security_proof = yes`, 121 of the 200 coded candidates) have a lower hazard of a break of their core mathematics. The hazard ratio is 0.33 (99% attacker-clustered interval 0.17–0.59), and for design-level findings 0.94 (95% interval 0.45–1.73). Three checks followed, each fixed before it was run. A literature search found no earlier measurement of this relation [Bernstein23 notes its absence]. A blind re-coding of the proof feature from the submitted specifications, for 64 candidates drawn at random, was to count against the result if Cohen's κ fell below 0.6. It is 0.40 (agreement 72%). The association is present under either coding (0.33 with the feature file; 0.29 with the second coder's values substituted), and disagreement is unrelated to the outcome, so the first coder did not code with the outcome in mind. But the two coders are not measuring the same thing. The feature's definition joins two questions: whether the specification states a security theorem for the full scheme, and whether the assumption under that theorem is a studied problem or one of the submission's own. Ten of the eighteen disagreements turn on the second. With that clause inside it, "fewer core breaks among proof-claimers" is in part "fewer core breaks among schemes on studied assumptions", which Section 4.2 already reports. Post hoc, the ratio also weakens to 0.57 (95% interval 0.34–0.97) when design family is adjusted for. We therefore claim nothing about proofs, and withdraw the three statements of v2.2 and v2.3 that used this feature (Section 4.3). An adversarial re-analysis by a fresh reviewer, given only the data and the claim, reached the same end by another road. The estimate reproduces, but it is carried by the 28 candidates coded as having no proof at all, 24 of which were core-broken: full against partial proofs alone gives 0.55 (99% interval 0.25–1.23), and 0.94 once family is adjusted for. Reading the 79 specifications coded partial or none, the reviewer found 29 to 40 that state a full reduction. Its verdict was "weakened".

**Attempt 6. Is the AI-era early break rate out of range for a human-era open competition? Inconclusive.** This attempt brought new data: the first severe result against each first-round candidate of SHA-3 2008, CAESAR 2014 and the NIST lightweight process of 2019, coded by two independent passes (agreement 0.99, κ = 0.99; one 78-day disagreement and seven date disagreements settled by a third reading). A severe result is an attack on a primary security goal the submission claims, on the full primitive, in the claimed model, below the claimed level; reduced-round and component-only attacks, distinguishers, length-extension and nonce-misuse attacks on schemes that claim no misuse resistance are not counted. The test was whether NGCC's 78-day risk exceeds the pooled risk of the three, with both a Katz interval and an attacker-clustered interval above 1 at the 99.17% level. The ratio is 2.15; the Katz interval is 1.47–3.15 and the clustered one 0.94–3.71. NGCC is above each competition singly. The clustered interval fails because NGCC's first events come from few hands. The numbers are in Section 4.3, where they qualify the headline comparison. A literature search found no earlier comparison across competitions under one definition; the framing is Bernstein's [Bernstein20], who defines the probability of a break within M months of a proposal and gives one data point, five of the fifteen AES submissions within twelve months. For SHA-3 the one dated count that exists agrees with ours: the SHA-3 Zoo's table for day 70 shows 21 candidates with a below-generic result, two of them near-generic results on CubeHash and JH that we do not count. For the lightweight round, NIST's report [NISTIR8268] lists forgery attacks on 13 candidates over the whole round, without dates. That the number equals our 13 is a coincidence: seven of NIST's thirteen are among ours, four we date between day 84 and day 118, and two (REMUS and TGIF) we do not count, because the designers' stated bounds already allowed the attack; the other six of ours are not in NIST's forgery list.

**Attempt 7. Does a stated full-scheme reduction predict fewer core breaks? Passed its test; narrowed by the adversarial review to an association that is mostly design family.** Attempt 5 left a question: was the association real and only the measurement bad? We built the measurement. A codebook separates the two things the old feature mixed: whether the specification states, as a theorem or an explicit claim with a proof, a sketch or a citation, that the full scheme meets its claimed notion (`full`, against statements for building blocks only, or none), and whether the assumption under it was studied before the submission or is the submission's own. Two readers coded all 215 specifications as submitted, without access to the ledger or to anything that later happened to a candidate; every specification was obtained. Two exceptions to that blindness are built in or were found afterwards: five units are merged schemes read from their first, later-round specification, so the readers knew those had advanced, and one reader's note calls a candidate withdrawn. They agree on full against not for 209 (0.97; Cohen's κ = 0.92, against the bar of 0.6 fixed in advance), and a third blind reader settled the six disagreements before any outcome was looked at. The readers differ on the assumption code for 14 candidates (κ = 0.88), of which 13 remain disputed after the third reading and are counted as the submission's own, and on building-block-only against none for one (LUOV), which the rule did not send to the third reader. 166 specifications state full-scheme security: 51 of 73 in NIST 2017, 27 of 41 additional signatures, 12 of 17 in KpqC and 76 of 84 in NGCC.

The test was the one of attempt 5, at the 99.29% level for a seventh question. Candidates with a full statement had 57 first core events among 166, those without 29 among 49: hazard ratio **0.37** (attacker-clustered bootstrap 95% 0.21–0.61, 99.29% 0.18–0.77). The association appears in the earlier processes alone (0.41, 0.24–0.71) and in NGCC alone (0.23, 0.08–0.64, on eight candidates without a full statement), under each reader's own coding (0.40, 0.35), and it is specific: for design-level findings the ratio is 1.17 (0.57–2.52) under the registered coding and 0.74 (0.45–1.24) under the paper's other coding, which is inconclusive, while the contrast between the two levels is 0.31 as a ratio of ratios (95% 0.13–0.76; at the 99.29% level 0.09–1.12, which includes 1). We found no earlier measurement of this relation; Damgård [Damgard07] expected reductions to remove design-level shortcuts, Peikert [Peikert21] argued from remembered cases that reductions go with fewer breaks of the underlying problem, and Bernstein [Bernstein23] notes that nobody had counted.

A fresh reviewer was then given the data, the loaders and the claim, without the analysis script, and told to break it. Its verdict was "weakened". It could not break the association (its figures in this sentence are on the ledger before the v2.7 correction): the estimate reproduces, and it holds under both other outcome codings (0.28, 0.26), with follow-up cut at 30, 78, 180, 365 or 730 days (0.25–0.37), leaving out any one family (0.30–0.40), any one process (0.22–0.44), any one candidate or the five largest attacker clusters, and under its own re-reading of 47 specifications (0.27–0.43). What it showed is what the association is made of, which the pre-registration had named as the limit (the figures that follow are re-computed in our pipeline on the corrected ledger of v2.7; on the ledger the reviewer had, they agreed with the reviewer's within 0.02). With family group as a covariate the ratio is 0.60 (95% 0.35–1.01; 99.29% 0.29–1.23); stratified by family it is 0.78 (0.47–1.29); stratified by process and family, 0.61 (0.34–1.10). No family-adjusted estimate excludes 1 at the level the test was held to. Within a family, specifications with statements for building blocks only are indistinguishable from those with a full statement (1.13, 0.64–1.99), and what remains sits in the 14 specifications with no reduction-style statement at all (1.97, 0.89–4.37). In NIST 2017 alone the ratio is 0.68 (0.31–1.48). As a flag at submission, "no full statement" marks 49 candidates and catches 29 of the 86 that were core-broken (sensitivity 0.34, specificity 0.84); a rule that reads nothing ("the family is multivariate, braid-based or unclassified") marks 42 and catches 31 (0.36, 0.91), and inside those families the statement separates nothing: 17 of 22 candidates without a full statement were core-broken and 14 of 20 with one. In the reviewer's computation, adding the flag to family and type moves the concordance of a prediction from 0.734 to 0.739. The result is therefore a measured association and not a tool: **specifications that state full-scheme security belong to design families that are broken less often, and within a family the statement is not shown to carry information.** Two things it does settle. A stated reduction is no sign that the design-level work is sound: a design-level severe finding was recorded for 55 of the 166 candidates with a full statement and 13 of the 49 without. And the first reliable coding of what these specifications claim now exists (`data/ledger/proof_statement`), with the cohort difference the unreliable feature had suggested: 90% of NGCC specifications state full-scheme security against 69% of the three earlier processes.

**Attempt 8. With competitions as the unit, is NGCC outside the human-era range? Inconclusive, as expected.** Attempt 6 failed on the attacker-clustered interval. The unit at which "this competition was different" can be asked without that problem is the competition, so this attempt added three more human-era competitions (AES 1998, eSTREAM 2005, the Password Hashing Competition 2014; 73 candidates, two independent passes that agree on every 78-day code) to the six in hand and compared NGCC's first round as a whole, 67 of 119 candidates, with the nine. The pre-registration recorded that the test was not expected to pass and that the reason to run it was the three baselines. On the logit scale NGCC lies 1.48 standard prediction errors above the human-era mean (8 degrees of freedom, p = 0.18, against the 0.00625 an eighth attempt needs); on the raw scale 2.20 (p = 0.06). The zero of the password-hashing competition stretches the spread; without it the statistic is 2.23 (p = 0.06). Pooled over candidates, NGCC's 84 key-encapsulation and signature candidates were hit at 2.63 times the rate of the 368 human-era candidates (Katz 2.07–3.34; attacker-clustered 95% 1.57–3.59, 99.17% 1.21–4.03). That interval now excludes 1 at the level attempt 6 was held to, but it is a secondary analysis of a later attempt and we do not count it as a test passed. What the attempt changes is description: the base rate rests on nine competitions over 25 years, and NIST 2017 is close to their mean, not low.

**Attempt 9. Were most first severe results obtained with techniques already published when the candidate was released? Passed its test narrowly; broken as a claim by the adversarial review.** The paper counts how often and how soon candidates are hit; it had not asked whether those results needed anything new. For each of the 132 candidates with a first severe event, two independent readers read the source of every severe result dated on the first-event day (145 rows) and coded, under a written codebook, whether its technique was an application of an attack already published at the candidate's release, a pitfall already documented for that class of scheme, or new; in doubt, new. They agree on 128 of 132 candidates (κ = 0.93), and a third reader settled the other four. On that coding **93 of 132 candidates (0.70)** had a first severe event obtained with a known technique or pitfall (attacker-clustered 95% 0.58–0.80; 99.44% 0.52–0.83). The test for "most" required the 99.44% lower limit above 0.5, and it is met by 0.02.

A fresh reviewer, given the data, the readers' saved sources and the claim, returned the verdict "broken", and we accept it. The count reproduces, every quotation it checked is real, and it agreed with all 32 codes in a random sample of routine lines. But the margin does not hold. The reviewer re-read the 33 lines on which a reader had recorded hesitation or had named the prior work from memory and would change four, which gives 89 of 132 and a lower limit of 0.49 (its figures are on the ledger before the correction below, which does not change the count); over all the doubtful lines its range is 80 to 96 of 132 (0.61–0.73). The share is 47 of 78 in the three earlier processes (lower limit 0.43) against 46 of 54 in NGCC; without first events that are only a length cap or a parameter shortfall it is 71 of 110 (lower limit 0.46); for first events that were run or cut security below 2^128, 49 of 78 (lower limit 0.43); for first events aimed at the hardness problem, 46 of 73 (lower limit 0.43). The agreement between the two readers is the repeatability of one model, not a check: they hesitate on the same 31 lines, resolve 27 of them the same way and supply the same references from memory. A reader on a different model, which we tried to add before the outcome was computed, was refused by that model's safeguards for cryptanalysis-related work, and we did not seek a way round the refusal. Two things we had drawn from the count were wrong. The pooled contrast in timing (a median of 12 days to a known first result against 144 to a new one) is largely built in, because half the known cases are NGCC candidates, which cannot have a first result later than day 78; within processes it holds in NIST 2017 (44.5 against 349 days) and the additional signatures (10 against 388.5) and is reversed in NGCC and KpqC. And the count says nothing about what a check against the literature would have removed: 48 of the 93 candidates have a later severe result, which was not coded.

What stands is a description with its uncertainty: **on this coding about two thirds to seven tenths of first severe results (six tenths to nearly three quarters if the reviewer's doubtful lines are allowed to go either way) used a technique or a pitfall that was already published when the candidate was released; "most" is not established, the coding has not been checked by a human or by a second model, and nothing is shown about what a pre-submission check would catch.** The review also found a dating error in the ledger, corrected in v2.7 (Appendix I).

**Attempt 10. Do candidates designed by people who had broken something get broken less? Inconclusive.** Attempt 9 left a description: most first severe results used published techniques. The people best placed to avoid such results are those who have carried out attacks, which is the old maxim that nobody should trust a design by someone who has never broken one. We found no earlier measurement of it on a set of candidates (`NOVELTY_10_attack_record.md`; the nearest is a remark by Schneier in 1999 that the best-rated AES candidates came from teams with cryptanalysts). For the 131 candidates of NIST 2017, the 2023 signatures and KpqC (NGCC was left out in advance, because its submissions do not reliably name their designers), two independent passes recorded whether any designer named on the first submission had, before the candidate's release, published a mathematical attack on a named scheme that its authors had not designed, with one bibliographic record as evidence for each yes (`data/ledger/attack_record/`). The passes agree on 130 of 131 (κ = 0.96) and a third reader settled the other. The first finding is about the measure: **118 of the 131 teams (90%) had such a record.** The comparison therefore rests on 13 candidates, from at most 11 distinct teams (two have the same sole designer and two share a designer). Ten of those 13 candidates received a severe result, against 68 of the 118. In the registered model (stratified by process; type, team size and family as covariates) the hazard ratio for an attack record is 0.33, with a model 95% interval of 0.14–0.80 (p = 0.014) and an attacker-cluster bootstrap interval of 0.12–0.88 at 95% and **0.07–1.43 at the 99.5% a tenth attempt must meet** (5.3% of replicates did not converge and were dropped). The verdict is inconclusive. The secondary analyses agree in direction (core results 0.37, strong results 0.35, NIST 2017 alone 0.45 with an interval of 0.14–1.49, with prior design experience added 0.32, an analysis added after registration and before any result; that covariate's own estimate in an earlier exploratory model was 0.53, 0.32–0.87) and show how little carries the estimate: the second pass alone, which differs from the final coding on one candidate with no severe result, gives 0.56 (0.24–1.28). Of the 13 candidates without a record, five are multivariate schemes (all five with a severe result) and six are outside the four main families (five of six). The measurement has limits beyond its size: the coders could not use the main bibliographic index, which refused automated access, so a "no" depends on the publication lists they could find; both passes are one model family; and they shared a machine: some coders saw other coders' process lines or helper files for a few minutes, and several saw titles dated after the release date (none reports using any of it), so the passes were not sealed from each other or from later events; no human checked the coding, and the third reading of the one disagreement was itself of low confidence. What stands is a description: nine in ten design teams in these three processes already included someone who had published an attack, so the absence of an attacker is not what separates most broken candidates from unbroken ones; the few teams without one fared badly, on numbers too small to establish it.

**Attempt 11. Does the submission-time risk score pick out the candidates an independent AI replay beat? Inconclusive, and not close.** Section 4.4 shows that features knowable at submission rank the candidates that received a severe result in the ledger. CryptanalysisBench (Section 4.3) offers the one outside outcome we have: of the NIST 2017 candidates it classes as having no published practical attack, its agents beat ten. The benchmark's public file tree names those candidates; 45 of them have coded features. For each we computed the score of Section 4.4's model, unchanged, trained on every other candidate of the three earlier processes that has a one-year label (117 or 118 of 131; the candidate scored is never in the training set, and no 2026 result can enter a 365-day label). The ten beaten candidates do not score higher than the other 35: the area under the curve is **0.55, one-sided exact p = 0.32** (needed: below 0.0045). The family-only model gives the same 0.55; the seven reference-code bugs alone 0.60, the three design-level wins alone 0.44; among the 28 units followed for a full year with no severe result in the ledger, 0.58 (five more were merged before a year and have no label). The beaten candidates' ranks run from 2 to 39 of 45. One reading, which the secondary analyses do not confirm (0.58 with the candidates the ledger records as hit set aside; the code slips score higher than the design-level wins): the score was trained to find candidates like DME, DRS or RankSign (ranks 1, 4 and 8 of 45), which the ledger records as broken within a year and the benchmark did not beat, and seven of the benchmark's ten wins are slips in reference code. So the paper's claim about prediction stands for the outcome it was fitted to, public cryptanalysis within a year, and has no support as a guide to where an AI review of candidates without a published practical attack will find something. Ten events from one unconfirmed source cannot show that it fails either.

**What the eleven attempts show together.** The first three asked for an effect of moderate size in 215 candidates at the 99% level, and the ledger cannot deliver that: it settles large effects, such as the cohort and family contrasts of Section 4, and little else. The fourth was limited by the sources, which do not evaluate the top parameter set for 17 of 84 candidates. The fifth and seventh belong together: a check built to protect a result removed it, and with it a claim that two earlier versions of this paper had made; a proper measurement then brought the association back and an adversarial re-analysis showed it to be largely a restatement of design family. The sixth added 164 candidates from three other competitions and still did not pass, because the limit there is not the number of candidates but the number of independent attackers behind the 2026 findings; the eighth asked the same at the level of whole competitions, where nine units are too few. Together they put the paper's best-known number in proportion: v2.5 read NIST 2017 as a low baseline on six cohorts, and nine show it to be an average one, with NGCC 2.6 times the pooled human-era rate. The ninth shows the same pattern as the seventh from the other side: a count that passes a test fixed in advance can still rest on a few judgement calls, and only a reader trying to break it finds which. The tenth asked about the designers and found the measure nearly constant: almost every team already has an attacker on it. The eleventh put the paper's own predictor against the only outside outcome we have, and it was not shown to carry over. None of the eleven is a result on which a migration planner or a selection body should act differently, and we say so. What the search changed is the paper itself: three statements withdrawn, one comparison put in proportion, and one feature measured properly.
