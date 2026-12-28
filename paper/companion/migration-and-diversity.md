# Material from *Two Clocks* v2.8 that is not in the base-rates preprint

These sections were taken out when the paper was restructured into *How Fast Do New Cryptosystems Break?* (28 December 2026). They are kept here unchanged, with their numbers as of v2.8, as the starting point for a separate note on migration: the cross-family common-mode analysis, the India deployment scan, the hazard-aware Mosca model, and the appendices that belong to them. Section, table and figure numbers are those of v2.8 (`paper/archive/two-clocks-v2.8.md`). The analyses still run in `analysis/run_all.sh`.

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

## Appendix G: Additional Model Results

**Quantum scenarios** (posterior-predictive hazard, ρ = 0, 10-year secrets). Classical / PQ-only / classical+PQ exposure:
- *CDN/cloud-hosted*: slow CRQC 0.33 / 0.37 / 0.16; GRI-mid 0.58 / 0.41 / 0.28; fast CRQC 0.75 / 0.43 / 0.36.
- *State governments*: slow CRQC 0.33 / 0.33 / 0.26; GRI-mid 0.58 / 0.51 / 0.47; fast CRQC 0.75 / 0.63 / 0.61.

**Common-mode scenarios** (point hazard). PQ+PQ / classical+PQ+PQ exposure for CDN/cloud-hosted services at ρ = 0, 0.2, 0.5 and 0.7:
- PQ+PQ: 0.17, 0.21, 0.26, 0.30;
- classical+PQ+PQ: 0.13, 0.15, 0.19, 0.21.

For public-sector banks the same are PQ+PQ 0.36, 0.38, 0.41, 0.42 and classical+PQ+PQ 0.34, 0.35, 0.37, 0.38, against classical+PQ 0.41.

Full tables are in `analysis/out/mosca_mc_*.md` and `robustness.md`.

