# Sources: KpqC (`kpqc-*`) and China NGCC (`ngcc-*`) slices

Compiled 2026-12-07. Files: `kpqc_schemes.csv` (17 rows: 16 round-1 candidates + the merged SMAUG-T), `kpqc_attacks.csv` (37 rows), `ngcc_schemes.csv` (119 rows), `ngcc_attacks.csv` (659 rows).

Confidence legend: **high** = every date/claim read from a primary source (ePrint page with "received" date, bulletin thread, ICCS notice, ngcc.dev report); **medium** = primary source read but one field inferred (exact day, category, parameter set); **low** = secondary source only, or primary document not readable.

Access limitation that affects both slices: every `eprint.iacr.org/*.pdf` download was blocked (Cloudflare 403, also via the built-in browser and `cr.yp.to` mirror parse error), and `web.archive.org` is not reachable from this tool. ePrint **abstract pages** (`eprint.iacr.org/<id>`, with received dates) were read for every ePrint ID cited. The two TU/e KpqC reports (eprint:2023/1853, 2024/2077) are therefore cited from their abstract pages, the KpqC bulletin threads that discuss them, and search-engine snippets of the PDFs; their per-candidate chapters were **not** read. The NGCC technical report was obtained as a PDF from ngcc.dev and read in full.

## Schema notes / deviations
- `type`: NGCC key-exchange candidates (9) are recorded as `KEM` with a note; NGCC hash candidates (35) use `type=HASH`, `family=symmetric`, `structure=na` (schema extension; the schema has no hash type).
- `outcome=nist-eliminated` is used for "eliminated by the competition" (KpqC round-1 cut 2023-12-07; round-2 non-selection 2025-01-16).
- `claimed_category` for NGCC: ICCS levels are 128/256/512-bit classical; the 128-bit level is recorded as `1`; hash candidates `unknown`.
- `submission_date` for NGCC = ICCS deadline 2026-06-30 (window 2025-10-09..2026-06-30); for SMAUG-T = round-2 announcement 2023-12-07.
- NGCC `ngcc_attacks.csv` rows from the ngcc.dev tracker carry the finding id `[sign-01-5]` etc. in `notes`; `source` is `eprint:2026/3132` (the same document as https://ngcc.dev/ngcc-dev-tr2.pdf). Event-class, scope and practicality for those 569 rows were assigned by rule (see NGCC section); treat them as medium confidence individually, high in aggregate.

## KpqC: cross-cutting sources
- KpqC round-1 page (candidate list, round-2 list, links): https://www.kpqc.or.kr/competition.html (read)
- KpqC round-2 page (final selection "Selected Algorithms from the KpqC Competition Round 2": AIMer, HAETAE, NTRU+, SMAUG-T; round 2 ran 2024-04..2024-11): https://www.kpqc.or.kr/competition_02.html (read)
- KpqC bulletin index (thread titles/dates: "Final Algorithms from the KpqC Competition" 2025-01-16; "Final specifications" 2025-01-30; "TU/e report on KpqC Round 2" 2025-01-15 reply): https://groups.google.com/g/kpqc-bulletin (first page read; 83 threads exist, only 24 visible)
- TU/e round-1 report: eprint:2023/1853 (received 2023-12-02; abstract page + https://research.tue.nl/en/publications/report-on-evaluation-of-kpqc-candidates/ read; PDF not readable)
- TU/e round-2 report: eprint:2024/2077 (received 2024-12-26; abstract page read; PDF not readable; discussed in bulletin thread https://groups.google.com/g/kpqc-bulletin/c/LC9IpjasXac)
- KIISC review (Eum, Song, Kim, Seo, 2024-04-30) "KpqC 공모전 2라운드 암호 소개 및 동향": https://koreascience.kr/article/JAKO202415157686205.view?orgId=anpor (read; round-2 changes per scheme)
- Benchmark papers (not used for attack rows): eprint:2023/1163, eprint:2023/1437, eprint:2024/1288
- PQShield / postquantum.com summaries of the 2025-01 final selection (secondary): https://pqshield.com/?p=7048 , https://postquantum.com/security-pqc/south-korea-kpqc-pqc-algorithms/

## KpqC: per scheme
### kpqc-ipcc (high)
- https://groups.google.com/g/kpqc-bulletin/c/vy0BSMg4cI4 ("Analysis of IPCC", 2022-12-23; team reply 2023-01-08)
- https://groups.google.com/g/kpqc-bulletin/c/gms6izhzp04 ("IPCC7 key recovery", 2023-10-04)
### kpqc-layered-rollo-i (high)
- https://groups.google.com/g/kpqc-bulletin/c/8nOd28f2K7k (2023-04-10, 2023-05-19, 2023-09-05, 2023-09-22, 2023-10-03 messages read)
- https://cic.iacr.org/p/1/3/45 (CiC paper, published 2024-10-07)
### kpqc-ntru-plus (medium: TU/e proof-flaw details from the bulletin only)
- eprint:2023/1188 (received 2023-08-04); eprint:2024/824 (2024-05-27) + bulletin https://groups.google.com/g/kpqc-bulletin/c/OaGn3ATDTZI (2024-06-14); eprint:2024/2077; bulletin LC9IpjasXac (NTRU team 2025-01-15); eprint:2026/2527 (2026-10-18); KIISC review (FO transform change)
### kpqc-paloma (high)
- https://groups.google.com/g/kpqc-bulletin/c/14BCwi2Zl14 (2024-04-14; fix 2024-04-23)
- https://groups.google.com/g/kpqc-bulletin/c/h2A4UL9wni0 (2024-07-19; PALOMA Ver.1.2 2024-09-06)
### kpqc-redog (medium: Pad Thai numbers not read)
- eprint:2023/1205 (received 2023-08-08, rev. 2023-11-15); https://groups.google.com/g/kpqc-bulletin/c/dFzY_KLX58w (2023-11-21)
- https://groups.google.com/g/kpqc-bulletin/c/1Mc0XUym8QM (2024-09-20, Pad Thai); eprint:2024/1967 (received 2024-12-05); https://groups.google.com/g/kpqc-bulletin/c/t-q5PfMtbYU (parameter modification 2024-11-05, from search snippet)
### kpqc-smaug, kpqc-tiger (high for bulletin; medium for merge date)
- https://groups.google.com/g/kpqc-bulletin/c/GejJ_lp3GLI ("combinatorial lattice security?", 2022-12-28; TiGER reply 2023-01-15; SMAUG reply 2023-02-06)
- https://koreascience.kr/article/JAKO202331137837639.page (Meet-LWE on TiGER; received 2023-07-10)
- https://koreascience.or.kr/article/JAKO202413554441822.page (TiGER DFR; received 2023-11-24)
- SMAUG-T spec v3.0 / v4.0 (hmchoe0528.github.io) seen only in search snippets (merge in v1.0, 2023-05)
### kpqc-smaug-t (high)
- https://groups.google.com/g/kpqc-bulletin/c/_tdKzc7zT-0 (timing attack 2024-05-11; team 2024-05-17)
- eprint:2024/824 + bulletin OaGn3ATDTZI (2024-06-14); https://groups.google.com/g/kpqc-bulletin/c/jzN3NcHiGCw (v4.0, 2024-10-04)
### kpqc-aimer (high for ePrint dates; TU/e attack medium)
- eprint:2023/1133 (2023-07-20), eprint:2023/1397 (2023-09-18), eprint:2023/1474 (2023-09-25, designers' patch), eprint:2024/2077 + bulletin LC9IpjasXac (AIMer reply 2024-12-27), eprint:2025/2272 (2025-12-18), eprint:2026/903 (2026-05-08), eprint:2026/2235 (2026-09-27); https://groups.google.com/g/kpqc-bulletin/c/QicD0wIDrAU (v2.1 TIMECOP patches 2024-06-27)
### kpqc-enhanced-pqsigrm (high)
- https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/yQ1CKOLbGng (2023-07-29); eprint:2024/1134 (2024-07-12)
- NIST official-comment PDF (downloaded, pdftotext): https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/Enhanced-pqsigRM-round1-dig-sig-official-comment.pdf (Perlner et al. 2023-09-29)
### kpqc-fibs (low: no attack found; elimination reason unpublished)
- https://www.kpqc.or.kr/images/pdf/FIBS.pdf (listed), eprint:2023/1437 / 2023/1163 (benchmark snippets)
### kpqc-gcksign (low for the TU/e "broken" claim; high for the TMO thread)
- https://groups.google.com/g/kpqc-bulletin/c/LnxqwSbyljg (2023-02-23 / 2023-03-02); eprint:2022/1665 (design); eprint:2023/1853 (snippet only)
### kpqc-haetae (high)
- eprint:2026/1344 (2026-06-30), eprint:2026/3100 (2026-11-28); eprint:2023/624 (design); postquantum.com (NIST ADDSIG non-advancement)
### kpqc-mq-sign (high)
- eprint:2023/432 (2023-03-24), eprint:2023/581 (2023-04-24), eprint:2024/1891 (2024-11-20) + https://groups.google.com/g/kpqc-bulletin/c/7m5TdJdgCAY (2024-11-26, snippet)
### kpqc-ncc-sign (medium)
- https://groups.google.com/g/kpqc-bulletin/c/aAn-0zExJE4 (2024-09-04, snippet); https://groups.google.com/g/kpqc-bulletin/c/QwWe5JetTOc (v2.1, 2024-10-31); SUPERCOP threads dcpwJ1bU5pQ, vG8aVxyxays (snippets)
### kpqc-peregrine (high)
- https://groups.google.com/g/kpqc-bulletin/c/B4cFSHYcwiY (2023-01-06); eprint:2023/1628 (2023-10-20); https://groups.google.com/g/kpqc-bulletin/c/1qR4HgSLFBE (2023-10-23)
### kpqc-solmae (low: no attack found)
- https://kpqc.or.kr/images/pdf/SOLMAE.pdf (listed), eprint:2026/817, eprint:2023/1437 (snippet)

## NGCC: cross-cutting sources
- ICCS notice "NGCC: First-Round Candidate Public-Key Cryptographic Algorithms" (2026-09-20; 84 candidates: 34 SIG, 41 KEM, 9 KEX, with submitters; first-round evaluation expected to complete 2027-06; comments via the NGCC forum): https://www.niccs.org.cn/niccs/Notice/pc/content/content_2100875480644800512.html (read in full)
- Chinese notice of the same list: https://www.niccs.org.cn/symmbzyjy/tzgg/pc/content/2100859557292625920/content_2100859557292625920.html (search snippet)
- ICCS/IETF 125 SAAG slides "Introduction to NGCC" (March 2026; launch 2025-02-05; call 2025-10-09; window to 2026-06-30; three categories planned: public-key, hash, block cipher): https://datatracker.ietf.org/meeting/125/materials/slides-125-saag-introduction-to-the-next-generation-commercial-cryptographic-algorithms-program-01 (PDF downloaded and read)
- Hash call notice (2025-10-09): https://www.niccs.org.cn/symmbzyjy/tzgg/pc/content/1976158633115258880/content_1976158633115258880.html (title only)
- jedisct1 gist "niccs-round1-pqc-candidates.md" (families, per-candidate caveats): https://gist.github.com/jedisct1/c7ba25dbae1eb9fe9de23dc339748dd4 (read)
- ngcc.dev (Saarinen; independent tracker, 729 active findings across 119 reports as of 2026-12-06): https://ngcc.dev/ and https://ngcc.dev/reports/index.html (read in full, three passes)
- NGCC technical report TR2 = eprint:2026/3132 (Saarinen, Ding; received 2026-11-30; reporting period 2026-09-21..11-20; 556 findings, 244 with AI-assisted primary credit to the authors; 63 findings credited to open Chinese models, 56 naming GLM-5.3): https://ngcc.dev/ngcc-dev-tr2.pdf (downloaded; all 569 per-finding records parsed from Part II, including 5 withdrawn)
- eprint:2026/2266 (Saarinen, received 2026-09-29: first week, 191 active findings across 89 candidates, 78 Critical; 110 disclosed by the author's team, 47 Critical) -- abstract page only
- eprint:2026/2232 (Xiong, Wang, received 2026-09-27; 84 public-key candidates, 16 "broken" against unmodified reference code; all findings AI-assisted) -- abstract page + artifact repo https://github.com/acprk/ngcc-round1-cryptanalysis (23 packages listed; 20 with summaries)
- eprint:2026/3050 MechCrypto (Wang, Cao, Wu, Li, Gao; received 2026-11-25; DeepSeek V4.1 Flash-1017; 115 principal results: 23 Critical / 10 High / 13 Medium / 62 Low / 7 Info; snapshot 2026-11-24) -- abstract page + https://github.com/MechMath/NGCC-results (README and results.csv read in full)
- Other ePrints (abstract pages): 2026/2250 (Xiao, DFR), 2026/2152 (Yuan et al., 7 hashes), 2026/2390 (Origami), 2026/2710 (UVW-KEM), 2026/2713 (CHAMP), 2026/2886 (revised MoFang), 2026/2935 (TRIKE)
- Press/secondary: https://freenode.net/article/an-ai-broke-five-of-chinas-new-crypto-candidates-in-a-day (Feussner's five Codex breaks, 2026-09-25); https://postquantum.com/security-pqc/china-ngcc-candidate-flaws/ (first three days); PQShield nist-sigs-zoo issue #94 (MechCrypto caution)
- Reference implementations: https://github.com/Tongsuo-Project/NGCC-candidates (not read)

## NGCC: how the attack rows were built
1. **ngcc.dev / TR2 rows (569):** one row per finding record in TR2 Part II (severity, layer, status, date, discovery credit parsed by script `parse_tr2.py`). Rules: layer Side-channel -> `side-channel`; Implementation/Evaluation -> `implementation`; Design+Critical+Confirmed with forgery/recovery/collision wording -> `break-practical`, with "below/cap/shortfall" wording -> `category-drop`, otherwise `break-theoretical` (also for Lead/Probable); Design High/Medium with "below" wording -> `estimate-drop`; everything else Design -> `structural-flaw`; the 5 withdrawn records -> `claim-refuted`. `discoverer=llm-assisted` when the credit line names AI assistance (AI, GLM-5.3, Doubao, Codex, GPT, Claude, Kimi, DeepSeek, Askus Operator/Luna, "with ... assistance"), else `human` (the LKQ "PQC Hunter automated tool" is marked human with a note). `practical=yes` only for Critical+Confirmed break/implementation/side-channel rows. `scope=some-params` when the title names a parameter set. Verification is in `notes`: Confirmed = independently reproduced per TR2 Section 3.2 ("human-confirmed"); Lead/Probable/Proof gap = not fully verified ("AI-claimed, not human-confirmed" when the discoverer was AI-assisted). `sec_before/after` left unknown (titles rarely state both).
2. **MechCrypto rows (46):** all Critical/High/Medium principal results from results.csv (Low/Info omitted: interoperability and API findings). All `llm-assisted`; notes say status is the authors' own gate and not independently confirmed.
3. **ePrint / forum rows (44):** 23 from the Xiong-Wang artifact packages (llm-assisted; dated at the ePrint received date 2026-09-27), 5 Feussner/Codex breaks (2026-09-25, reproduced by ngcc.dev the same day), and 16 human-authored ePrint results (Origami, UVW-KEM, TRIKE, DFR paper x4, hash paper x7, CHAMP, revised MoFang).

## NGCC coverage gaps (what is missing or weak)
- **Candidate list is complete (119)**, cross-checked ICCS notice (84 public-key) + ngcc.dev/TR2 (35 hashes). The hash list comes only from ngcc.dev/TR2; the ICCS hash-candidate notice itself was not located (search in Chinese and English failed). Hash candidate families/assumptions are ngcc.dev's one-line labels.
- **No first-round results exist yet**: ICCS says evaluation completes 2027-06; no ICCS status report, withdrawal list or down-select was found (search in Chinese for 撤回/退出 found nothing). All 119 are `active`. TR2 records only tracker withdrawals of *findings* (5), plus submitter-side parameter withdrawals noted in the gist (SQIsign2D-push1/2 Level-1 withdrawn by submitters).
- **ICCS forum posts** were not read directly (no stable URLs found); forum-origin findings are captured only through ngcc.dev/TR2 ("disclosed on ICCS NGCC forum" flag).
- **ePrint PDFs not read**: 2026/2266, 2026/2232, 2026/3050 bodies. Consequences: (a) the 16 schemes Xiong-Wang call "broken" are inferred from their artifact repo (23 packages, 3 without summaries: Qing Luan, SYDO, TriQ-KEX rows are low confidence); (b) MechCrypto's per-finding descriptions come from results.csv one-liners; the five candidates where MechCrypto exceeded the public snapshot are not all identified (MEGASCON is); (c) 2026/2266 first-week per-candidate list is not reproduced separately, but its findings are contained in TR2 (period 09-21..11-20).
- **Closed in v2.2 (2026-12-25):** the tracker findings dated 2026-11-21 to 2026-12-07 are now in `ngcc_update_attacks.csv`, from a snapshot of ngcc.dev (963 records); see `NGCC_UPDATE.md`. The v2.1 text of this gap follows for the record.
- **Findings after 2026-11-20** (TR2 cutoff) are on ngcc.dev (729 active vs 556 in TR2) but only in summary form; they are not individually in the CSV except where an ePrint exists (e.g. TRIKE 2026-11-18, revised MoFang 2026-11-13, CHAMP 2026-11-01, HAETAE is KpqC). Roughly 170 later tracker records are therefore missing.
- Structure/assumption labels for lattice/code candidates come from ngcc.dev one-liners and the gist; `unknown` structure is used where neither says (BW-KEM, CTL, LoongKEM, MAMBA-Frost, Polar-KEM, CreTAKE, MAMBA-NIKE).
- Submitter names are in the ICCS notice (read) but not copied into the CSV.

## KpqC coverage gaps
- TU/e round-1 and round-2 report bodies unread: GCKSign's two "serious concerns", any SOLMAE/FIBS/HAETAE/NCC-Sign/SMAUG round-1 findings, the round-2 PALOMA proof issues and the exact AIM2 exhaustive-search cost are missing or placeholders (GCKSign row dated to the report).
- Older bulletin threads (2023) beyond those found by search were not enumerated (Google Groups pagination unavailable), so some round-1 forum attacks (e.g. the GCKSign concerns, an "Enhanced pqsigRM" KpqC-side thread) may be missing.
- KpqC publishes no per-scheme elimination reasons; `nist-eliminated` outcomes are inferred from the attack timeline.
- The "advanced hybrid dual attack" behind NCC-Sign's 2024-10 level-3 parameter update, the KIISC-reported power/EM attack on SMAUG's Gaussian sampler, and the Korean side-channel paper on NCC/MQ-Sign (koreascience JAKO202404357603408) have no dated primary source here and were not added as rows.
