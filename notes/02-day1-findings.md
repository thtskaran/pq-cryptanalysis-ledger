# Day 1 findings and course correction (2026-12-05)

## 1. Pilot scan: 94 hosts, 2026-12-05
Data: `data/scans/2026-12-05-pilot/` (summary in `summary.txt`, raw in `pilot_merged.jsonl`). Single vantage point (this laptop, India).

| Segment | PQ key exchange (of reachable hosts) |
|---|---|
| IN public-sector banks | **2 / 9 (22%)** |
| IN private banks | 11 / 14 (79%) |
| IN government | 9 / 19 (47%), with 4 still **TLS 1.2-only** |
| IN fintech / consumer | 85–89% |
| US / GB / SG controls | mostly PQ (small n) |

**Who hosts the endpoint decides the outcome:**
- Akamai 23/23 PQ, Cloudflare 15/15, AWS 12/15.
- Every self-hosted or Indian-DC endpoint: **0 / ~25**. This covers the SBI, UIDAI, GSTN, NIC, EPFO, Sify, Tata Comm, CtrlS-type networks and ICICI's own AS.

**PQ certificates: 0 / 90.** Leaf keys are 63 RSA-2048 and 27 ECDSA-P256.

Three PSU bank sites time out from here: IOB, IDBI, Union Bank. These could be WAF behaviour or geo issues; recheck from another vantage point.

## 2. Novelty check: Part B, as originally framed, is NOT novel
Most of what we planned has already been published or is in progress:
- **"Mind the Gap"**: ACM IMC 2026, arXiv 2607.29005.
  - Longitudinal: three rounds, 2025–26, 684k-domain panel.
  - 93.9% of PQ is provider-managed.
  - India ~40% of domains; India government under 7%.
- **Dubey & Varshney**: arXiv 2606.16473. Already scanned 127 Indian banks from the RBI list. Single snapshot, and their CDN tables are inconsistent.
- **UK sectors paper**: arXiv 2608.02147. HTTPS + SMTP; provider predicts PQ better than sector does.
- **PostQuantumSecurity.org, top 100 banks (Oct 2026)**: CDN-fronted hosts 101/110 PQ vs banks' own networks 4/68. This is exactly our H2, already shown.
- **Censys (2026-12-03)**: India 31.2% of TLS services.

So our pilot *replicates* known results. That is useful as validation, but it is not a contribution.

**Gaps that remain open in measurement:**
- Deep coverage of Indian critical financial infrastructure: every regulated entity, *all* hosts from Certificate Transparency (login, API, UPI, Account Aggregator endpoints), not just homepages.
- Reconciling the conflicting India figures (~40% vs 31.2% vs under 7%). We would show that the unit of measurement (domain vs service vs host, homepage vs transactional endpoint) drives the number. That is a methodological contribution.
- PQ over QUIC/HTTP3 (no study found).
- The CDN-to-origin leg.
- Bank mobile-app and API endpoints.

## 3. Part A gaps are wide open, and Part A should become the core
From the novelty check:
- **No time-stamped dataset** of attacks and security-estimate changes across NIST rounds 1–4, the additional signatures, KpqC, or China's NGCC.
- **No survival or hazard model** of PQ-scheme breaks.
- **No Mosca extension with a break hazard for the PQ scheme itself.** The Frontiers synthesis (Baradziej 2026) explicitly leaves this out.
- **No benchmark of LLMs on lattice/PQ cryptanalysis.** CryptanalysisBench (arXiv 2607.18538) covers 191 tasks; its lattice coverage is still to be checked.

**Closest competitor, to be read in full:** "Post-AI Cryptography", Ruzbahani et al., arXiv 2612.00760 / ePrint 2026/3141, published 2026-12-01. It proposes a "discovery gap" and a "confidence premium". We need to check whether it fits a model to data.

## 4. Primary-source facts worth keeping (from the Anthropic papers, CIRG, and the joint statement)
**Anthropic's papers**
- P1 is "Galactic quasi-polynomial quantum algorithms for integral and module lattices" (283 pp.). Its target is search Module-LWE with a short secret over Z[x]/(x^n+1) with fixed rank.
- For ML-KEM-512, some sampling instances have rank over Z **> 2^10400**.
- For ML-DSA, the theorem's failure bound exceeds 1 at the real parameters, so the theorem gives nothing there.
- In Lean, the thresholds are n ≥ 2^29 / 2^30. The standards use n = 256.
- **The widely quoted "2^1000" figure does not appear in the papers.** It comes from CIRG's conservative framing, and Cloudflare's attribution to "the paper's estimates" looks wrong. This is a nice detail for the article.
- The formalization is Lean 4: 132 main statements, with axioms limited to propext, Classical.choice and Quot.sound. The repository says the results were "discovered by an internal research Claude model". There is no description of the discovery process.

**CIRG**: 21 members.
- No classical improvement against mainstream schemes, and no quantum improvement for unstructured lattices.
- Recommendations: use the highest security level, use hybrids across *different* math, design for agility, and have NIST prioritize additional diverse schemes.
- AI labs should disclose the effort they spent.

**HAWK (Jul 2026)**
- Anthropic's Mythos brought HAWK-256 from 2^64 to 2^38, at roughly 60 hours and ~$100k (ePrint 2026/1593).
- HAWK was withdrawn from NIST the next day.

**Joint statement (ONCD/NSA/CISA, 2026-12-02)**
- No deadlines of its own. It cites EO 14412. Per secondary reports, that order sets 2030 for key establishment, 2031 for signatures and 2035 for everything.

**Cloudflare**
- Target moved from 2029 to 2027, citing "AI-accelerated research".
- Merkle Tree Certificates in Q1 2027; PQ JWT/TLS/SSH authentication in Q2 2027.

## 5. Proposed re-centred plan (awaiting Karan's call)
**Core (novel): "The cryptanalysis clock"**
1. **PQ Cryptanalysis Ledger**: an open, time-stamped dataset of every attack and security-estimate change against every scheme from the NIST, KpqC and NGCC processes.
2. **First survival / hazard analysis of PQ-scheme breaks**, covering:
   - each family;
   - structured vs unstructured;
   - pre-AI vs AI-assisted discovery (HAWK, the lattice papers, MechCrypto, CryptanalysisBench).
3. **Hazard-aware Mosca**: a Monte Carlo that combines three inputs:
   - the quantum timeline, from a meta-analysis of resource estimates;
   - the PQ-scheme break hazard;
   - the measured migration speed.

   Output: *quantified* value of hybrids, algorithm diversity (e.g. ML-KEM+HQC) and crypto-agility. This turns CIRG's qualitative advice into numbers.
4. *(Optional experiment, costs API budget)*: a small **LLM lattice-cryptanalysis benchmark** on toy and weakened parameters. Its purpose is to measure the "AI hazard" directly instead of assuming it.

**Supporting (novel slice): "The migration clock", India deep-dive**
- All RBI-regulated entities, plus NPCI, Account Aggregators and payment aggregators.
- Every host found in Certificate Transparency, not just homepages.
- Protocols: HTTPS + SMTP + HTTP/3.
- Weekly, longitudinal.
- Reconcile the conflicting India figures.
- The measured migration speed for each sector feeds the Monte Carlo above.
