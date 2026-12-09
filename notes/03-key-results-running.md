# Key results — v3 after adversarial review and bug fixes (2026-12-07 night)

Changes since v2: (1) events dated before the nominal public-release date are no longer dropped (they are "broken at release", T = 0.5 d) — this bug had biased older cohorts downward; (2) refutation handling now only removes *retracted* claims, and catches the retracted HAWK "Guessing Game" claim (so HAWK's valid first severe event is the AI-assisted 2026-07-28 attack at age 3.03 y); (3) Cox baseline is NIST-PQC 2017; (4) Monte Carlo: strong-break hazard as main scenario, fresh replacements drawn from the early-life curve, a classical+PQ+PQ configuration, and a common-mode parameter. Full critique: `notes/04-review-critique.md`.

## Ledger
- 246 schemes, 1,102 events; analysis population 211 KEM/SIG candidates, 120 with a severe event (99 under the strong definition).
- Verification sample (n=52/15): existence 100%, dates ±7 d 94%, κ=0.67 (8 classes) / 0.89 (severe merged); corrections in `CORRECTIONS.md`.
- Caveat (review §1): 46 of the 57 NGCC first-severe rows come from one compilation (Saarinen–Ding TR2 = ePrint 2026/3132, mirroring the ngcc.dev tracker); four author groups account for 37 of 50 first events. The NGCC number measures *an organised, tracker-backed, AI-heavy scrutiny campaign*, not a neutral replication of 2017 conditions.

## Headline 1 (weakened, defensible): early-life hazard by cohort, same 78-day window
| cohort | n | severe ≤ 78 d | share | hazard / scheme-yr | strong-break hazard |
|---|---|---|---|---|---|
| NIST PQC 2017 | 69 | 15 | 0.22 | 1.23 | 1.14 |
| KpqC 2022 | 17 | 2 | 0.12 | 0.59 | 0.59 |
| NIST add. sigs 2023 | 41 | 15 | 0.37 | 2.58 | 2.34 |
| **NGCC 2026 (AI era)** | 84 | 50 | **0.60** | **5.76** | **3.95** |
- Rate ratios (review re-run, same window): NGCC vs ADDSIG **2.2x [1.2–4.3]**; NGCC vs NIST-2017 **5.0x [2.7–9.8]**. Cox (full window, NIST-2017 baseline, family+type adjusted): NGCC HR **3.8 [2.4–6.1]**, ADDSIG 1.07 (ns), KpqC 1.7 (ns). PH assumption violated for ADDSIG (burst-then-flat) → report the 78-day window as primary.
- With AI-found events removed, NGCC falls to 13/84 (0.15; 0.83/scheme-yr) — but cohorts still differ in the window (p=0.013), so we say "AI-attributed findings account for ~3/4 of NGCC's early severe events", NOT "AI explains the whole gap".
- Sensitivity: NGCC public date −30 d → 5.76 → 3.91; strict (human-confirmed) 5.13; strong 3.95; practical-only 1.95 vs ADDSIG 1.10 vs NIST 0.69.
- **Headline sentence:** Across 211 public PQ candidates about half suffered a severe cryptanalytic result within their first year (code-based and multivariate worst: Cox HR 2.2 and 2.6 vs structured lattices); in the 2026 NGCC process, where AI-assisted analysis was organised at scale, candidates broke 2–5x faster in their first 78 days than in any earlier competition — an effect we can measure but not fully separate from submission maturity and scrutiny intensity.

## Headline 2: hazard concentrates in early life (not a clean Lindy law)
P(severe in next 1 y | survived s y): 0.52 (s=0), 0.18 (1), 0.22 (2), 0.25 (5) — monotone decline only from year 0 to 1. Late-life (age > 2 y) hazard, exact Poisson CI:
| set | population | events | scheme-yrs | rate | 95% CI |
|---|---|---|---|---|---|
| strong | all families | 5 (HAWK, SIKE, BIKE, Rainbow, GeMSS) | 76.8 | 0.065 | [0.021, 0.152] |
| strong | structured lattice | 1 (**HAWK, AI-assisted**) | 31.5 | 0.032 | [0.001, 0.177] |
| strong | MLWE/MSIS/MLWR only | 0 | 30.4 | 0 | [0, 0.121] |
Kyber/Dilithium/Falcon supply ~21 of the 31 structured-lattice scheme-years. The only late-life structured-lattice break in the ledger was found with AI.

## Headline 3: quantum clock (unchanged, framed as scenarios)
RSA-2048 comparable physical-qubit requirement fell 1e9 → 381k over 2012–2026 (1.84x/yr, 6 points, slope SE 0.035 dex/yr). Crossing years are scenario outputs, not forecasts.

## Headline 4: hazard-aware Mosca (10-year secrecy, data recorded 2027–2037, Z_q = GRI-mid)
P(exposure); Z_c = strong-break late-life hazard of a structured-lattice scheme:
| sector (Y median) | classical | PQ only | classical+PQ | PQ+PQ (ρ=0 / 0.5) | classical+PQ+PQ |
|---|---|---|---|---|---|
| CDN-fronted web (0.6 y) | 0.58 | 0.38 | 0.26 | 0.18 / 0.28 | **0.14** |
| global bank (1.7 y) | 0.58 | 0.40 | 0.30 | 0.23 / 0.32 | 0.20 |
| India government (3.0 y) | 0.58 | 0.43 | 0.35 | 0.29 / 0.36 | 0.26 |
| India PSU bank (4.5 y) | 0.58 | 0.45 | 0.39 | 0.34 / 0.39 | 0.32 |
| self-hosted origin (6.6 y) | 0.58 | 0.49 | 0.44 | 0.41 / 0.44 | 0.39 |
- Point estimate: hybrids cut exposure ~1.5x (classical+PQ) to ~2.7x (triple) for fast movers; ≤1.25x for slow movers — **migration delay dominates algorithm choice once Y ≳ 3 y**.
- **Upper-95% hazard (0.18/yr), still inside the data:** PQ-only exposure 0.82 > classical-only 0.58; classical+PQ holds at 0.52, triple 0.47. ⇒ the ledger cannot yet exclude a break hazard at which a lone PQ KEM is a worse 10-year bet than RSA; only hybrid configurations are robust across the confidence interval. This is the quantitative form of CIRG's "use hybrids across different math".
- Pessimistic AI scenario (6x early-life ratio applied to a mature scheme — an assumption, not a measurement): PQ-only 0.87 / classical+PQ 0.55.
- Agility (1-y vs 4-y swap) buys only 1–4 points: exposure is in data already recorded.

## Estimator history (batch still running)
Kyber-512 ADPS16 core-SVP 2^118.8 (2018) → 2^115.5 (2026): ≈3 bits in 8 years.

## v3.1 corrections (from the results-draft pass against current output files; these supersede the numbers above)
- NGCC vs NIST-2017 rate ratio, 78-day window: **4.68 [2.59–8.98]** (v3's 5.0 predates restoring HILA5); NGCC vs ADDSIG unchanged 2.24 [1.23–4.29]; "2–5x" stands. Under the STRONG definition NGCC vs ADDSIG is 1.69 [0.90–3.36] (CI includes 1) — state this.
- 78-day Cox (NIST-2017 baseline): NGCC HR 3.57 [2.16–5.90].
- Conditional survival: 0.53 / 0.18 / 0.17 / 0.25 (ages 0/1/2/5).
- Agility gains for 10-y data: 0.7–1.5 points (point hazard), 0.8–2.6 (upper-95%).
- Cox stratified by cohort, structured-lattice baseline: code HR 2.20 [1.39–3.48] p=0.001; multivariate 3.02 [1.69–5.39] p<0.001; other 4.08 [1.90–8.77]; unstructured lattice 1.67 [0.81–3.44] ns; SIG vs KEM 1.39 ns.
- At the upper-95% hazard, PQ+PQ without a classical leg (0.62–0.73) is also worse than classical-only; only configurations that keep a classical leg stay below 0.58.
- Files: analysis/out/rate_ratios_78d.md, ledger_descriptives.md (added by the results writer).

## Estimator-history experiment: FINAL (55 commits, 2017-07 → 2026-11, 7,051 runs, 142 failures) — data/estimator/HEADLINE.md
Bits of estimated security lost between the 2018 estimator and the 2026 estimator, same frozen FIPS 203/204 parameters:
| metric | Kyber-512 | Kyber-768 | Kyber-1024 | Dilithium-2 | Dilithium-3 | Dilithium-5 |
|---|---|---|---|---|---|---|
| ADPS16 classical core-SVP | 118.8→115.5 (**3.3**) | 181.9→174.3 (**7.6**) | 255.2→241.8 (**13.5**) | 124.1→122.6 (1.5) | 182.2→180.2 (2.0) | 252.0→245.1 (6.9) |
| ADPS16 quantum core-SVP | 1.9 | 5.1 | 10.2 | 1.1 | 1.2 | 5.0 |
| MATZOV gate count (2022→2026) | 0.7 | 4.6 | 8.8 | 0.1 | 0 | 4.0 |
- The erosion is step-wise (one step, 2024-02: dual_hybrid/bdd refinements in lattice-estimator), not a steady drift; and it is LARGER for the larger parameter sets (Kyber-1024 lost 13.5 core-SVP bits), which still sit far above their categories. ML-KEM-512's core-SVP margin over 2^118 is now ~2.5 bits under this metric; its MATZOV gate count is 2^139.7.
- Average ≈0.4–1.7 bits/year — an order of magnitude slower than GAUGE's 9.79 bits/yr sieving-exponent drift (different quantity: that was asymptotic exponent improvements 2008–16, this is the estimator's concrete cost at fixed parameters 2018–26).

## India measurement: HTTPS round complete (2026-12-07; MX and a 392-host delta still running) — analysis/out/india_summary.md
- 3,007 HTTPS hosts targeted (RBI-listed banks, RBI-authorised PAs/PPIs/TPAPs, Sahamati AAs/FIPs, central+state government, financial-market infrastructure; Certificate-Transparency enumerated); 2,151 reachable (72%); ASN attributed for 2,463 hosts (Team Cymru).
- **Host level: 49.2% negotiate PQ key exchange** (X25519MLKEM768). By sector: government 15.7% (central 22.2%, state/UT **3.6%**), public-sector banks **15.4%**, private banks 45.9%, foreign banks 59.3%, small-finance banks 62.5%, RRBs 55.1%, payment aggregators 55.6%, UPI TPAPs 59.3%, credit bureaus 96.3%.
- **Hosting decides**: CDN/cloud-hosted 69.0% PQ (914/1,324); self-hosted own-AS **12.9%** (40/309); Indian data-centre hosting **2.4%** (7/296: NIC 0/51, Tata Communications 0/70, CtrlS 0/29, Sify, ESDS, Cyfuture, Web Werks all 0); unattributed 44.5%. Government on Indian DCs 0/70; fin-infra on Indian DCs 0/49.
- **Transactional endpoints lag homepages**: homepages 52.7%, netbanking 42.9%, API 49.7%, UPI 30.6%; government netbanking-style portals **0/36**; bank APIs 34.6%.
- **TLS 1.2-only** (cannot do PQ without a stack upgrade): 33% of government hosts, 36.5% of Indian-DC hosts; 14% of bank hosts.
- **Entity level**: 67% of entities have ≥1 PQ host, 32% have all reachable hosts PQ (banks 66%/30%, government 38%/8%).
- **Unit-of-analysis reconciliation**: the same scan gives 49% (hosts), 53% (homepages), 46% (transactional), 67% (entities with any PQ host), 32% (entities fully PQ) — the published 31–40% vs <7% India figures are consistent once the unit (service vs domain vs government-only) is specified.
- HTTP/3 offered by 13.4% of hosts; 98.6% of those accept PQ over QUIC (all CDN). SecP256r1MLKEM768 / pure ML-KEM: (see summary). **PQ certificates: none.**
- Migration fit (measured levels, k_web=1.13/yr, slow sectors k/3): Y medians — CDN-fronted 0.7 y, fintech PA 1.8, private banks 2.0, central gov 4.5, PSU banks 5.3, self-hosted 6.9, **state governments 8.9 y**.

## Monte Carlo with measured India sectors (10-y secrecy; strong-point hazard / upper-95%)
| sector | classical | PQ only | classical+PQ | classical+PQ+PQ |
|---|---|---|---|---|
| CDN-fronted web | 0.58 | 0.38 / 0.81 | 0.26 / 0.52 | 0.14 / 0.47 |
| India private bank | 0.58 | 0.41 / 0.76 | 0.31 / 0.53 | 0.21 / 0.49 |
| India central gov | 0.58 | 0.45 / 0.69 | 0.39 / 0.54 | 0.31 / 0.51 |
| India PSU bank | 0.58 | 0.47 / 0.68 | 0.41 / 0.55 | 0.34 / 0.52 |
| India self-hosted | 0.58 | 0.49 / 0.65 | 0.45 / 0.56 | 0.40 / 0.53 |
| India state gov | 0.58 | 0.52 / 0.62 | 0.50 / 0.56 | 0.47 / 0.55 |
For state governments and self-hosted endpoints the configuration choice moves exposure by ≤0.1 while the migration delay keeps it near the classical-only level.

## v3.2 — FINAL India numbers (all scans complete: 3,007 + 392 delta HTTPS hosts; MX attempted) — SINGLE SOURCE = analysis/out/india_summary.md
- Targets **3,399** HTTPS hosts; reachable **2,405 (71%)**; dns_fail 350; unreachable 644. ASN attributed 2,875/3,399 (Team Cymru bulk + DNS); 197 reachable hosts unattributed.
- **Host level 50.0% PQ.** Sectors: government 15.7% (central 22.2%, state/UT **6.2%** [7/112]); banks 46.6% (public-sector **14.8%** [16/108], private 47.2%, foreign 59.6%, small-finance 61.6%, RRB 52.6%); fin-infra 54.9%; fintech/AA 59.8% (payment aggregators 58.3%, UPI TPAPs 63.0%); credit bureaus 96.3%.
- **Hosting class**: CDN/cloud **70.6%** (1,076/1,525); self-hosted own-AS **11.5%** (41/355); Indian DC/hosting **2.4%** (8/328); unattributed 39.1% (77/197). Within "CDN/cloud" the effect is really *managed TLS termination*: Cloudflare 98.2% (320/326), Akamai 95.5% (252/264), Google 91.7% (66/72) vs IaaS where the operator configures TLS: AWS 48.4% (300/620), Azure 22.0% (13/59). Indian hosts: NIC **0/57**, Tata Communications **0/81**, CtrlS 0/31, Sify 2/23. Government on Indian DCs 0/81; fin-infra on Indian DCs 0/57.
- **Roles**: homepage 52.6%, API 53.4%, mobile backends 56.0%, netbanking 44.3%, UPI **28.4%**; government netbanking-style portals 4/50 (8%); bank APIs 41.7%.
- **TLS 1.2-only**: government 32.1%, Indian-DC hosts 37.2%, banks 15.5%, all hosts ~15%.
- **Entity level**: ≥1 PQ host 66.1%; all hosts PQ 30.0% (banks 65.8%/28.2%; government 35.1%/8.1%).
- **Unit reconciliation** (one scan, one day): hosts 50.0% / homepages 52.6% / transactional 48.3% / entities-any 66.1% / entities-all 30.0%; government 6–22% by level and 8% fully PQ.
- HTTP/3 offered 12.5%; 97.3% of those PQ over QUIC. SecP256r1MLKEM768 accepted 10.7%; pure ML-KEM-768 0.0%. **PQ certificates: 0** (RSA-2048 1,824; ECDSA P-256 467; RSA-4096 88).
- **Mail: NOT measurable from this vantage point.** 615/634 MX probes timed out on port 25 and a live re-test to Gmail's MX also timed out: the residential ISP throttles/blocks outbound SMTP after a burst (the 2026-12-05 single test had succeeded). Report as a limitation; next round from a server vantage point.
- Migration fit used levels within 1 point of these (PSU 15.4 vs 14.8; private 45.9 vs 47.2; state 3.6 vs 6.2) — Y medians unchanged to one decimal except state governments (8.9 → ~7.5 y if refit); keep the published Y table and note the refit sensitivity.

# ===== Follow-on experiments (started 2026-12-07 evening; pre-registered in experiments/PREREGISTRATION.md) =====

## E2 — Technique diversity / common-mode (analysis/out/diversity*.md, data/ledger/attack_techniques.csv, TECHNIQUES.md)
- 325 severe rows coded into 32 techniques (203 high / 110 medium / 12 low confidence); after dropping duplicate/derivative rows: 263 independent events on 126 KEM/SIG schemes. Split: **119 assumption-level** (attack the hard problem/structure) vs **144 design-level** (proof gap, missing check, undersized parameter, leaky signing, trivial trapdoor). Lattice schemes: 23 assumption-level vs 52 design-level — most lattice "breaks" in the ledger are design mistakes, not lattice mathematics.
- 20 of 31 techniques hit ≥2 families, but the cross-family ones are overwhelmingly design-level catch-alls. Counting those, every pairing looks correlated (all-events ρ(lattice→code) = 0.77) — a misleading statistic we discard (logged in the pre-registration change log).
- **Assumption-level common-mode ceiling ρ** (share of family A's assumption-level breaks whose technique has also broken family B):
  | pairing | ρ(A→B) | ρ(B→A) | shared mechanisms |
  |---|---|---|---|
  | lattice + code | **0.50 [0.27–0.68]**; 0.23 [0.09–0.41] if the single FuLeeca row is excluded | 0.26 [0.10–0.42] | decryption-failure/reaction attacks (LAC, Round2 ↔ LEDApkc, McNie, BIKE, HQC); lattice reduction (FuLeeca only, medium confidence) |
  | lattice + multivariate | 0.68 [0.50–0.86] | 0.22 [0.09–0.38] | lattice reduction, subfield/subring structure, MITM |
  | lattice + hash-based | 0.09 | (n=1) | MITM |
  | lattice + symmetric/MPCitH | **0.00** | 0.00 | none |
  | lattice + isogeny | **0.00** | 0.00 | none |
  | code + multivariate | 0.06 | 0.22 | — |
  NIST-era-only and no-refinement sensitivities give the same picture.
- **Reading (decision rule applied to assumption-level ρ):** lattice+symmetric/hash and lattice+isogeny are *diverse*; lattice+code is *undetermined-to-correlated* (ρ 0.2–0.5), and the shared mechanism is concrete: both ML-KEM and HQC/BIKE are noisy-decryption KEMs whose history includes decryption-failure attacks. ML-KEM+HQC hybrids buy less independence than "different math" suggests; for KEMs there is no hash-based leg, so this is the diversity ceiling for key exchange.
- Attacker clustering: 151 groups, effective number of independent attackers ≈ 42; three NGCC reviewers (Xiong, Saarinen, Feussner) account for 55 first breaks. Cluster-robust (attacker-bootstrap) 78-day rate ratios: NGCC/NIST-2017 **4.68 [1.72–12.74]**, NGCC/ADDSIG **2.24 [0.66–5.94]** — the ADDSIG comparison is no longer significant once attacker clustering is respected; the NIST-2017 comparison survives.
- Monte Carlo with measured ρ (strong-point hazard, 10-y data, CDN-fronted sector): PQ+PQ exposure 0.19 (ρ=0) → 0.22 (ρ=0.2) → 0.28 (ρ=0.5); classical+PQ+PQ 0.14 → 0.17 → 0.20; for slow sectors (PSU banks) 0.36 → 0.38 → 0.41. At ρ=0.5 a PQ+PQ pair is no better than classical+PQ (0.28 vs 0.26). GAUGE's elicited 0.1 for lattice-vs-McEliece sits at the low end of our measured range.

## Prior art for E1–E3 (notes/sources/prior-art-experiments.md)
- E1: CryptanalysisBench has no per-scheme time-to-find and no comparison with historical discovery dates; its memorisation handling is partial and self-described as unresolved. NGCC TR2 kept no per-finding model-use log. No human person-hours baseline exists anywhere. → open.
- E2: every prior hybrid-failure correlation is elicited/illustrative (GAUGE 0.1; Post-AI Cryptography λ0 free parameter; Alotaibi illustrative). Bernstein notes the 4 rank-based round-2 picks fell together. No technique-coded taxonomy existed. → ours is the first measured estimate.
- E3: EPSS is the template; Bernstein proposed features (H4–H6) but never modelled; GAUGE backtest n=10. No supervised candidate-level predictor with temporal validation, no live index. → open.
- E2 settled points (2026-12-07 late): PRIMARY ρ run = `diversity_norefine.md` (re-estimation without a new algorithm is not a shared technique); main-run values (0.52/0.70) reported as sensitivity. FuLeeca-excluded sensitivity is now reproducible in that file: ρ(lattice→code) 0.23 [0.05–0.41], ρ(code→lattice) 0.23 [0.10–0.40]. Vocabulary = **31** codes (not 32). Technique coding second-coder check (n=60, seed 2026, blind): technique κ = **0.911** (55/60), level κ = 0.90, attacker group 60/60 after name-format harmonisation; 5 disagreements all "ambiguous" (VERIFICATION_TECHNIQUES.md). Monte Carlo at the pre-registered upper-CI ρ = 0.7 (CDN-fronted, 10-y): PQ+PQ **0.32** (vs classical+PQ 0.26), classical+PQ+PQ 0.22; PSU banks PQ+PQ 0.43 vs classical+PQ 0.41. ⇒ at the upper bound a two-PQ-family hybrid without a classical leg is worse than classical+one PQ.

## E3 — Predicting breaks from submission-time features (analysis/out/predict_breaks.md, data/ledger/scheme_features.csv, FEATURES.md)
Outcome = severe event within 365 d of public release; temporal split; models vs a family-only baseline; AUC with scheme-level bootstrap CI; decision rules pre-registered.
- Feature coverage: n_authors 85% of all 246 (99% excl. NGCC hash fns), assumption-age 84%, proof/pages/code ~90% for NIST/KpqC; NGCC mostly low-confidence (108 low / 65 medium / 73 high). "Hard" features = verifiable-by-rule (author/institution counts, spec pages, assumption-age from a fixed table, proof presence/model, reference-code, constant-time claim, family/structure); excludes judgment calls (prior-designer, novelty, industry, country).
- **Primary (train NIST-2017+KpqC → test ADDSIG+NGCC, 365 d, n=89, base rate 0.78):** family-only AUC **0.57 [0.43–0.69]**; logistic hard-features **0.84 [0.74–0.92]**; logistic all-features 0.87 [0.79–0.94]; gradient boosting 0.74. Precision in the top-20% riskiest = 1.0.
- **Pre-AI-only (train NIST-2017 → test ADDSIG 2023, 365 d, n=39):** family-only 0.56; logistic hard **0.81 [0.67–0.94]** — so the signal is not an NGCC artefact.
- **Confidence-restricted (drop low-confidence features, 138 schemes):** hard-features 0.71 [0.58–0.86] (2023+) and 0.76 [0.57–0.93] (ADDSIG) vs family-only 0.52/0.58 — weaker but still beats family.
- **Decision-rule verdict:** the predictor is **"useful"** (AUC ≥ 0.70, lower CI > 0.60, beats baseline by ≥ 0.05) on the primary and pre-AI splits; **"marginal"** under the strict confidence-restricted test. BUT it is **badly miscalibrated** (predicted 0.09 in the lowest bin vs observed 0.48, because the 2023/2026 cohorts break far more often than the 2017 training cohort), so per the pre-registration a **live hazard index is NOT published as-is** — it ranks well but needs per-cohort recalibration. Report as "ranking works, absolute probabilities don't transfer across competitions".
- **What predicts a break (standardised logistic coefficients, + = more likely broken):** no security proof (+0.29 primary / +0.35 pre-AI split), proof_model=none (+0.42 / +0.50), code family (+0.45–0.48), structure "other"/rank (+0.42–0.74), no constant-time claim (+0.26–0.43), more authors (+0.25–0.32); PROTECTIVE: more institutions (−0.77), a constant-time claim (−0.67), Goppa/module/lattice structure (−0.36 to −0.48), more spec pages (−0.28), older assumption (−0.33). I.e. a terse spec with no proof, no constant-time discipline, a novel/exotic structure and a single institution is the high-risk profile — matching cryptographers' priors, now quantified.
- **Cox time-to-event with the same features: concordance only 0.586** on the test cohorts — the features predict *whether* within a year far better than *when*, so the classifier framing is the right one.
- Prior art (notes/sources/prior-art-experiments.md): no supervised candidate-level predictor with temporal validation existed; EPSS is the template; Bernstein proposed such features but never modelled them; GAUGE's backtest had n=10. This is the first.
