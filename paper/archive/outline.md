# Paper outline v0.2 (2026-12-07)

**Working title:** *Two Clocks: An Empirical Hazard Model for Post-Quantum Migration*
(alt: *How Long Do Post-Quantum Schemes Last? A Survival Analysis of 250+ Candidates and What It Means for Migration Timing*)

**Authors:** Karan Prasad (Obvix Labs), with AI assistance (Claude) disclosed.

## Abstract (target 200 words)
Migration guidance (Mosca's inequality, NIST IR 8547, CNSA 2.0) treats the quantum computer as the only clock and the replacement algorithms as fixed. 2026 showed both assumptions failing at once: resource estimates for RSA-2048 fell by >10x, and AI-assisted cryptanalysis removed HAWK from NIST's process and produced the first quasi-polynomial quantum algorithms for structured lattices. We (1) release the PQ Cryptanalysis Ledger, a time-stamped dataset of every public security event against N candidates across NIST PQC, NIST additional signatures, KpqC and China's NGCC; (2) estimate for the first time the empirical hazard of a PQ candidate being broken, by family, structure and era, with survival analysis; (3) reconstruct the security-margin trajectory of ML-KEM/ML-DSA by re-running nine years of estimator code; (4) measure PQ deployment across India's regulated financial and government infrastructure (M hosts, HTTPS/SMTP/HTTP3) and (5) combine these in a hazard-aware extension of Mosca's inequality. Findings: [infant-mortality rate]; [structured vs unstructured]; [AI-era hazard]; [hybrids reduce exposure by X for fast sectors but migration delay dominates for slow sectors]...

## 1. Introduction
- The three events of 2026 (resource estimates, HAWK, lattice papers) and the policy response (EO 14412, joint statement, Cloudflare 2029→2027).
- Mosca's inequality and its two hidden assumptions.
- Contributions (5 bullets above) + artifact release.

## 2. Background and related work
- PQ families and assumptions; NIST process timeline; KpqC; NGCC.
- Migration-timing models: Mosca 2015; Baradziej 2026 survey; Shaw 2026 cost-of-delay; Grover 2026 CRQC+AI; Post-AI Cryptography (Ruzbahani 2026). None fit break hazards to data. [competitors.md]
- Measurement studies: Mind the Gap (IMC 2026); Dubey–Varshney; UK sectors; Bitsight; Censys; bank report. [competitors.md]
- AI cryptanalysis: SALSA line; CryptanalysisBench; Anthropic HAWK; MechCrypto; lattice papers + CIRG.

## 3. The PQ Cryptanalysis Ledger
- Scope, schema, sources, inclusion rules (SCHEMA.md), inter-rater check on a sample.
- Descriptive statistics: events by class, family, competition; time-to-first-event distribution; discoverer type over time.
- Figure 1: timeline strip of all severe events 2017–2026 coloured by family.

## 4. Survival analysis
- Model: time origin = submission; event = first severe; censoring at elimination for non-security reasons.
- KM curves by family/structure (Fig 2), log-rank; Cox PH with family, structure, type, competition.
- Infant mortality & Lindy: conditional hazard table.
- Era/cohort comparison: early-life hazard NIST-2017 vs ADDSIG-2023 vs NGCC-2025 (AI-era) — with caveats (submission quality, scrutiny intensity).
- Estimator-history experiment (Fig 3): ML-KEM-512/768/1024 estimated bits vs estimator date; margin erosion rate in bits/year.

## 5. The quantum clock
- Resource-estimate dataset (Fig 4: physical qubits for RSA-2048 and ECC-256 vs year, log scale) and achieved hardware.
- Z_q distribution scenarios: expert-survey anchored; trend-extrapolated; sensitivity.

## 6. The migration clock: India measurement
- Method (pqscan: OpenSSL 3.5 probes, HTTP/3 via curl/ngtcp2, SMTP STARTTLS; ASN+header attribution), ethics.
- Results by sector × hosting; netbanking/API vs homepage; MX; HTTP/3; certificates (0 PQ).
- Reconciling the published India numbers (40% / 31% / <7%): the unit of analysis.
- Logistic fits → Y_sector.

## 7. Hazard-aware Mosca
- Model definition (mosca_mc.py docstring).
- Table: P(exposure) by sector × lifetime × configuration × AI multiplier.
- Three results: (a) value of classical+PQ hybrid; (b) value of PQ+PQ diversity; (c) migration delay dominates for slow sectors — the "algorithm margin is irrelevant if you haven't deployed it" result.
- Policy implications for RBI/CERT-In/MeitY and for NIST's additional-signature diversity.

## 8. Limitations
- Ledger completeness and classification subjectivity; scrutiny bias; small AI-era sample; single vantage point; model independence assumptions.

## 9. Conclusion

## Artifacts
- Ledger CSVs, estimator-history CSV + scripts, scan data (aggregated; per-host on request), MC code, targets lists, scan policy.
