# Consistency report: paper and article, 2026-12-07

Scope: `paper/draft_front.md`, `paper/draft_results.md`, `article/draft_article.md`. Sources of truth, in priority order: `notes/03-key-results-running.md` (last sections first: v3.2 final India numbers, v3.1 corrections, estimator-history FINAL, Monte Carlo with measured India sectors), then `analysis/out/*.md` and `*.csv`, `data/estimator/HEADLINE.md`, `data/ledger/VALIDATION.md` and `VERIFICATION.md`. No analysis code or data was changed. Pre-edit copies of the three drafts are in the session scratchpad only.

## 1. Changes made

### paper/draft_front.md

| where | old | new |
|---|---|---|
| header note | v0.2; "host counts for the India scan are planned numbers (scan in progress)"; consistent with notes v3.1 | v0.3; consistent with notes v3.1, estimator FINAL, v3.2; points to this report |
| §1, contribution 4 | "(planned: 3,007 HTTPS hosts and 634 MX hosts, scan in progress; HTTPS, SMTP, HTTP/3)" | "(3,399 HTTPS hosts, 2,405 reachable, probed over TLS and HTTP/3; an SMTP probe of 634 MX hosts was blocked by the vantage point's ISP)" |
| §2.3, last paragraph | targets "SMTP and HTTP/3; the CDN-to-origin leg" | "HTTP/3; the split between provider-managed and operator-configured TLS termination; SMTP was attempted but could not be measured" (the CDN-to-origin leg was never measured; §6.5 says so) |
| end of §3.2 | "Section 3.3 … is to be written from `analysis/out/`" | "Section 3.3 (… Table 1 … Figure 1) continues in `paper/draft_results.md`" |
| §4.1, estimator paragraph | "(35 … and 20 …; the batch is partly complete)"; "(Figure 6)" | "(35 … and 20 …; 7,051 runs, of which 142 failed)"; "(Section 4.3, Table 7 and Figure 6)" |

Checked and left unchanged: 246 schemes / 211 KEM+SIG / 35 hash / 1,102 events; 325 severe-class rows (115+104+106 in `VALIDATION.md`) and 243 after filters (`ledger_descriptives.md`); κ 0.67 / 0.89, 49 of 52 dates; "2–5 times faster"; figure references (Figure 2 cohorts, 3 group/family, 4 early hazard, 6 estimator).

### paper/draft_results.md

**Header.** "draft v0.1"; "(v3) except where a v3 figure could not be traced…"; "Placeholders in double brackets are filled by hand" → v0.2; follows the final note sections and `analysis/out/`; lists the figure numbering (1 timeline, 2 KM cohorts, 3 KM family, 4 early hazard, 5 RSA-2048 frontier, 6 estimator history, 7 Mosca with two panels, 8 India with two panels).

**Table renumbering** (all in-text references, captions and appendix rows updated):

| old | new | content |
|---|---|---|
| 1–6 | 1–6 | unchanged |
| 6b | 7 | estimator history |
| 7 | 8 | RSA-2048 frontier |
| 7a | 9 | India PQ shares |
| 7b | 10 | sector levels and Y |
| 8 | 11 | Monte Carlo inputs |
| 9 | 12 | exposure, point / upper 95% |
| 10 | 13 | ranges across hazard scenarios |

`draft_front.md` has no numbered tables of its own; its new pointer to the estimator table uses "Table 7".

**§3.3.** "120 have a first severe event" → added "(99 under the strong definition of Section 4.1)" so the article's 99 is supported (`survival_tables_strong.md` header: events = 99).

**§4.2 intro.** "Section 4.1 planned the cohort comparison over 90-, 180- and 365-day windows … which replaces the 90-day window" → "as set out in Section 4.1, every cohort comparison below uses a common 78-day window". §4.1 already says those windows are not used.

**§4.2.1.**
- Added the cohort-stratified Cox results: code 2.20 [1.39–3.48] (p = 0.001), multivariate 3.02 [1.69–5.39] (p < 0.001), other 4.08 [1.90–8.77].
- "the structured-lattice coefficient in a cohort-stratified model (p = 0.06)" → "the single braid-group scheme (p = 0.11; p = 0.07 stratified)". Structured lattice is the reference level. The p = 0.065 in the stratified block belongs to `group_braid`.
- Added unstructured lattices stratified, 1.67 [0.81–3.44].

**§4.2.3.** "Section 4.1 introduced this variant as a counterfactual. It is not one." → "As Section 4.1 notes, this variant is not a counterfactual". §4.1 already says it is a lower bound, not a counterfactual.

**§5.** Added "a halving about every 1.1 years" (`quantum_fit.md`), so the article's figure is supported.

**§6, rewritten to v3.2.** Every interim number was replaced:

| item | old (interim) | new (v3.2 / `india_summary.md`) |
|---|---|---|
| targets / reachable | 3,007 / 72% (2,151) | 3,399 / 2,405 (71%); 350 DNS fail, 644 unreachable |
| ASN attribution | 2,463 hosts | 2,875 of 3,399 targets |
| all hosts PQ | 49.2% | 50.0% (1,202 / 2,405) |
| central / state-UT gov | 22.2% / 3.6% | 22.2% / 6.2% (7/112); government 15.7% |
| PSU / private / foreign banks | 15.4 / 45.9 / 59.3% | 14.8% (16/108) / 47.2% / 59.6%; banks 46.6% |
| SFB / RRB | 62.5 / 55.1% | 61.6 / 52.6% |
| PAs / UPI TPAPs | 55.6 / 59.3% | 58.3 / 63.0%; fin-infra 54.9%, fintech/AA 59.8%, credit bureaus 96.3% |
| CDN/cloud | 69.0% (914/1,324) | 70.6% (1,076/1,525) |
| own AS | 12.9% (40/309) | 11.5% (41/355) |
| Indian DC | 2.4% (7/296) | 2.4% (8/328) |
| unattributed | 44.5% (301 hosts) | 39.1% (77/197) |
| NIC / Tata / CtrlS | 0/51, 0/70, 0/29 | 0/57, 0/81, 0/31; Sify 2/23 |
| gov / fin-infra on Indian DCs | 0/70, 0/49 | 0/81, 0/57 |
| new: managed TLS termination | none | Cloudflare 98.2% (320/326), Akamai 95.5% (252/264), Google 91.7% (66/72) vs AWS 48.4% (300/620), Azure 22.0% (13/59); new paragraph and Table 9 rows |
| roles | homepage 52.7, netbanking 42.9, API 49.7, UPI 30.6; gov netbanking 0/36; bank APIs 34.6 | homepage 52.6, API 53.4, mobile 56.0, netbanking 44.3, UPI 28.4% (19/67); gov netbanking 4/50 (8%); bank APIs 41.7%; transactional 48.3% |
| TLS 1.2-only | gov 33%, Indian DC 36.5%, banks 14% | gov 32.1%, Indian DC 37.2%, banks 15.5%, all 16.3% |
| entities | 67% / 32% (banks 66/30, gov 38/8) | 66.1% / 30.0% (banks 65.8/28.2, gov 35.1/8.1) |
| HTTP/3 | 13.4%, 98.6% PQ, "all CDN-fronted" | 12.5%, 97.3% PQ ("all CDN" dropped: v3.2 does not state it) |
| SecP256r1MLKEM768 | 11.1% | 10.7%; pure ML-KEM 0.0% |
| certificates | "all are RSA or ECDSA" | 0 PQ: RSA-2048 1,824, P-256 467, RSA-4096 88, P-384 16, RSA-3072 5 |
| Mail | `[[INDIA_MX_RESULT]]` | Not measurable: 615 of 634 MX probes timed out on port 25; a live re-test confirmed the residential ISP throttles outbound SMTP (a single test on 2026-12-05 had succeeded); left for a server-vantage round |
| §6.3 units | 49 / 53 / 46 / 67 / 32; gov 15.7 / 3.6 / 8 | 50.0 / 52.6 / 48.3 / 66.1 / 30.0; gov 15.7 (central 22.2, state 6.2) / 8.1 |
| §6.4 closing | "The pilot levels used earlier in Section 7 (government 0.47, PSU 0.22) were higher than …" | Fit levels are from the first round. The final round moved them by ≤ 2.7 points, except state/UT (3.6 → 6.2%). A refit moves median Y by ≲ 0.2 y, except state government (8.9 → ~7.5 y). Section 7 uses the published fit, and the MC was not re-run. |
| §6.5 | 28% unreachable; "2,151 vs 2,230 merged file" bullet; 301 unattributed hosts at 44.5% | 29% did not complete a handshake; the merged-file bullet was removed (one final file now); new "No mail result" bullet; 197 unattributed at 39.1% |

Also in §6.1: hosts are "3,399 (main round 3,007 + second batch 392)", and the mail probe "was to get … that probe failed". In §6.2, Figure 8 is referenced by panel (left: sector × hosting class; right: sub-category). Both match the current `fig8_india.png`, which already shows state/UT ≈ 0.06 and PSU ≈ 0.15.

**§7.1, Table 11 (old 8).**
- "six sectors" → eight. Added India fintech / PA (0.56, k/2, 1.75, 1.07) and Global bank (0.61, k/2, 1.65, 1.09), as in `migration_fit.json` and Figure 7.
- The footnote now carries the refit note and says the global-bank level is not from our scan.

**§7.2.**
- Table 12 (old 9): added the fintech PA row (0.41/0.77, 0.31/0.53, 0.24/0.70, 0.20/0.48) and the global-bank row (0.40/0.77, 0.30/0.53, 0.23/0.70, 0.20/0.48), from `mosca_mc_strong_point.csv` and `mosca_mc_strong_upper95.csv`.
- Table 13 (old 10): "six sectors" → eight. Every range was recomputed over eight sectors and is unchanged.
- Figure 7 is referenced as left and right panels.
- (c): "cuts CDN exposure from 0.38 to 0.18" → 0.19. The CSV value is 0.1859, consistent with Table 12.
- Re-verified from the CSVs: hybrid ratios 1.5× and 2.7× (CDN), 1.09× and 1.23× (self-hosted); agility 0.4–1.5 points for 10-year PQ-only data at the point estimate, with a maximum of 2.1 (point) and 8.1 (upper 95%) over eight sectors; AI 6× PQ-only 0.63–0.86 and classical+PQ 0.55–0.58; AI 2× 0.57–0.59; ρ = 0.5 values 0.28 and 0.20.

**§8.**
- The bullet "The India levels come from pilot homepage samples (PSU banks 2/9, Wilson 0.06–0.55, …2.8 to 7.6 years)" → the levels are measured, the fit uses first-round levels, and the refit sensitivity is stated.
- "Section 6 replaces the pilot levels…" → single unit, single vantage point and date; repeated rounds are needed to measure *k*/2 and *k*/3.
- New paragraph "Mail and the scan vantage point": 615/634 timeouts, ISP SMTP throttling, left for a server-vantage round.
- "Section 4.1's statement that such a shift 'changes nothing material' is unverified" → "the robustness of those two cohorts to their own origin dates is unverified". §4.1 no longer contains that statement.

**§9.**
- "3.6% … (0 of 51 on NIC) … 69% behind a CDN … about nine years out" → "6.2% … (0 of 57 on NIC) … 70.6% behind a CDN or cloud provider (98.2% where Cloudflare terminates TLS) … between seven and a half and nine years out".
- "Estimator history so far shows … about 3 bits in eight years" → "The completed estimator history (55 commits, 7,051 runs) shows a small, step-wise erosion (3.3 bits core-SVP for ML-KEM-512, 13.5 for ML-KEM-1024, 2018 → 2026 estimators)".

**Appendix "Numbers used".**
- The row "Stratified Cox structured-lattice p = 0.06" was replaced by the stratified HRs.
- New rows: India scan, ASN 2,875/3,399, TLS 1.2-only 16.3% (derived), MX 615/634, CT gaps / unresolved / ~580 entities, refit Y.
- The pilot row (PSU 2/9 …) was removed.
- Departure 4 (agility) was corrected. v3.1's 0.7–1.5 / 0.8–2.6 was computed on an earlier sector set; the eight-sector values are 0.4–1.5 (point) and 0.3–2.6 (upper 95%) for x = 10, PQ-only.
- Added departure 6 (interim India round superseded) and departure 7 (self-hosted upper-95% PQ-only: the notes print 0.65, the CSV gives 0.6449, so the paper uses 0.64).

### article/draft_article.md

| where | old | new |
|---|---|---|
| ¶1 | "quasi-polynomial quantum algorithms against Module-LWE and Module-SIS" | "… for Module-LWE over power-of-two cyclotomic rings" (paper's wording; the paper does not mention MSIS) |
| ¶2 | "thresholds sit around 2^29 and 2^30. For ML-DSA … failure bound exceeds 1, so it says nothing." | "thresholds start at ring degree 2^29, against 256 in the standards." (2^30 and the ML-DSA bound are in `notes/02` only, not in the paper) |
| ¶2 | "CIRG, a 21-member group of cryptographers that issued a statement the same week" | "the conservative framing of CIRG, the Cryptographic Integrity Research Group, which issued an assessment the same day" (21 not in the paper; paper says same-day) |
| What we built | "against 246 post-quantum candidates" | "against 246 schemes …: 211 key-exchange and signature candidates, plus 35 hash functions" |
| Design | "starting each clock at submission" | "starting each clock when the specification became public" (the paper's time origin is public release, not submission) |
| Infant mortality | 0.52 pooled; after two years 0.22 | 0.53; 0.17 (`survival_tables.md` conditional survival); "(a figure resting on few schemes)" added to the 0.25 |
| Families | "0.49 for structured lattices (log-rank p = 0.005) … not statistically significant" | "0.50 … (log-rank p = 0.008 across family groups) … 2.2 and 2.6 … (p = 0.001 for each) … read as averages because hazards are not proportional". The p = 0.005 is the by-family test, which has no structured-lattice row. The Cox family effects *are* significant (p = 0.001), so the old claim was wrong. |
| Cohort | "5.0 times (2.7 to 9.8)"; "full window HR 3.8 (2.4 to 6.1)" | "4.7 times (2.6 to 9.0)"; 78-day Cox "3.6 (2.2 to 5.9)" |
| Cohort | "13 of 84 (0.15)" | added "or 0.83 per scheme-year" |
| Cohort, third reason | "cohorts still differ with AI findings removed (p = 0.013), so AI does not explain the whole gap" | Removed: p = 0.013 is a review-only figure not in the paper, and with AI rows removed NGCC is *below* both NIST cohorts. Replaced with the paper's crowd-out reasoning (AI-removed is not a counterfactual). |
| Cohort sensitivity | — | added the strong-definition exception: 1.7× vs ADDSIG, interval 0.9–3.4 includes 1 |
| Exposure table | 5 old sectors (CDN 0.6 y, global bank, "India government 3.0 y", PSU 4.5 y, "self-hosted 6.6 y"), point only, ρ = 0 / 0.5 in one column | the 8 Section 7 sectors with Y medians 0.7/1.8/2.0/1.7/4.5/5.3/6.9/8.9 y and point / upper-95% values from `mosca_mc_strong_point` and `_upper95`; ρ = 0.5 moved to text (0.19 → 0.28) |
| Hybrids help | "self-hosted … 1.25 times at most" | "1.1 and 1.2 times" (1.09×, 1.23×) |
| Delay dominates | "best configuration (0.39)"; agility "one to four percentage points" | "(0.40)"; state government spans 0.47–0.58; agility "under two percentage points at the best-estimate break rate" (max 1.54) |
| Uncomfortable one | "lone PQ reaches 0.82"; "only hybrids are robust" | "0.81 for a CDN-fronted site"; added PQ+PQ 0.73; "only the hybrids that keep a classical leg" |
| AI stress | "PQ-only 0.87, classical+PQ 0.55" | "PQ-only for a CDN-fronted site 0.86, classical+PQ 0.55" |
| India section | 3,007 web hosts + 634 mail servers; "after a small pilot on 5 December"; 49%; state < 4; PSU 15, private 46, foreign 59; CDN 69%; own 13%; 7 of 296; NIC 0/51, Tata 0/70, CtrlS 0/29; gov netbanking 0/36; UPI 31; `[[INDIA_MX_RESULT]]`; units 49/53/46/67/32; 28% silent; 301 untraced | Rewritten to v3.2: 3,399 hosts, 2,405 answered; 50%; central 22, state 6 (7/112); PSU 15 (16/108), private 47, foreign 60, bureaus 96; CDN 71%, own 12%, Indian DC 2.4% (8/328); NIC 0/57, Tata 0/81, CtrlS 0/31. New paragraph on managed TLS termination (Cloudflare 98, Akamai 96, Google 92 vs AWS 48, Azure 22). Gov netbanking 4/50; UPI 28 vs homepage 53. Certificates 1,824 / 467 / 88, none PQ. Mail could not be measured (615/634 timeouts, ISP throttling). Refit note (state ~7.5 y). Units 50/53/48/66/30. Limits: 29% silent, 197 untraced, no mail. The pilot sentence was removed (not in the paper). |
| Recommendations | "0 of 51 NIC … state under 4 percent"; "13 and 2.4 percent" | "0 of 57 … state at 6 percent"; "12 and 2.4 percent", plus the operator-configured-cloud point |
| What to do, first | "deploy hybrids, across different mathematics where you can. Classical-plus-PQ is the minimum." | "deploy hybrids that keep a classical leg. Classical-plus-PQ is the minimum." (matches §7.2(b)) |
| Limitations | "snapshot from limited vantage points" | "snapshot from one vantage point on one day, and it could not measure mail" |

Kept as is: the closing headline (review-verdict wording), the 5-year values 0.92 (code) and 0.95 (multivariate), the late-life numbers (76.8 sy, 0.065 [0.021–0.152], 31.5 sy, ~21, 30.4 sy, 0.121), 46/57, 37/50, ~1.2/scheme-year, 3.91, 5.13, 3.95, 1.95/1.10/0.69, 1.84×/yr, 381,000, GRI 0.35/0.75, 100,000 draws. The weekdays were checked: 2026-11-30 Mon, 12-01 Tue, 12-02 Wed, 12-03 Thu.

## 2. Placeholders

No `[[...]]` placeholders remain in any of the three files. `[[INDIA_MX_RESULT]]` (results §6.2 and the article) was replaced by the SMTP-not-measurable statement. Non-bracket "to add / to confirm" markers remain in the front-half reference list (`[Blessing21]`, `[Censys26]`, `[JointStatement26]`, `[Mosca15]`, `[PQSecBanks26]`, `[SALSA]`); they are bibliographic, not numeric.

## 3. Numbers that could not be verified against a repository file

- **Review-only figures.** These come from scripts in the review session's scratchpad, not the repo: 49 of 109 departures without event and 3 NIST-PQC post-elimination events; practical-only rates 1.95 / 1.10 / 0.69; NGCC origin −30 d 5.76 → 3.91; leave-one-out 1.21 (drop 2026/3132), 4.34, 4.20, 5.36; 28 of 50 NGCC first events within 7 d and six within one day; ADDSIG 10 of 23 within a week; slope SE 0.035 dex/yr; ~2,400 qubits by 2035. 28/50 is consistent with the 56% in `ledger_descriptives.md`.
- **MX scan.** 615 / 634 timeouts and the live re-test come from notes v3.2 only. `analysis/out/india_summary.md` and `india_mx.csv` list **638** MX hosts, all unreachable, and record no timeout breakdown. The 634 vs 638 gap is unexplained (possibly 4 hosts never probed).
- **ASN attribution.** 2,875 / 3,399 and the 3,007 + 392 split are from notes v3.2 only.
- **TLS 1.2-only, all hosts.** The notes say "~15%". `india_summary.md` gives 392 / 2,405 = 16.3%, and the paper uses 16.3%.
- **Refit of migration Y.** Notes v3.2 say Y medians are unchanged except for state (8.9 → ~7.5). I reconstructed the logistic fit, reproducing the published medians to within ~0.06 y. With the final levels it gives state 8.86 → 7.47 y, PSU +0.09, self-hosted +0.2 (own AS + Indian DC pooled), PA −0.05, private −0.03, CDN −0.01. The paper therefore says "about 0.2 years or less". This is not an output of the repository code, and the MC was not re-run.
- **Self-hosted, upper-95% PQ-only.** The notes give 0.65; the CSV gives 0.6449. The paper and the article use 0.64.
- **Article facts that are not figures and are not in the paper.** Trail of Bits explainer; MIT Technology Review quote "kind of fine, actually"; the repository quote "discovered by an internal research Claude model" (in `notes/02-day1-findings.md`); attribution of the HAWK attack to "Anthropic's Mythos model" (in `notes/02`; the paper says only "AI-assisted" and cites [HAWKBreak26, AnthropicFRT26]). These were left in place; confirm them or add them to the paper.
- **Table 1** (events by process × class): totals match `VALIDATION.md`. The per-process cells were not re-derived in this pass.

## 4. Open issues

1. **Monte Carlo not re-run on final India levels.** The fit uses first-round levels: state 3.6% vs final 6.2%, PSU 15.4 vs 14.8, PA 55.6 vs 58.3, CDN 69.0 vs 70.6. The state-government row of Tables 10–12 and Figure 7 is somewhat pessimistic (Y 8.9 vs ~7.5 y). Re-running `migration_fit` and `mosca_mc` would remove the caveat text in §6.4, §7.1, §8, §9 and the article.
2. **Mail is unmeasured.** It needs a server-vantage SMTP round. Contribution 4 and §2.3 now say SMTP was attempted but not measured.
3. **Figures.** `fig7_mosca_sectors.png` (8 sectors, two panels) and `fig8_india.png` (two panels; state ≈ 0.06, PSU ≈ 0.15, n = 112/108) match the final numbers. Figures 1–6 were not re-inspected in this pass.
4. **Quantum one-month figures.** §1 and §2.5 cite Pinnacle v2's 94,000-qubit one-month run. §5 says the estimates outside the comparable set "go lower: 120,000 qubits with a one-month runtime" (the fixed-connectivity variant), which is not lower than 94,000. These are different papers and both appear in `data/quantum/`, but §5 could mention the 94k figure for consistency.
5. **±30-day origin sensitivity** for KpqC and ADDSIG is still not re-run (§8).
6. **NGCC slice-wide verification problems** are still not propagated beyond the four sampled rows (§3.3, §8).
7. **The article's p = 0.013** ("cohorts still differ with AI removed") was dropped. If the author wants it back, it must first be added to the paper; it is in `notes/04-review-critique.md` only.
