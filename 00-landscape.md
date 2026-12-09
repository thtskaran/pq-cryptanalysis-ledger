# PQC research: landscape and candidate angles

*Working notes, started 2026-12-05. Figures marked (2°) come from secondary coverage and still need checking against the primary source.*

## 1. Why this is hot right now (late Nov – early Dec 2026)

- **Anthropic lattice papers (2026-11-30).** Four theoretical papers plus a Lean formalization, found with an unreleased Claude model. Main claim: **quasi-polynomial quantum algorithms** against structured lattice problems (Module-LWE / Module-SIS) over **power-of-two cyclotomic rings of very large degree**.
  - Not practical at deployed parameters (ML-KEM and ML-DSA use degree 256; Falcon/FN-DSA uses 512/1024). The paper says so itself (per Trail of Bits).
  - Cloudflare: a straightforward implementation needs billions of logical qubits. The cost against ML-DSA is about 2^(>1000) versus a 2^128 target, so it is a "galactic algorithm".
  - Unaffected: RSA/ECC (already broken by Shor anyway), AES, SHA-2, and code-based, multivariate and isogeny schemes.
  - The papers raise a real question about **structured** lattices, the assumption that ML-KEM, ML-DSA and FN-DSA all rest on.
  - Primary: https://github.com/anthropics/formal-math/tree/lattice-papers/lattices (paper `01-quasi-polynomial-quantum-algorithms.pdf`, **not yet read**)
  - Also cited: the CIRG statement at https://cirg.org/statements/1/
- **Earlier AI cryptanalysis (Jul–Aug 2026).** Anthropic's Mythos found a flaw in **HAWK**, a signature scheme in NIST's additional-signatures round. (2°)
- **Policy response.**
  - Cloudflare cites an NSA/ONCD/CISA joint statement and has moved its "fully post-quantum" target from 2029 to **2027** (editor's note, 2026-12-03). (Joint statement not yet read.)
  - NIST IR 8547 is final (2026-10-27). (2°) Its deadlines: PQ key establishment by 2030-12-31, PQ signatures by 2031-12-31.
  - The EU Quantum Act proposal (2026-11-25) has a section on the PQC transition. (2°)
  - IOSCO has issued a warning to the finance sector. (2°)
- **Shrinking quantum resource estimates (the "Q-day got closer" thread).** All (2°) except Gidney 2025.
  - RSA-2048, Gidney (May 2025): under 1M noisy physical qubits and under a week, at a 0.1% gate error rate and a 1 µs surface-code cycle. The 2019 estimate was 20M qubits.
  - RSA-2048, Chevignard–Fouque–Schrottenloher: about 1,730 logical qubits, at the cost of trillions of Toffoli gates.
  - RSA-2048, Iceberg Quantum "Pinnacle" (Feb 2026): under 100k physical qubits using QLDPC codes. Simulation only.
  - ECC-256, Google Quantum AI with Boneh and Drake (2026-03-31): under 500k physical qubits and minutes of runtime, with 70–90M Toffolis. The circuits were withheld and a ZK proof was released instead.
  - Neutral atoms, Caltech/Oratomic: around 10k atoms. Numbers not yet verified.
  - Note: logical-qubit figures for P-256 disagree between sources (1,098 vs 1,193).
- **Deployment state.**
  - Key exchange is mostly done for the web: Cloudflare reports **73% of human traffic** is PQ (2026-12-01), but only about 30% of origins support it. (2°)
  - Authentication is far behind: GitGuardian found **<1% of observed private keys are PQ**. (2°)
  - Other deployments: Chrome, Firefox, OpenSSH (`mlkem768x25519`), Signal (PQXDH → SPQR), iMessage PQ3, Cloudflare's ML-DSA DNSSEC validation on 1.1.1.1, and RFCs for ML-KEM in TLS and SSH.
  - Local check: OpenSSL 3.5.7 on this laptop negotiates `X25519MLKEM768` with cloudflare.com and google.com. **We can run our own measurements.**

## 2. The structural picture (the frame for the paper)

Mosca's inequality: if **x** (how long data must stay secret) + **y** (migration time) > **z** (time until a cryptographically relevant quantum computer, CRQC), you are already late.

The 2025–26 news moves **two separate terms**:
1. **z shrinks from hardware/algorithms**: better error correction (QLDPC codes) and cheaper Shor circuits.
2. **A new term: AI-accelerated cryptanalysis.** The HAWK finding and the lattice papers erode the *security margin of the replacement schemes themselves*. Classic migration models treat the PQ algorithms as fixed and safe. They are not modeled as a moving target.

Meanwhile **y** is lopsided. Key exchange was easy because it was one library change behind hybrid key exchange. Signatures, certificates, PKI, HSMs, firmware signing, JWT/OAuth, and code signing are where the slow work is.

## 3. Candidate research angles

| # | Angle | Type | Novelty | Feasibility from here |
|---|---|---|---|---|
| A | **AI as a cryptanalytic accelerant**: extend Mosca to include margin erosion by AI-found attacks. What it means for hybrids, algorithm diversity (ML-KEM + HQC / Classic McEliece), and crypto-agility requirements | Position / analysis paper | High: nobody has formalized this yet, and it is days old | High (literature + modeling) |
| B | **India PQC readiness measurement**: scan Indian banks, government sites, UPI/fintech APIs, top .in domains for PQ key exchange, TLS versions and cert algorithms; compare with global baselines | Empirical measurement paper (IMC/PAM style) | High: original data, an under-studied region | High: OpenSSL 3.5 works locally |
| C | **The authentication gap**: why signatures lag key exchange by years. ML-DSA size costs, Merkle Tree Certificates, PKI, HSM and firmware bottlenecks | Systems survey + measurement | Medium | Medium |
| D | **Harvest-now-decrypt-later, quantified**: data shelf-life classes against the updated estimate distribution | Risk model / article | Medium | High |
| E | **PQC in AI/agent infrastructure**: API keys, JWTs, MCP/agent auth, model-weight signing and provenance | Applied / position | High, and relevant to an AI startup | Medium |

**Initial recommendation: A + B together.** The thesis is A: the threat model now has a second moving term. B supplies original evidence about where a real ecosystem stands on that timeline. A paper with both a new model and new data is much stronger than either alone. C, D or E can become follow-on deep articles.

## 3b. DECISION (2026-12-05)
We are doing **A + B**, with two outputs: a research paper and a companion long-form article. There is no deadline. The bar is **new empirical results or a real contribution**, not a summary of existing material. The study design lives in `notes/01-study-design.md`.

## 4. Open to-dos
- [ ] Read Anthropic paper 01 (algorithm, exact asymptotics, ring degree threshold) and the CIRG statement
- [ ] Read the NSA/ONCD/CISA joint statement and Cloudflare's "project quantum leap" post
- [ ] Get primary sources for the 2025–26 resource estimates (arXiv/ePrint IDs) and reconcile the P-256 figures
- [ ] Read primary NIST IR 8547 (final) and the FIPS 206 status
- [ ] Decide angle, target venue/format, and deadline

## Sources
- Trail of Bits FAQ (2026-12-01): https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/
- Cloudflare, "Post-quantum cryptography is still safe" (2026-12-01): https://blog.cloudflare.com/pq-is-still-safe/
- MIT Technology Review (2026-12-01): https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/
- Quantum Computing Report: https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/
- The Quantum Insider (2026-03-31): https://thequantuminsider.com/2026/03/31/q-day-just-got-closer-three-papers-in-three-months-are-rewriting-the-quantum-threat-timeline/
- GitGuardian: https://blog.gitguardian.com/post-quantum-cryptography-anthropic-nsa/
- CSO Online on Mythos/HAWK: https://www.csoonline.com/article/4202920/mythos-takes-its-first-shot-at-post-quantum-cryptography.html
- Frontiers 2026 review of resource estimates: https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1914634/full
