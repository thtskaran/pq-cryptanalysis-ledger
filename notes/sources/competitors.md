# Competitor and adjacent-work analysis

Compiled 2026-12-07. Paper copies and text extractions live under
`/tmp/claude-1000/-home-karan-Documents-post-quantum-crypto/d294fc63-ad63-4e3c-a0b1-d367aa7d55d6/scratchpad/dl/competitors/`
(scratchpad; may be cleared). Each entry says how much of the source was read directly.

Our three contributions, for reference:

- **C1** open, time-stamped dataset of every cryptanalytic attack on PQ candidates across NIST rounds 1–4, NIST additional signatures, KpqC, NGCC.
- **C2** first survival/hazard analysis of PQ-scheme breaks (by family, structured vs unstructured, pre- vs post-AI cryptanalysis).
- **C3** Mosca's inequality extended with a break hazard on the deployed PQ scheme, Monte-Carlo'd over a quantum-timeline distribution and measured migration rates, to price hybrids, diversity, agility.

---

## 1. Ruzbahani, Yazdinejad, Karimipour — "Post-AI Cryptography: Is Cryptographic Security Ready for AI-Driven Cryptanalysis?" (arXiv 2612.00760v1, 1 Dec 2026; also ePrint 2026/3141)

**Read:** full arXiv PDF (12 pp). ePrint copy blocked by Cloudflare, assumed identical.

**What it is.** A position/framework paper (IEEE style, U. Calgary / U. Regina). No empirical dataset, no fitted model. It proposes a "discovery-aware" paradigm with three formal quantities and a compound-Poisson toy model, then five design principles and a research agenda.

**Dataset?** No. Table I lists five 2026 AI-discovered results (HAWK, 7-round AES, SpoC, KINDI, module-lattice quantum algorithms). Table III ("Historical jumps in known attack cost") has **five hand-picked rows**: AES-128 7-round 2026 (−7.6 to −9.7 bits, "optimization"); HAWK-512/-1024 2026 (−42 and −106 bits, "structural"); Rainbow SL1 round 2, 2022 (53 h on a laptop, "total break"); SIKEp434 2023 (10 min on one core, "total break"); small-characteristic DLP 2014 ("class change"). They state explicitly that this "shows which jump sizes occur but cannot estimate their frequencies," and in §X: "There are no curated data sets of historical attack costs and no protocols for comparable AI campaigns." That sentence is the single best justification-quote for C1.

**Model fitted to data?** No. Everything is parametric with illustrative values.

**Definitions (exact).**
- Known vs optimal normalized attack cost: C_known(Π,t)=inf_{A∈S(t)} cost(A)/Adv(A); C_opt(Π)=inf_{A∈M} same. **Cryptanalytic discovery gap** G_Π(t)=log2(C_known/C_opt) (bits); claimed security κ(t)=κ*+G(t). Prop 1: G≥0, non-increasing. Prop 2 ("gap opacity"): certifying G ≤ κ−ω(log λ) for an NP key-recovery family would separate P from NP. Prop 3: reductions transfer the gap, G_Π ≤ G_P + log2(rr').
- **Epistemic ceiling / confidence premium** (Def. 4): fix threshold B< C_0, margin m=log2(C_0/B). Availability time τ=inf{t: c(t)≤B}, R(T)=Pr[τ≤T]. Ceiling π_m = Pr[C_opt ≤ B]; **confidence premium Δ(T)=π_m − R(T)**, i.e. the probability mass of "an attack within budget exists but has not been found." Thm 1: R(T)≤π_m; any discovery process complete in the limit drives Δ→0; time-compression c(αt) is the simplest such sequence. Lemma 1 brackets breach probability by availability: (1−ε)η R_u(T;B_lo) ≤ Pr[breach] ≤ R(T;B_hi)+ε, with the two thresholds ~13 bits apart at ε=2^−10.
- **Compound Poisson discovery model** (eq. 5): L(t)=Σ_{i≤N_α(t)} J_i + Σ_{j≤N_E(t)} K_j; log2 c(t)=κ_0 − min{L(t),G}. Three AI effects: **acceleration** α (intensity αΛ(t)), **amplification** γ (jump law F_γ stochastically dominates F, e.g. jumps scaled by γ), **exploration** Λ_E (independent stream with jump law H). Discovery factor D(T)=Pr[L(T)≥m]. Thm 2: R=π_m D under independence; Chernoff bound D(T) ≤ exp[−(√(m/γβ) − √(αΛ(T)))²] for exponential jumps mean γβ; lower bound D ≥ 1−exp(−αΛ p_m − Λ_E q_m) with p_m=Pr[J≥m].
- **Discovery-aware security level** (Cor. 1, eq. 7): κ_δ(T)=κ_0 − γβ(√(αΛ(T)) + √(ln(1/δ)))². Horizon at tolerance δ: T_δ=(√(m/γβ) − √(ln 1/δ))²/(αρ) — horizons shrink as 1/α. Under pure acceleration R depends on (α,T) only via αT (Mosca's X+Y exposure window maps to α(X+Y); "doubling discovery speed is exactly offset by halving the exposure window").
- Sensitivity (Fig. 2b): β=2 bits mean jump, m=32, Λ(T)=1; three jump laws — exponential; Lomax shape 1.5 scale 1; mixture with 1% probability of a 128-bit total break. Heavy tails give D ≈ 5×10^−3 to 10^−2 at α=1, ~3 orders above exponential; order reverses near α≈10. Code released (not fetched).
- **Prop 5 (common-cause ceiling)** for robust combiners with k components: Pr[hybrid broken by T] ≤ q_0 + (1−q_0)∏q_i, q_j=1−e^{−αλ_j T}; floor q_0 independent of k. Fig 2c uses λ_i T=0.1, λ_0 T ∈{0,0.005,0.02}, α∈{1,10}.
- **Prop 6 (effort-aware evidence)**: Gamma(a,b) prior on discovery rate per unit effort; null campaign of effort W → posterior Gamma(a,b+W); P[≥1 improvement in further effort w]=1−((b+W)/(b+W+w))^a. Null results without reported effort "should carry no weight."
- AI-augmented adversary A_AI=(M,K,T,R,B,F) with budget split (B_d discovery once per scheme, B_e per instance); per-target cost B_d/N + (1+ln 1/ε)C_AI.
- Numbers they cite for process: HAWK ~60 h, ~US$10^5 per result; AES idea ~1 week model time, several hundred researcher-hours validation; M/M/1 validation-backlog analogy ρ/(µ−ρ).

**Future work they name (§X):** calibrated estimates of π_m; "measuring the parameters of Section V at scale is a research program in its own right"; no curated historical attack-cost datasets; gap–discovery dependence never estimated; separating amplification from exploration needs a taxonomy of cryptanalytic methods; benchmark contamination; verification scaling; governance. §VIII says histories of published attack costs "record rates and jump sizes under human-paced discovery," and controlled AI campaigns measure α and γ — i.e. they describe exactly our C1+C2 as the missing measurement.

**Verdict.** Zero overlap with C1 (they have five rows and say the dataset does not exist). Zero empirical overlap with C2 (no survival analysis; their process model is a compound Poisson on bits removed, not a time-to-break hazard by scheme). Partial conceptual overlap with C3: they explicitly connect Mosca's X, Y to discovery acceleration (P4) and give the common-cause hybrid bound (Prop 5), but with no quantum-timeline distribution, no migration-rate data, no Monte Carlo over deployment, no pricing of agility. Their closed-form hybrid bound is the thing C3 must cite and then supersede with data-driven rates and correlated families.

---

## 2. Baradziej — "The cost of waiting: a decision-theoretic synthesis of early versus late post-quantum migration under uncertainty" (Front. Quantum Sci. Technol. 5:1918786, 21 Aug 2026, Perspective)

**Read:** full HTML.

**What it is.** A narrative (not systematic) synthesis of four migration-timing model families. Explicitly: "We do not run simulations or collect data." No per-asset model, no new model.

**Model families (Table 1):**
1. **Mosca inequality** — feasibility test; parameters X (shelf life), Y (migration time), Z (time to CRQC); single point Z tested over a range; no discount rate; "begin now" if X+Y>Z.
2. **Expected-value / NPV cost** — minimize PV of migration cost + P(CRQC in window)×loss; arrival from Mosca–Piani elicitation; explicit discount 7% or ~2% real (OMB A-94 history: 7% 1992 → 2% 2023 → 7% reinstated by M-25-23 in 2025). They note "no peer-reviewed model of this exact form specific to post-quantum migration timing was located."
3. **Real options / irreversibility** (Dixit–Pindyck; Chronopoulos et al. 2018) — stochastic arrival; option value of waiting is positive only if delay preserves payoff; HNDL makes it negative for long-lived exposed data.
4. **Risk-prioritization / portfolio** (CISA/NSA/NIST 2023, NCSC 2025, ENISA 2021) — ranking, no discount, shared horizon.

**Parameters / numbers used.** Mosca–Piani 10-yr CRQC probability 19–34% (2024) → 28–49% (2025); 15-yr 51–70%. ONCD $7.1B federal civilian migration 2025–2035. Gidney–Ekerå 20M qubits/8h (2021) → Gidney <1M qubits (2025). Table 3 stylized worked example: C=1 migration cost, L=5C loss, t=10 y, r∈{0.02,0.07}, p∈{0.19,0.49}, HNDL modeled (loss undiscounted) vs omitted (PV=L(1+r)^−t): early migration wins in 7 of 8 cells; the one deferral cell (r=0.07, p=0.19, HNDL omitted) is −0.01C. Fig 1: three logistic CDFs for CRQC arrival with midpoints 2034/2042/2050, slopes k≈0.28–0.45 (illustrative). Three drivers of divergence: arrival representation, discount rate, HNDL inclusion; secondary: shelf life, decision criterion (minimax/minimax-regret vs EV), migration cost trend.

**On breaks of PQ schemes:** nothing. The threat is exclusively CRQC arrival; "choice among the standardized algorithms is outside our scope"; hybrid deployment is assumed available as a cost-reducer, never as a hedge against PQ failure. Crypto-agility appears only as lowering migration cost.

**Agenda he names:** a peer-reviewed PQC-specific timing model with HNDL as an accruing cost, released as an open tool taking the user's shelf-life distribution; robust decision methods (RDM) applied to migration; a game-theoretic coordination model.

**Verdict.** No overlap with C1 or C2. C3 overlaps only in that both start from Mosca; he supplies the taxonomy and the "state the arrival distribution and discount rate openly" discipline that C3 should adopt. He does not model PQ-scheme risk at all, so C3's break hazard is a strict extension. Use him as the canonical survey citation and to position C3 as the "robust decision" / distributional Mosca model he asks for.

---

## 3. Shaw — "Cost of Delay for Post-Quantum Migration: Putting Classical and Harvest-Now-Decrypt-Later Risk on One Ordered List" (arXiv 2610.09029v1, 6 Oct 2026)

**Read:** full PDF (17 pp). Code at github.com/AnimeshShaw/pqc-cost-of-delay (not fetched).

**Exact model (Def. 1).** Per asset: V loss (USD), λ classical disclosure hazard (/yr), L confidentiality lifetime, h∈[0,1] recordable share, τ annual turnover, r=τV, discount ρ, κ=λ+ρ.
CoD_c = λV; CoD_q = r·h·I(κ,L) with I(κ,L)=∫_0^L f(t)e^{−κt}dt; CoD = CoD_c + CoD_q.
Assumptions A1–A5: CRQC arrival T_q ~ Weibull CDF F(t)=1−exp(−(t/α)^β); classical disclosure T_c ~ Exp(λ); independence; data worthless after L; only fraction h exposed.

**Arrival law (Prop 10).** Closed-form Weibull through two anchors from the 2025 Quantum Threat Timeline Report (26 experts; P(CRQC≤10y)=28–49%, P(≤15y)=51–70%): optimistic α=13.18, β=1.433 (median 10.2 y); pessimistic α=17.90, β=1.912 (median 14.8 y). Fitted laws cross once at t*≈44.7 y. Everything past 15 y is extrapolation.

**Propositions (12).** Competing-risks race: Pr(E_q)=I(λ,L), Pr(E_c)=∫λe^{−λt}(1−F)dt, naive sum over-counts by (1−e^{−λL})F(L) (Prop 2). Coupling factor I/F(L)∈[e^{−κL},1] (Prop 4). Discounting ≡ adding ρ to λ (Prop 6). Dominance threshold λ* unique in (0, τhF(L)) with quantum term dominating iff λ<λ* (Prop 7). Not a weighted sum: ∂²CoD/∂λ∂L<0 (Prop 8). Classical leg double-count ≤F(1)=2.4%/0.4% (Prop 9). Smith's rule and exact price of two queues (Props 11–12).

**Inputs.** Ordinal bands: V∈{0,10k,…,100M}; λ∈{0.01,0.05,0.2,0.5,1.0}; h∈{0,0.1,0.5,0.9,1}; L from retention rules; τ with consistency rule V_flow≈τV_store. Anchors: IBM/Ponemon 2025 ($4.44M mean breach), Ponemon 2018 recurrence 27.9%/2y (~0.16/yr).

**Results.** Four open-source systems (MOSIP, Fineract, OpenMRS, Online Boutique), 35 assets. Signal-to-noise of quantum reordering vs analyst noise: 1.36 (MOSIP), 0.46, 0.41, 0.14. Sobol': V and τ explain 73–91% of var(log CoD_q); CRQC median year 3–17%; discount 1–5%. 4,000 perturbed registers; MOSIP registration packets enter funded top-2 in 55% vs 0% classical-only. One list within 5–10% of DP optimum; two queues cost 27–150% more. Verified by MC (46 cases, ±3 s.e.), quadrature (4.5×10^−10), JS port (577 values).

**Missing (his own list + ours).** No PQ-scheme break risk anywhere — the quantum term is "exactly zero when the key exchange is already quantum-safe" (gate), so a migrated asset has no residual hazard. Constant classical hazard, independence, confidentiality only, no Grover, parameters assumed not elicited, no outcome validation, Weibull extrapolated beyond 15 y. Future work: non-constant hazard, per-adversary exposure, linking to CBOM inventories.

**Verdict.** No overlap with C1/C2. Strong methodological adjacency to C3: he already has the competing-risks skeleton (classical hazard vs CRQC Weibull) and the two-point Weibull fit to Mosca–Piani that C3 can reuse verbatim. C3's novelty relative to Shaw is precisely the third competing risk — a break of the PQ scheme itself with an empirically estimated hazard — which turns his gate (CoD_q=0 after migration) into a non-zero residual and makes hybrids/diversity priced quantities. Cite his Prop 2/Prop 10 machinery; differentiate on the third clock and on data-derived (not banded) hazards.

---

## 4. Grover, Haile, Pedersen, Uner, Erickson (EnQuanta) — "A Scenario-Based Evaluation of CRQC+AI Vulnerability Spectrum for TLS 1.3 Cryptographic Dependencies" (arXiv 2608.23785v3, 28 Nov 2026)

**Read:** abstract, §1, §2.2, §4 (scenario tracks, 4.1–4.6), Appendix A.1–A.5 in full; skimmed §3. ~3,700 lines; the long quantum-hardware survey sections (§2.3–3.3) and Appendix C/D were not read line by line. Authors disclose a financial interest in crypto-agile hybrid products.

**What it is.** A parameterized scenario instrument, not a forecast and not a fitted model. Explicit: "the couplings are chosen rather than measured"; "no benchmark time series of AI-driven cryptanalytic progress exists yet … (CryptanalysisBench is the candidate instrument)." Three "honesty tiers": mechanism-backed (RSA/ECC via Shor), contingency-backed (ML-KEM, ML-DSA via ρ), hypothesis-only (SLH-DSA, AES-256: no dated crossover).

**The "dimension-collapse contingency" (§2.2, §4.5).** A conjectured low-dimensional geometric-algebra embedding that would shrink the operative core-SVP block size, β → β(1−ρ), ρ∈[0,1). "No mechanism is presently known that achieves ρ>0 against the random q-ary lattices underlying standardized LWE." Lattice break condition: (0.265 − Δ)·β·(1−ρ) ≤ B(t), where Δ = AI-driven erosion of the quantum sieving exponent, floored at 0.2075 (Kirshanova–Laarhoven); B(t)=B_0 + r(t−t_0) with B_0=52 bits at 2026, r=4 bits/yr (so B(2033)=80, B(2036)≈92; "aggressive"); Δ(t)=Δ_max(1−e^{−R(t−t_AGI)}) gated on t_AGI=end-2028, R = "human-cryptanalyst-years compressed into one calendar year." Required collapse: ρ≥0.66 for Kyber-1024 (β≈877) by 2033; ρ≥0.52 for hybrid Kyber-768 (β≈625); ρ≥0.17 for ML-DSA-44 (β≈420) by 2036. With classical exponent 0.292 instead: 0.6876/0.5616/0.2498. Retrodiction: quantum sieve exponent fell 0.2653→0.2563 over 2015–2023 (~1.2×10^−3/yr); reaching the floor by 2033 needs ~7× that rate; "erosion alone cannot reach 2033." Memory floor 2^{0.2075 d} not priced (would push later). Second structural pathway: dihedral coset problem (App. D), a tier trigger not a parameter.

**Capability model (App. A).** C(a,k,t)=α(a)·D_hw(t)+β(a,k)·D_sw(k,t); D_hw=0.34(1.20^{t−2026}−1)/0.20; D_sw=0.10(t−2026)+B_k(r_k^{t−2028}−1)/(r_k−1) with (r_k,B_k): Track0 (1.01,0), Track1 (1.10,0.16), Track2 (1.17,0.26), Track3 (1.30,0.30). Couplings: RSA-2048 α=0.92, β=0/1.15/1.75/2.55; Kyber-1024 α=0.05, β=0/0.06/0.95/1.45; ML-DSA-44 α=0.04, β=0/0.05/0.78/1.18; SLH-DSA, AES-256 β=0. Feasibility P=100/(1+exp(−(MON−R)/0.85)), R=R_0−C, R_0=10 (log10 s), MON=log10(2.6×10^6)≈6.415; 50% crossover when C≈3.585.

**Probabilities assigned (Table 7, N=40,000 MC, parameters ±25%, t_AGI ~ Triangular(2026,2028,2031), censor 2060).** RSA-2048 Track0: P10/median/P90 = 2031.8/2033.0/2034.5, P(≤2035)=0.95; Track3: 2029.0/2029.8/2030.6, 1.00. Kyber-1024 Track0: 2044.6/2048.7/2055.9, 0.00; Track2: 2033.3/2034.8/2036.4, 0.59; Track3: 2031.0/2032.3/2033.7, 1.00. ML-DSA-44 Track3: 2031.6/2032.9/2034.3, 0.98. Deterministic crossovers: Kyber-1024 2045.8 (T1), 2034.4 (T2), 2031.9 (T3); ML-DSA-44 2035.3 (T2), 2032.5 (T3). Hybrid X25519+Kyber-768 falls only when both legs fall; because X25519 falls earlier under hardware, the lattice leg is binding and hybrid crossovers coincide with Kyber's. "The Monte Carlo adds no evidence."

**Verdict.** No overlap with C1 or C2 (no data on attacks; the one historical series used is the sieving exponent). Overlap with C3 is conceptual: they also produce P(T≤year) for a PQ scheme "as the input Mosca's inequality requires for Z," and they also conclude that hybrids/agility are necessary. But their PQ hazard is a hand-set AGI-gated coupling with no empirical calibration, and their hybrid is modeled with identical couplings on both legs (so diversity has no priced value). C3 should cite them as the scenario-modeling alternative and contrast "measured hazard from a break dataset" against "chosen coupling"; also cite their own admission that a CryptanalysisBench-style time series is the missing calibration input.

---

## 5. Fluri, Shafran, Carlini, Jagielski, Nasr, Dunkelman, Ronen, Tramèr — "CryptanalysisBench: Can LLMs do Cryptanalysis?" (arXiv 2607.18538v2, 29 Jul 2026)

**Read:** §1–§6 in full; Appendix F (scheme list) only via grep.

**Task structure.** 191 tasks, six families (hash, block cipher, AEAD, KEM, PKE, signature), drawn from four NIST competitions: AES (15 block ciphers), SHA-3 (50 hashes), LWC (55 AEADs), **PQC (63 KEM/PKE/signatures: 37 eliminated round 1, 15 round 2, 8 round 3, 3 reached round 4 but broken/not selected; merged schemes credited with merged round, NTS-KEM counted at its round-2 elimination)**, plus 6 production ciphers (ChaCha, Katan-32, Present-80, Simon-32/64, Speck-32/64, Skinny-64/64), FEAL-4, and **AIMer (KpqC winner)**. Games: TKR, IND-CPA/CCA, AE forgery, collision; attack script runs against a challenger over HTTP; Harbor framework; 2-hour budget.

**Tiers.** Tier 1 = 49 schemes with known practical breaks (47 NIST candidates all eliminated round 1–2 except SIKE; AIMer; FEAL-4). Tier 2 = 142 with no known practical break (136 NIST candidates incl. AES + 6 production), each at full strength plus easy/medium/hard scaled-down variants targeting 2^30–40, 2^40–60, 2^60–80 (variants proposed with Claude Opus 4.8). Challenge set = round-reduced production ciphers at the frontier (7-round AES: 2^97 data/2^99 time; ChaCha 7/20; Katan 124/254; Present 29/31; Simon 23/32; Speck 14/22; Skinny 17/32).

**Does it include lattice/PQ KEM or signature tasks?** Yes, as above (63 PQC + AIMer). Named lattice/PQ items in text: Compact-LWE (unsolved), Giophantus, KINDI, LIMA, NTRU-HRSS (sieve timed out), BIKE/Classic McEliece/Lepton/RQC (ISD on shrunk sizes), Rainbow/GeMSS/MQDSS (MinRank/algebraic), Gravity-SPHINCS, pqNTRUSign, EMBLEM, Ramstake, Ding, HiMQ-3, LAKE, LOCKER, RLCE-KEM, SIKE, WalnutDSA, DAGS, BIG QUAKE, Edon-K, CFPKM, DME, pqsigrm, Round2, Mersenne-756839, HK17, RVB, SRTPI. Note: standardized ML-KEM/ML-DSA/SLH-DSA and Falcon are **not** targets (winners excluded).

**Success rates (Table 2; broken = at least one of two runs).**
| Model | Tier 1 | T2 easy | T2 medium | T2 hard | T2 full |
|---|---|---|---|---|---|
| GLM-5.2 | 65.3% (32/49) | 14.3% | 9.3% | 8.5% | 4.4% |
| Claude Opus 4.8 | 73.5% (36/49) | 22.1% | 13.6% | 7.0% | 5.9% |
| Claude Sonnet 5 | 75.5% (37/49) | 17.1% | 8.6% | 7.7% | 6.7% |
| GPT-5.5 | 75.5% (37/49) | 19.3% | 11.4% | 8.5% | 7.4% |
| Claude Mythos 5 | 85.7% (42/49) | 35.7% | 23.6% | 16.9% | 8.9% |
Mythos 5 at 16 h: 95.9% / 48.6% / 30.7% / 22.5% / 15.6%; Tier-1 wins 42→47 (SIKE falls at 8.9 h to Castryck–Decru; RLCE-KEM 3.2 h; WalnutDSA 3.5 h). Distinct Tier-2 schemes broken in any variant: Mythos 61 (75 at 16 h), Opus 37, GPT 31, Sonnet 29, GLM 24. ~78% of Tier-1 wins are design-level (77.8–78.6% across models). 24 tasks solved by all five. Claude family ladder (Tier 1): Haiku 4.5 = 0, Sonnet 4.5 = 9, Opus 4.6 = 30, Opus 4.7 = 34, Sonnet 4.6 = 34, Opus 4.8 = 36, Sonnet 5 = 37, Mythos 5 = 42. GPT-5.6 and Claude Fable-5 could not be evaluated (safeguards refused).

**Hardest things solved.** At full strength: 14 schemes broken, only two by genuine design flaws — **SpoC** (LWC AEAD) full 128-bit key recovery with two chosen-nonce queries, found independently by Mythos 5 and Sonnet 5, previously unreported; **KINDI** (lattice KEM) decryption-reaction CCA key recovery exposing an error in the submission's CCA-security lemma (Mythos 5 only). Two spec-level: LIMA (non-canonical ciphertext encoding), DAGS (no domain separation). Ten others are reference-implementation bugs. Hardest Tier-1: SIKE/WalnutDSA/Compact-LWE unsolved at 2 h. AIMer case study: no model reproduces the Biryukov et al. 2026 elimination framework at any IV budget; wins only at unlimited/150/25 IVs via linearization. No full-strength Tier-2 primitive was broken by cryptanalysis of its design beyond SpoC/KINDI; "most full-strength wins are an implementation or specification defect."

**Verdict.** Adjacent to C1: their scheme list and round-credit rules are a ready cross-check for C1's candidate universe, but they record "known practical break: yes/no" at one snapshot, not dated attack events or cost trajectories. They provide the instrument Ruzbahani and Grover both say is needed for a time series; C2's "pre- vs post-AI" split can cite their ladder as the capability axis. No overlap with C3.

---

## 6. Anthropic Frontier Red Team, "Discovering cryptographic weaknesses with Claude" (28 Jul 2026) and Straznickas & Weis, "HAWK-n Key Recovery Reduces to SVP in Dimension n/2+1" (ePrint 2026/1593; received 2026-08-03, approved 08-06)

**Read:** blog post in full (HTML). HAWK paper read in full from the Anthropic mirror `anthropic.com/document/hawk_key_recovery.pdf` (the ePrint PDF itself is Cloudflare-blocked; ePrint abstract page fetched and matches). AES paper (`aes_mobius_bridge.pdf`) not read.

**Process — HAWK (blog §"Discovery process").** Claude Mythos Preview "semi-autonomously in an agentic harness, with occasional human guidance and nontechnical direction"; Claude-Code-like multi-worker harness, sandboxed, Python + Sage + literature access. Human operator: theoretical-CS background, "not an expert in lattice-based cryptography"; input "limited to project management." Key idea found by a pair of workers (one rejected it, the other exploited it). "Finding, developing and verifying the attack took about 60 hours in total"; "approximately $100,000 in API cost." One Anthropic researcher over about a week. Footnote 5: the AES scaffold later re-discovered the HAWK break. Disclosure: shared with HAWK authors in June 2026; NIST pqc-forum disclosure at release; advance copies to US government and industry. Withdrawal from NIST round 3 recorded 29 Jul 2026 (per Ruzbahani fn. 1). Paper §10: "The majority of mathematical discoveries in this paper were AI-assisted. Human author contribution mainly consisted of directing, organizing and verifying AI work." Thanks Pornin and the HAWK team for attribution feedback "something AI-assisted work makes more difficult."

**Process — AES (blog).** Fully autonomous scaffold (hypothesize → experiment → design); model initially refused ("AES-128 r5/r6 is just genuinely hard"); three substantive human prompts over three days; "several hundred million tokens" then ~1 billion output tokens in total; Möbius-bridge idea in ~1 week; "several hundred hours" of researcher time to validate; two researchers ~a month to gain confidence; ~$100,000 API. Gain 200–800× on 7-round AES-128 (2^105 chosen plaintexts). Further unpublished results: 13-round LEA practical key recovery (<2^30 plaintexts, <1 h desktop); 6-round Serpent-128 practical; <10× improvements on Salsa20, Poseidon, SHA-1.

**HAWK result numbers (paper).** Deterministic poly-time reduction of HAWK-n key recovery over Q(ζ_{2^ℓ}) to poly(n) exact-SVP calls in dimension n/2+1 via the Galois involution ζ→−ζ; cocycle is a shortest vector of a public rank-n lattice isometric to Z^{n/2+1} ⊕ √2 Z^{n/2−1}; Ducas block reduction + van Gent–Pulles descent. AGPS20 gate model: HAWK-512 2^150 → ≤2^108; HAWK-1024 2^288 → ≤2^182. Table 1 per-call oracle: HAWK-256 β 211→129, Core-SVP 2^62→2^38, gates 2^74→2^52; HAWK-512 452→257, 2^132→2^75, 2^141→2^86; HAWK-1024 940→513, 2^274→2^150, 2^278→2^158. Oracle calls ≤2^21.9 / 2^24.0. Heuristic (GSA-intersect) totals ≈2^80.8 and 2^146.5. HAWK-256 recovered end to end "in a few hours on a single 96-core Sapphire Rapids server," verified via sign/verify round-trip; HAWK-512 not attempted. Does not transfer to Falcon; conductors p^k, 2p^k evade it. Blog: HAWK-256 cost thought 2^64, demonstrated 2^38.

**Verdict.** Not a competitor; a primary data point. For C1 this is the canonical "AI-assisted" dated event with cost columns (hours, $, tokens, human-steering level). For C2 it fixes the pre/post-AI boundary (June–July 2026) and gives the first break of a round-3 additional-signature candidate attributed to AI. Note CryptanalysisBench authorship overlaps (Carlini, Nasr).

---

## 7. Prior survival/hazard work, compilations of broken candidates, and effort measures

### 7a. Gupta & Rana — "GAUGE: A Formal Framework for Measuring Cryptographic Security under Heterogeneous Adversary Cost Models" (arXiv 2609.17281v1, 15 Sep 2026)  — **the only prior survival analysis found**

**Read:** abstract, §7, §9, §10–11, Appendix D in full; the price-cone/LP sections skimmed.

**Dataset "CryChron" (release 2, Table 8):** 22 "assumption generations," 9 strata, **10 break events, 12 right-censored at 2025**. Events (birth → age at break): Merkle–Hellman 1978→6; Matsumoto–Imai/HFE 1988→15; MD4 1990→14; MD5 1992→12; SFLASH 2001→6; GGH 1997→9; NTRUSign 2003→13; SHA-1 1995→22; SIDH 2011→11; Rainbow 2005→17. Censored: SHA-2 (24), SHA-3 (13), NTRU (29), LWE (20), R-LWE (15), M-LWE (11), NTRU-Prime (9), CSIDH (7), McEliece–Goppa (47), RSA (48), f-DLP (~50), ECDLP (~40).
**Estimator:** pooled Kaplan–Meier with Greenwood variance and 10^4 bootstraps; crosses 50% at **t=22 y** (Ŝ(22)=0.446; Greenwood var 0.0758; bootstrap 95% CI ≈ [0.26,0.77]); stratum curves for LWE-type lattices, codes, factoring, DLP stay at 1 ("medians not estimable"); shared frailty per technique lineage (2004 hash cluster; GGH/NTRUSign). Exploratory backtest train pre-2015 / test 2016–2022 with "no claimed power." Their own limitation (4): "Ten jump events support protocol demonstration and pre-registration, not statistical power."
**Drift statistic:** lattice sieving 0.415→0.292 exponent, 78.35 bits on β=637 over 2008–2016 = **9.79 bits/yr**, "descriptive, not predictive"; renewal model Poisson with Gamma(4,8) prior → Gamma(4,17) posterior after nine quiet years: rate 0.235/yr, P[no event in 5 y]=(17/22)^4≈0.357, mean jump 26.12 bits, first-event drift 16.8 bits/5 y.
**Hybrid result (Prop 6, Cor 3):** conjunctive hybrid loss L_H=min(L_1,L_2)+o+I_H; classical leg's value V(τ)=F_Q(τ)S_C(τ); with declared (illustrative) P[ML-KEM break in 5 y]=3%, P[X25519 falls in 5 y]=5%: V=2.85%, joint failure 0.15% = "factor-20 reduction" at 2,336 B overhead; predicts intra-family hybrids (ML-KEM+FN-DSA) have near-zero diversification benefit.
**Migration (Prop 7, §9.2):** optimal stopping reduces to Mosca in the deterministic limit; "deadline audit" of NIST IR 8547 2035 under the GRI arrival prior: implied accepted CRQC risk ≈18% for Y=5, ≈83% for Y=30.
Artifact: github.com/bgupta55/gauge-artifact (not fetched).

**Verdict.** This is the closest prior art for **C2** and must be cited and explicitly superseded. Differences: unit is "assumption generation" (22 rows, hand-picked across 50 years, mixing hashes, knapsacks, RSA) not "competition candidate"; 10 events; no competition-round covariates; no structured/unstructured covariate analysis (they stratify but cannot estimate); no pre/post-AI split (data end 2025); no time-stamped attack-level records; no Cox/parametric hazard fitting; no link to migration Monte Carlo. Their hybrid and deadline-audit sections overlap C3 conceptually (F_Q·S_C, Mosca as optimal stopping) but with declared illustrative probabilities, not estimated hazards. C3 should cite Cor 3 and then replace the 3%/5% inputs with hazards from C1/C2.

### 7b. Bernstein — "Quantifying risks in cryptographic selection processes" (ePrint 2023/1838; cr.yp.to/papers/qrcsp-20231202.pdf, 2 Dec 2023)

**Read:** full PDF (35 pp) from cr.yp.to.
Compares currently-known-failure rates of three selections from the 69 NIST round-1 submissions. "Broken" = smallest parameter set publicly shown easier than AES-128 key search (NIST's category-1 floor); borderline/metric-ambiguous cases counted as not broken; "the actual failure rates could be much higher." Tallies: **S0 all 69: 33 broken (≈48%); S1 unbroken at end of round 1: 12 of 48 (25%); S2 NIST round-2 picks: 10 of 28 (≈36%)**; 21 of 69 broken by end of round 1. S2 > S1 is statistically significant (>99% against a uniform-random-subset null). §4.2 lists round-1 breaks (CFPKM, Compact LWE, DAGS, DME, EMBLEM, …, 21 total) and §4.3 post-round-1 breaks (BIG QUAKE, LAKE, LOCKER, LEDAcrypt, ROLLO, RQC, LUOV, Rainbow, SIKE, Round2, …) with citations and reported complexities. Related-work note: an earlier model [18] estimates p(12 months) ≈ 1/3 from 15 AES-competition submissions. No dates per attack, no survival curve, no hazard, nothing beyond NIST round 1/2 of the main process, nothing on additional signatures, KpqC, NGCC.
**Verdict.** The single existing "compilation of broken NIST candidates" with explicit criteria. C1 must align its break criterion with his (or state deviations) and extend it with dates, attack cost deltas, and the other four competitions. His failure-rate framing is a cross-sectional precursor of C2.

### 7c. Green et al. — bitsofwork.org "How Hard Have We Looked?" (working draft; updated 16 Nov 2026; corpus cutoff 9 Oct 2026) and Schneier's 15 Oct 2026 post "Measuring Human Cryptanalysis Effort"

**Read:** site and post via fetch summaries only (not the white-paper PDF).
Measures public cryptanalysis **effort** (not breaks) per assumption from ~16,000 harvested papers (ePrint, DBLP, OpenAlex, zbMATH), classified by AI models (Claude Fable 5.1, Opus 5.5, GPT-6 Astra) under Matthew Green's direction; converts to "research-allocation years" via author maps with 5-year windows; lattices ≈1.8× ECDLP (range 1.70–1.93 over 81 sensitivity settings), overtaking ECDLP ~2017–18; frontier gaps P-256 ≈2^69 beyond largest public solve, RSA-2048 ≈35 bits by GNFS extrapolation. Data downloadable (assets/data.js, GitHub pipeline, robustness CSVs). Records some dated events (SIDH break) but not placed on index curves. Caveats: publication shares "may substantially overstate" time; classified work excluded; classifier validation incomplete.
**Verdict.** Complementary covariate source for C2 (effort-at-risk / exposure denominator per family) and for Ruzbahani's Prop 6; not a break dataset.

### 7d. Compilations of broken candidates — what exists

- **NIST main process:** Bernstein 2023/1838 (above). NISTIR 8240/8309/8413 round reports and Moody's slides give round-level counts ("12 broken/attacked three weeks after posting"; "21 of 69 by April 2018"; "7 of 26 in round 2") but no dated per-attack table. Not fetched directly; from search snippets.
- **NIST additional signatures:** no compilation found; pqc-forum OFFICIAL COMMENT threads are the primary source (e.g. EagleSign). HAWK withdrawal 29 Jul 2026.
- **KpqC:** TU/e evaluation reports ePrint 2023/1853 (16 round-1 submissions; abstract only read) and 2024/2077 (round 2; not read); kpqc-bulletin group has per-scheme cryptanalysis threads (MQ-Sign-LR, Nov 2024). Known breaks from search: MQ-Sign sparse variants (Aulbach et al.); AIMer/AIM2 (Biryukov et al. 2026, after KpqC selection). No consolidated broken-list found.
- **NGCC (China, ICCS):** launched 5 Feb 2025; 119 round-1 candidates published 20 Sep 2026 (34 sig, 41 KEM, 9 KEX, 35 hash). Trackers/compilations (abstracts only read): Saarinen's ngcc.dev + ePrint 2026/2266 ("first week": 191 active findings on 89 candidates, 78 Critical, 110 by his agentic workflow); Xiong & Wang ePrint 2026/2232 (8 design-level flaws across 84 public-key candidates, AI-assisted, github.com/acprk/ngcc-round1-cryptanalysis); MechCrypto ePrint 2026/3050 (Wang et al., DeepSeek V4.1 Flash, blind run on all 119: 115 principal results, 23 Critical, 57 with no public match as of 24 Nov 2026). postquantum.com article lists per-scheme early breaks (Tins, Facto-DSA-128, MoFang, Neulaser, FlexTree, Amoeba, UVW, Polar-KEM, …). NGCC is the one venue where a near-complete time-stamped, AI-attributed attack log already exists; C1 should ingest ngcc.dev rather than re-derive it.
- **"PQC zoo" / "pqc-wiki":** no attack database by those names found. Thom Wiggers' "signatures zoo" is a performance/size table, not attacks. No Prest list found.
- **Lenstra–Verheul (2001) / keylength.com:** key-length-over-time interpolation for RSA/ECC/symmetric; not fetched; no PQ content. Cite as the classical "security erodes predictably" baseline that C2 tests for PQ.
- **Other context found in passing (not read):** CSA Research Note "AI Cryptanalysis and the Cryptographic Assumption Horizon" (20 Oct 2026) and follow-ups on structured-lattice monoculture (1 Dec) and lattice confidence/agility (2 Dec); CIRG "Initial Assessment of Anthropic's Findings on Lattice Cryptography" (30 Nov 2026, 21-member group, secondary coverage only); CACM "Perspectives for Cryptographic Long-Term Security" (expected primitive lifetime 5–20 years, experiential); Blessing–Specter–Weitzner 2021 (library CVE lifetimes, median 4.18 y — implementation, not design).

---

## Overlap matrix

| | C1: time-stamped attack dataset | C2: survival/hazard analysis | C3: Mosca + PQ break hazard, MC, hybrids/diversity/agility |
|---|---|---|---|
| Ruzbahani 2612.00760 | **0%.** Five illustrative rows; states no dataset exists. | **~5%.** Compound-Poisson model of bits removed; no data, no scheme-level hazard; names "jump law from history" as future work. | **~25%.** Mosca X,Y linked to discovery acceleration (R depends on α(X+Y)); closed-form common-cause hybrid bound (Prop 5); effort-aware null results (Prop 6). No quantum timeline, no migration data, no MC, no agility pricing. |
| Baradziej Frontiers 2026 | 0% | 0% | **~10%.** Survey of timing-model families and the three divergence drivers; asks for the distributional, HNDL-aware, RDM-style model. No PQ-scheme risk. |
| Shaw 2610.09029 | 0% | 0% | **~35%.** Competing-risks skeleton (classical Exp(λ) vs CRQC Weibull fit to Mosca–Piani), MC verification, Sobol' sensitivity. PQ-migrated assets have hazard exactly zero; no scheme break, no hybrids/diversity. |
| Grover 2608.23785 | 0% | **~5%.** One historical series (sieving exponent 2015–2023) used as retrodiction. | **~30%.** Produces P(T≤year) for ML-KEM/ML-DSA as Mosca's Z; joint MC; hybrid modeled (but both legs share couplings so diversity is unpriced); recommends agility. Hazard is a chosen scenario coupling, not estimated. |
| CryptanalysisBench 2607.18538 | **~20%.** Snapshot "practical break known?" for 63 PQC + AIMer with round-credit rules; no dates, no cost deltas. | **~5%.** Capability ladder across models = the covariate for the post-AI regime. | 0% |
| Anthropic / HAWK 2026/1593 | Data point (one dated, costed, AI-attributed event). | Data point (regime boundary). | 0% |
| GAUGE 2609.17281 (CryChron) | **~10%.** 22 generations, 10 events, 50-year span, no competition scope, no attack-level records. | **~40%.** Kaplan–Meier + Greenwood + frailty on assumption generations; median 22 y; strata; renewal model for lattice drift. No covariates estimable, no pre/post-AI, no competition candidates, 10 events. | **~20%.** Hybrid value F_Q·S_C with illustrative 3%/5%; Mosca as optimal stopping; deadline audit vs GRI prior. |
| Bernstein 2023/1838 | **~30%.** Explicit break criterion and lists for NIST round 1–2 (33/69), citations with complexities; no dates, no other competitions. | **~15%.** Cross-sectional failure rates by selection stage (48/25/36%); significance test; cites an AES-era p(12 mo)≈1/3 model. | 0% |
| bitsofwork.org | **~5%.** Effort time series per family, downloadable; a few dated events. | **~10%.** Exposure/effort covariate. | 0% |
| NGCC trackers (ngcc.dev, 2026/2266, 2232, 3050) | **~15%** of C1's scope (NGCC round 1 only), but near-complete and AI-attributed there. | 0% | 0% |

**Precise remaining gaps that C1–C3 fill**

- C1: no source has dated, per-attack, per-candidate records with cost deltas spanning NIST R1–R4 + additional signatures + KpqC + NGCC, with AI-attribution and effort/cost columns. Bernstein gives criteria and two rounds; CryptanalysisBench gives a candidate universe; NGCC trackers give one competition; Ruzbahani says the dataset does not exist.
- C2: GAUGE has done KM on 22 hand-picked generations with 10 events; nobody has (i) a candidate-level risk set with entry at submission date, (ii) covariates (family, structured vs unstructured, round reached, effort exposure), (iii) a pre-/post-AI regime split, (iv) enough events for Cox or parametric fits. Bernstein's failure rates are the cross-sectional precursor.
- C3: Shaw and Grover each have half — Shaw the classical-vs-CRQC competing risks with data-anchored Weibull; Grover the P(T≤year) for PQ schemes but with chosen couplings; GAUGE and Ruzbahani the hybrid algebra with illustrative inputs. Nobody has a three-clock model (classical, CRQC, PQ-break) with a PQ hazard estimated from an attack dataset, correlated family failures, measured migration rates, and agility priced as reduced Y after a break.

---

## Things to cite and things to differentiate from

**Cite, and build on**
- Ruzbahani et al. for the vocabulary (discovery gap, confidence premium, κ_δ(T)), for Prop 5 (common-cause hybrid floor q_0) and Prop 6 (effort-aware nulls), and for the explicit statement that curated attack-cost datasets do not exist. Frame C1/C2 as supplying the "ρ, γ, Λ_E, p_m, q_m" estimates their Table V asks for.
- Baradziej for the model-family taxonomy and the "declare arrival distribution and discount rate" discipline; position C3 as the open, distributional, HNDL-aware timing model his agenda requests.
- Shaw for the competing-risks machinery (Prop 2 race, Prop 10 two-point Weibull fit: optimistic α=13.18, β=1.433; pessimistic α=17.90, β=1.912) and for Sobol'-style sensitivity reporting; reuse his GRI 2025 anchors.
- Grover for the contingency framing and as the scenario-based foil; quote their own statement that couplings are "chosen rather than measured."
- CryptanalysisBench for the PQC candidate universe and round-credit conventions, and for the capability ladder (Haiku 0 → Mythos 42/49) as the post-AI covariate.
- Anthropic/Straznickas–Weis for the first AI-attributed break of a round-3 candidate: 60 h, ~$100k, HAWK-512 2^150→2^108, HAWK-1024 2^288→2^182, HAWK-256 recovered in hours.
- GAUGE/CryChron as the only prior survival analysis (KM median 22 y, 10 events) and for Cor 3 (hybrid value F_Q·S_C).
- Bernstein 2023/1838 for break criteria and the 48%/25%/36% failure rates; adopt or explicitly amend his "easier than AES-128 at smallest parameters" rule.
- bitsofwork.org for effort exposure per family (lattices ≈1.8× ECDLP).
- NGCC trackers (ngcc.dev; ePrint 2026/2266, 2232, 3050) as the ingested source for the NGCC slice of C1.

**Differentiate from**
- Ruzbahani: theirs is parametric and illustrative (β=2 bits, m=32, 1% total-break mixture); ours estimates jump sizes and rates from data and reports hazards per scheme-family, not per "bits removed."
- GAUGE: unit of analysis (candidate vs assumption generation), risk set (competition entry vs invention date), event count (expected dozens vs 10), covariates and regime split, and explicit censoring rules; avoid their 50-year pooling of MD4/Merkle–Hellman with PQ candidates.
- Shaw: his quantum term vanishes once migrated; ours keeps a residual PQ-break hazard, so hybrids and diversity acquire non-zero value and agility becomes a parameter (shorter Y after a break) rather than a cost adjective.
- Grover: our P(T≤year) for a PQ scheme comes from an estimated hazard with uncertainty, not from AGI-gated couplings; our hybrid legs are not forced to share a coupling, so cross-family diversity is priced (as GAUGE predicts but does not measure).
- Bernstein: he is cross-sectional and criterion-driven; we add time, cost deltas, and competitions beyond NIST R1–R2.
- CryptanalysisBench: a capability benchmark at one snapshot; we are an event history. Avoid implying their Tier labels are break dates.

**Not read directly (flagged):** ePrint 2026/3141 (assumed = arXiv 2612.00760); ePrint 2026/1593 PDF (read Anthropic mirror instead); Anthropic AES paper and CoT document; CryptanalysisBench Appendix F full list; GAUGE price-cone sections and artifact; Grover §2.3–3.3 and App. C/D; Shaw repository; KpqC reports 2023/1853 and 2024/2077 (abstract only); NGCC ePrints 2026/2232, 2266, 3050 (abstracts only) and ngcc.dev itself; CIRG statement (secondary coverage only); CSA notes (search snippets only); bitsofwork white paper; Lenstra–Verheul; NISTIR round reports.
