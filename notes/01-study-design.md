# Study design: v0.1 (2026-12-05)

> **2026-12-05 update:** the novelty check showed that Part B as framed here is mostly published already. See `notes/02-day1-findings.md` §5 for the re-centred plan (Part A becomes the core).

**Working title:** *Two Clocks: Cryptanalytic Erosion, Shrinking Quantum Estimates, and the Measured Post-Quantum Readiness of India's Digital Infrastructure*

**One-line thesis:** Migration models treat the post-quantum replacement algorithms as fixed and safe, and treat the quantum timeline as a hardware question. Both assumptions are now wrong. We measure (a) how fast cryptanalysis erodes the candidate schemes, and (b) how fast a real national ecosystem is actually migrating. Then we combine the two into an empirical, distributional version of Mosca's inequality.

Outputs:
1. A research paper (arXiv first, then a venue: IMC / PAM / USENIX Security / IACR Communications in Cryptology. Pick after the results are in).
2. A long-form article for a general technical audience.
3. Released datasets and code. This is part of the contribution, and it makes the work citable.

---

## Part A: the cryptanalysis clock (empirical, not a literature review)

### A1. Cryptanalytic Progress Dataset (CPD), *new dataset*
- **Unit:** one record per (scheme, parameter set, attack publication).
- **Population:** every complete NIST PQC submission. That is round 1 KEM/signature (69), rounds 2–4, and additional signatures round 1 (40) and round 2 (14). Add the KpqC (Korea) and China competitions if feasible.
- **Fields:**
  - scheme, family (lattice-structured / lattice-unstructured / code / multivariate / isogeny / hash / other)
  - claimed security before and after, in bits
  - attack type (structural break / parameter-estimate refinement / side-channel / implementation)
  - classical vs quantum
  - discovery date (first ePrint/arXiv, not venue date)
  - discoverer type: human / ML-assisted / LLM-assisted
  - whether a fix or tweak followed
- **Sources:** pqc-forum archive, NIST status reports (IR 8240, 8309, 8413, 8528 + additional-signature reports), ePrint, and the "PQC zoo" pages.

### A2. Survival analysis of cryptosystems, *the main analytic method*
- Treat each scheme as a "patient". The "event" is a *break*: security drops below the claimed category, or there is a practical attack.
- Fit Kaplan–Meier survival curves by family, and Cox proportional hazards with covariates: family, structured vs unstructured, submission round, and complexity of the security assumption.
- Questions:
  - **A-Q1:** What is the empirical hazard of a newly proposed PQ scheme being broken in year 1, 2, 5?
  - **A-Q2:** Do structured lattices have a measurably different hazard from unstructured and code-based schemes?
  - **A-Q3:** Is there a detectable change in hazard after AI-assisted cryptanalysis appears (2025–26: HAWK, the lattice papers)? This is an honest test, and it will probably be underpowered. Report it as such.
- Also measure **"margin erosion" of schemes that survived**: the bit-security trajectory of Kyber/ML-KEM and Dilithium/ML-DSA across lattice-estimator versions and published refinements (e.g. dual attacks, the MATZOV report). Optional: re-run the `lattice-estimator` (Sage) across historical commits to produce this trajectory ourselves.

### A3. The quantum clock, *a meta-analysis, not a quote*
- Dataset of every published resource estimate for RSA-2048 and ECC-256, 2012→2026: logical qubits, physical qubits, Toffoli count, error-rate assumption, code, runtime.
- Fit the trend in "physical-qubits-needed" against hardware roadmaps and achieved qubit counts or logical error rates. Output: a **distribution** of CRQC arrival under explicit assumptions, not a single "Q-day".

### A4. Synthesis: a distributional Mosca
- Mosca: break if x + y > z.
- Our version: P(break) = P(x + Y > min(Z_quantum, Z_cryptanalytic)). Here:
  - Z_quantum comes from A3.
  - Z_cryptanalytic is the hazard that the *deployed PQ scheme* is itself weakened (from A2).
  - Y is the **measured** migration time per sector (from Part B).
- Monte Carlo per sector gives P(harvest-now-decrypt-later exposure) for data with secrecy lifetime x, for Indian banks, government, fintech, etc.

---

## Part B: the migration clock (active Internet measurement)

### B1. Population (the comprehensive version; the pilot is the subset in `data/targets/pilot.csv`)
| Segment | Source of hostnames |
|---|---|
| Scheduled commercial banks, SFBs, payments banks, foreign banks in India | RBI lists, then the bank's own sites, plus netbanking and API hosts from Certificate Transparency |
| Urban co-operative banks (long tail, often shared vendors) | RBI/NAFCUB lists + CT |
| Government (.gov.in, .nic.in, state portals) | Certificate Transparency (crt.sh) enumeration + igod.gov.in directory |
| Financial infrastructure (RBI, NPCI, SEBI, exchanges, depositories, Account Aggregators) | Official lists + Sahamati AA directory |
| Fintech / payment aggregators | RBI PA authorisation list, NPCI UPI PSP list |
| Indian web at large | CrUX country top list for IN (zakird/crux-top-lists) |
| **Controls**: same segments for US, GB, SG, DE, BR, JP… | CrUX country lists + equivalent bank/government lists |

### B2. Measurements per endpoint (tool: `scanner/pqscan.py`, OpenSSL 3.5)
- What a browser gets: the negotiated group when offering `X25519MLKEM768:X25519:P-256:P-384`.
- Supports X25519MLKEM768 / SecP256r1MLKEM768 / pure ML-KEM-768 (one-group-only probes).
- TLS 1.3 support, cipher, leaf certificate algorithms and key size, chain length.
- Hosting attribution: ASN + AS name + CDN headers. This is used to separate **inherited PQ** (CDN-terminated) from **operator-deployed PQ** (own origin).
- Planned extensions:
  - **Mail**: MX STARTTLS (SMTP), the classic harvest-now-decrypt-later channel.
  - **Origin PQ behind CDNs**: where possible, measure the CDN-to-origin leg.
  - **DNSSEC algorithms**.

### B3. Longitudinal design
- A weekly scan from 2026-12-05 onward.
- Natural experiments:
  - The NSA/ONCD/CISA statement and Anthropic's papers (week 0).
  - NIST IR 8547 deadlines.
  - Any RBI / CERT-In / MeitY PQC guidance.
  - CDN-side default flips.
- This gives an **empirical migration rate dY/dt** per sector. That feeds Y in A4, and it connects the two halves of the paper.

### B4. Hypotheses (pre-registered here, before the full scan)
- **H1:** Indian critical-sector endpoints lag the Indian web at large and the control countries in PQ key exchange support.
- **H2:** Almost all PQ support in India is *inherited* from a few CDNs/clouds (Cloudflare, Akamai, Google, AWS CloudFront). Self-hosted endpoints (public-sector banks, NIC-hosted government) are close to 0%. *The policy angle: compliance by accident, not by intent.*
- **H3:** Authentication is ~0% PQ everywhere (no ML-DSA certificates in the WebPKI). So the only measurable dimension today is key exchange.
- **H4:** The legacy TLS 1.2-only share in Indian banking and government is still non-trivial. Those endpoints cannot do PQ at all without a stack upgrade, so they are the hard tail of Y.

### B5. Ethics and etiquette
- Each probe is a single, standard TLS handshake, the same as a browser visit.
- Low concurrency; the User-Agent identifies the scan.
- No vulnerability testing, no authentication attempts, no non-HTTPS/SMTP ports.
- Publish a scan-policy page with an opt-out before the full-scale scans.
- Report aggregates by sector. Naming individual institutions is a decision for later; consider a heads-up to CERT-In first.

---

## Next milestones
1. Pilot scan (94 hosts), then a sanity check of the method against hosts with known behaviour.
2. Novelty check: is anyone else already doing this? *(Running.)*
3. Primary-source brief on the Anthropic papers / CIRG / NSA statement. *(Running.)*
4. Build the full India target lists (CT enumeration + official lists).
5. Start CPD collection (A1). The pqc-forum and NIST reports are the backbone.
