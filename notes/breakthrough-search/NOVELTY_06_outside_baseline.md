# Prior-art search: early break rate of first-round candidates across open competitions

Search run 26 Dec 2026. Tags: **[V]** read from the primary document this session (full text searched or the cited page read); **[V-snap]** read from an archived snapshot; **[S]** search-result snippet only, primary not opened.
Quoting note: sources are paraphrased closely with locators (section, page, line, revision date) and exact figures; only one verbatim quote is used (item 1). Open the URL for the verbatim wording before citing.

## (a) Verdict

**Partial precedent.** No earlier report was found of the result itself: a one-definition, fixed-window (first weeks/months) break share compared across SHA-3, CAESAR, NIST LWC, NIST PQC and NGCC, or any NGCC-versus-symmetric-competition rate comparison.
What exists: (i) the measurement was proposed, with a one-competition estimate (AES), by Bernstein in 2020; (ii) single-competition early-break counts were published in real time for SHA-3 round 1 (close to the study's 20 of 51) and for NIST PQC 2017, and undated per-candidate tables exist for NIST LWC and CAESAR.

## (b) Closest items

### 1. Bernstein, "Cryptographic competitions", section 3.2 (the "early model" cited by ePrint 2023/1838) [V]
- URL: https://cr.yp.to/papers/competitions-20240113.pdf (J. Cryptology 37:7, 2024, doi 10.1007/s00145-023-09467-1; ePrint 2020/1608). The same sentence is already in the first version, https://cr.yp.to/papers/competitions-20201225.pdf, dated 25 Dec 2020 (line 844 of its text).
- This is reference [18] of "Quantifying risks in cryptographic selection processes" (https://cr.yp.to/papers/qrcsp-20231202.pdf, section 1.1), which cites "[18, Section 3.2]" for the model.
- What it computes, exactly: it treats a proposal as a random variable and defines p(M) as the probability that a break is published at most M months after the proposal; assumes independence across proposals; then gives one data point: "5 of the 15 AES submissions were publicly broken within 12 months", so p(12) is about 1/3. It does not name the five, gives no break criterion, no dates, and says this data should be replaced by much more data.
- It then (a) derives that a competition picking a random winner among submissions unbroken at 36 months picks a breakable one with probability (p(inf) - p(36)) / (1 - p(36)), with a made-up illustration (1000 proposals, 100 broken within 36 months, 10 between 36 and 180 months, so at least 0.01/0.9); (b) splits p into p1 (faster half) and p2 (slower half) and gives the winner-breakable probability for a "most efficient unbroken" rule; (c) suggests stratifying into p(M, Y) by proposal year Y, notes optimists might hope p(M, Y) falls with Y, and says many submissions to recent competitions were broken, pointing to his 30 Jan 2020 talk, PDF page 91.
- That talk (https://cr.yp.to/talks/2020.01.30/slides-djb-20200130-pqcrypto-16x9.pdf, pp. 88-91 [V]; same counts in the Bernstein-Lange 10 June 2019 talk, pp. 60-63 [V]) gives NIST PQC only: 8 of 69 submissions attacked by end of 2017, 22 by end of 2018, 30 by end of 2019.
- ePrint 2023/1838 section 1.1 [V] also states that there do not appear to have been quantitative studies of how competitions change security risk, and mentions a second model (its ref. [37]) in which every system is eventually broken, which it calls untestable.
- Difference from the result: one competition (AES), a 12-month window, no stated definition, no cross-competition table. But the study's quantity is p(M, Y) at M of about 2.6 months for Y = 2008, 2014, 2017, 2019, 2026, which is exactly the stratification this paper proposes. It must be cited as the origin of the framing; the study's contribution is the data, not the idea.

### 2. SHA-3 round 1: counts published in real time (the SHA-3 slice is largely precedented) [V-snap]
- SHA-3 Zoo (ECRYPT II, TU Graz), archived revisions, e.g. https://ehash.isec.tugraz.at/index.php%3Ftitle=The_SHA-3_Zoo&oldid=2760.html
  - Revision of 21 Dec 2008 (11 days after NIST posted the 51 on 10 Dec 2008): states that so far 14 of the 51 first-round candidates have been broken (per-candidate status column: broken / yes / none).
  - Later revisions replace this with a count of candidates officially conceded broken or withdrawn by their designers: 3 of 51 (29 Dec 2008, oldid=2856), 8 (14 Jan 2009, oldid=2901), 9 (6 Feb 2009, oldid=2935), 10 (18 Feb 2009, oldid=2988; still 10 on 16 Mar, 27 Mar, 1 Apr, 14 Apr and 16 Jun 2009).
  - The Zoo's table colour-codes third-party results on the main NIST requirements for the full function with recommended parameters, graded by how far below generic the complexity is (https://ehash.isec.tugraz.at/wiki/Cryptanalysis_Categories.html). **My count from the archived tables (not a figure the Zoo states), restricted to the 51:** 20 coloured rows on 29 Dec 2008 and 14 Jan 2009; 21 on 6 Feb and 18 Feb 2009 (day 70: 8 red, 6 orange, 5 yellow, 2 green-yellow, the last being CubeHash and JH with near-generic results); 25 on 16 Mar 2009 (day 96). The study's 78-day cut (about 26 Feb 2009) falls between the 18 Feb and 16 Mar snapshots, so "about 20 of 51" is essentially what the Zoo displayed (19 to 21 depending on whether the two near-generic rows count).
- Orman and Schroeppel, review of the First SHA-3 Candidate Conference (25-28 Feb 2009), IEEE Cipher, 15 Mar 2009, https://www.ieee-security.org/Cipher/ConfReports/2009/CR2009-SHA3.html [V]: of the 50-plus accepted submissions, 10 are conceded as broken, and a few more are seriously damaged in the view of several cryptographers.
- NIST, Dec 2008 announcement (https://www.nist.gov/node/404121) and ITL Bulletin March 2009 (https://csrc.nist.gov/files/pubs/shared/itlb/itlbul2009-03.pdf) [S]: since posting, three submitters have conceded their algorithms broken. Route Fifty, Jan 2009 (https://www.route-fifty.com/cybersecurity/2009/01/let-the-cracking-begin/300286) [S]: three of 51 out; NIST's Burr says probably more than three or four are broken.
- Schneier, "America's Next Top Hash Function Begins", Wired, 19 Nov 2008, https://www.schneier.com/essays/archives/2008/11/americas_next_top_ha.html [V]: 28 submissions had been made public by their submitters and six of those had been broken (before NIST's own posting).
- Dunkelman, "The Hitchhiker's Guide to the SHA-3 Competition" (slides, PDF dated 20 June 2012), https://www.cs.haifa.ac.il/~orrd/HashFuncSeminar/Lecture13.pdf [V], slide "What NIST Did?": at round-2 selection (July 2009, about 7.5 months) NIST had 27 broken submissions out of 51 and discarded them, leaving 24. The same deck notes there is a continuing debate about what counts as a broken hash function.
- End-state tabulations by fate, undated: https://competitions.cr.yp.to/sha3.html [V] marks 16 round-1 candidates broken and 10 withdrawn (26 of 51); Wikipedia "NIST hash function competition" [V] lists the same 16 with substantial weaknesses and 10 conceded. Fleischmann, Forler, Gorski, "Classification of the SHA-3 Candidates" (ePrint 2008/511; Dagstuhl 09031, https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.09031.5) [V]: per-candidate tables of best collision/preimage attacks and "submitter has conceded" flags, no totals or dates. NISTIR 7620 [V, keyword search]: no count of broken candidates; says attacks costlier than brute-force collision search might not disqualify, to encourage further analysis of candidates that were damaged without being clearly broken (section 2.2.1).
- Difference from the result: these are single-competition counts under each source's own definition (conceded; broken per the Zoo; broken per Dunkelman), at their own dates; none is a rate set beside another competition. They do show the SHA-3 figure is not new information: 14/51 at 11 days, about 20/51 at 70 days (Zoo table), 27/51 at 7.5 months.

### 3. NGCC 2026 material: only counts of candidates, NIST-PQC timing remarks and qualitative statements; no rate comparison with SHA-3, CAESAR or LWC
- Saarinen, "Chinese NGCC Algorithms: The First Week of AI Cryptanalysis", arXiv 2612.20473v1 (13 Dec 2026) = ePrint 2026/2266, https://arxiv.org/abs/2612.20473 [V, full text searched]. Cross-competition content: (i) 119 first-round candidates, compared with 69 for PQC and 51 for SHA-3 (candidate counts, section 1.1); (ii) BRUTUS covered all 57 first-round CAESAR candidates; manual spec analysis found flaws in three, two later withdrawn (section 1.2); (iii) conclusion: in one week NGCC round 1 received first-pass scrutiny of a scope that earlier, pre-AI competitions accumulated over months. No break counts or rates for any earlier competition.
- Saarinen and Ding, "NGCC Round 1: Independent Report on the First Two Months", ePrint 2026/3132, read from https://ngcc.dev/ngcc-dev-tr2.pdf [V, 196 pp, keyword search only]: no comparison with any earlier competition's break counts or timing (the only "comparison" sections are performance and sizes against ML-KEM and ML-DSA). Its own headline share: 51 of 119 submissions (42.9%) with at least one Confirmed Critical implementation finding.
- Ivezic, "NGCC Round 1: 104 Public Findings in Three Days", postquantum.com, 23 Sep 2026, https://postquantum.com/security-pqc/china-ngcc-candidate-flaws/ [V via fetch summary]: says NIST's first-round attacks arrived over months while NGCC's arrived in three days; gives attrition (not break) figures: NIST 69 to 26, China's 2018-19 competition 38 public-key to 14, KpqC four selected; remarks that every first round he followed lost a large share of candidates. No SHA-3/CAESAR/LWC numbers.
- Aumasson, "Cryptographic mass murder", 25 Sep 2026 (updated 27 Sep), https://www.bfswa.blog/p/cryptographic-mass-murder [V via fetch summary]: NGCC tracker counts (181 active findings, 32 of 119 with no report by 27 Sep); recalls breaking low-hanging SHA-3 submissions in 2008 as a student; says LLMs find in minutes what took humans hours or days. No SHA-3 number, no rate.
- freenode staff article, 29 Sep 2026 (https://freenode.net/article/an-ai-broke-five-of-chinas-new-crypto-candidates-in-a-day) [V via fetch summary]: five signature candidates attacked on 25 Sep; quotes a remark that one attack would have been found in a few weeks before AI. No earlier-competition figures.
- Xiong and Wang, ePrint 2026/2232 [S; abstract page returned HTTP 403] and their repository https://github.com/acprk/ngcc-round1-cryptanalysis [V README via fetch summary]: 16 of 84 public-key candidates broken against reference implementations; no comparison with earlier competitions in the abstract snippet or README.
- MechCrypto, ePrint 2026/3050 [S; HTTP 403]: blind agent run on all 119, 115 principal results, 23 Critical; abstract snippet has no earlier-competition comparison.
- Potvin, "How Long Encryption Lasts...", Zenodo, 14 Dec 2026, https://doi.org/10.5281/zenodo.25174084 [V, PDF full text searched]: Kaplan-Meier analysis of 67 deployed, standardised confidentiality primitives (17 practical breaks, S(25y) = 0.63) plus a harvest-now exposure estimate. Its unit is a standardised primitive, not a competition candidate; competitions, NGCC, SHA-3, CAESAR and LWC do not appear; it cites Bernstein 2023/1838 and GAUGE in related work only.
- Difference from the result: nobody found puts an NGCC break share next to SHA-3, CAESAR or LWC, and the only NGCC-versus-earlier comparisons are with NIST PQC 2017 and are about speed (days versus months), not a common-definition share.

### 4. NIST PQC 2017 early counts (already known to the project; listed for completeness)
- Moody, "The First NIST PQC Standards", 1 June 2022 slides, https://csrc.nist.gov/csrc/media/Presentations/2022/the-first-nist-pqc-standards/images-media/20220601-crypto-club-PQC.pdf [V]: posted 21 Dec 2017; three weeks later 12 schemes broken or significantly attacked; 5 withdrawals; 4 more broken/attacked by April 2018. The deck lists AES (15 candidates) and SHA-3 (64 submissions, 51 accepted) for process size only.
- Bernstein talks (item 1): 8 of 69 by end of 2017; 22 by end of 2018. ePrint 2023/1838: 21 of 69 broken during round 1, 33 of 69 by Dec 2023.
- Note for the study: every source uses 69 round-1 submissions; the study's denominator of 73 needs an explicit explanation. Twelve "broken or significantly attacked" at 21 days versus the study's 15 at 78 days is consistent only if the study's severity bar is stricter than NIST's.

### 5. NIST LWC round 1: NISTIR 8268 Table 3 (undated list for the whole round) [V]
- https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.8268.pdf (Oct 2019), section 2.2.2 and Table 3, "Summary of attacks and observations on the first-round candidates": forgery attacks on HERN and HERON, Lilliput-AE, Limdolen, Qameleon, Quartet, Remus, Simple, SIV-Rijndael256, SIV-TEM-PHOTON, SNEIK, Sycon, TGIF, Triad (13 entries); length extension: CiliPadi, FlexAEAD; distinguishing: Limdolen; undesirable properties: LAEM, SNEIK, CLX, TRIFLE. Covers the whole round (18 Apr to 30 Aug 2019, about 4.5 months); no dates; the report says practical attacks due to implementation bugs were not grounds for elimination and designer tweaks were ignored.
- Difference: a per-candidate list, no count, rate, window or comparison. The 13 forgery entries match the study's "about 13 of 56", so the LWC slice can be reconstructed from this table plus ePrint/forum dates.

### 6. CAESAR round 1 [mostly S]
- Abed, Forler, Lucks, "General classification of the authenticated encryption schemes for the CAESAR competition", Computer Science Review 22 (2016), ePrint 2014/792 [S; ePrint returned HTTP 403]: 57 first-round candidates from March 2014; nine were broken and withdrawn (over the whole first round, to July 2015).
- https://competitions.cr.yp.to/caesar-submissions.html [V]: the nine withdrawn are AES-COBRA, Calico, CBEAM, FASER, HKC, Marble (parameters), McMambo, PAES, PANDA; no dates or reasons on the page.
- BRUTUS (ePrint 2014/850) [not opened; described in arXiv 2612.20473 as above].
- Bernstein, "Cryptographic competitions", Fig. 3.4 [V]: survivor counts per phase only (CAESAR 56 to 29 to 15 to 7 to 6; SHA-3 51 to 14 to 5 to 1; NISTLWC 56 to 32 to 10 to 1; NISTPQC 69 to 26 to 15; eSTREAM 34 to 27 to 16 to 8; AES 15 to 5 to 1). Selection attrition, not breaks. Note CAESAR is 56 there and 57 in Abed et al. and BRUTUS.
- Difference: no early-window count for CAESAR found anywhere; the study's "about 16 of 57 within 78 days" has no published counterpart located (the only published total is nine withdrawn over 16 months, a different definition).

### 7. Other items checked, not prior art for this result
- CryptanalysisBench, arXiv 2607.18538v2 [V, keyword search]: pools AES (15), SHA-3 (50), LWC (55), PQC (63) candidates; 49 Tier-1 schemes with practical breaks; remarks that some were broken early in their competitions; no per-competition break shares, no dates.
- GAUGE, arXiv 2609.17281 [V, keyword search]; Post-AI Cryptography, arXiv 2612.00760 [V, keyword search]: nothing on competition break rates.
- Trummova et al., "Competing for Attention", CCS 2025, https://teamusec.de/pdf/conf-ccs-trummova25.pdf [V, keyword search]: interviews; mentions that NESSIE ended without a stream cipher because all candidates were broken; no statistics.
- Bernstein, eSTREAM attack notes, https://cr.yp.to/streamciphers/attacks.html [V]: per-cipher status (broken / withdrawn / unresolved / claimed security) for eSTREAM submissions and versions; no totals, windows or comparison.
- NIST IR 8240 (PQC round 1), IR 8528 (signature on-ramp round 1) [V, keyword search]: no break tallies.
- Scenarica (4 Nov 2026), hackernoon ranking of 60 algorithms (11 Dec 2026, first 100k characters), CISO Platform (4 Dec 2026), Concordia "AI Safety in China" brief 34 (10 Dec 2026), arXiv 2611.41407: no competition break-rate comparison.

## (c) Queries and sources checked

Project notes read first (read-only): notes/sources/prior-art-experiments.md (headings and all lines matching SHA-3, CAESAR, LWC, eSTREAM, NESSIE, AES, Potvin, Zenodo, 1838, 3132, 2266, 2232, 3050, baseline), prior-survival-work.md (full), competitors.md (headings and the same keyword lines).

Web searches (WebSearch; "ext" = extended mode):
1. Bernstein "Quantifying risks in cryptographic selection processes" AES submissions probability broken "12 months" model
2. NGCC round 1 break rate compared to SHA-3 competition CAESAR first round candidates broken AI cryptanalysis 2026 (ext)
3. Potvin "How Long Encryption Lasts" zenodo 2026
4. SHA-3 competition first round 51 candidates how many broken before first candidate conference February 2009
5. "SHA-3 Zoo" statistics first round candidates broken "of the 51" collision preimage attacks conceded broken months
6. CAESAR competition first round 57 submissions how many broken withdrawn within months ... AEZoo ... (ext)
7. NIST lightweight cryptography round 1 56 candidates number broken attacked ... NISTIR 8268
8. comparison cryptographic competitions fraction of submissions broken AES SHA-3 CAESAR NIST PQC ... attrition survival curve (ext)
9. NGCC candidates broken "SHA-3" OR "CAESAR" OR "lightweight" earlier competitions ... historical rate comparison blog (ext)
10. China NGCC cryptography competition AI broke candidates "NIST" 2017 "three weeks" comparison "SHA-3" history of early breaks
11. Bernstein talk slides competitions "broken" SHA-3 first round "CAESAR" ... "NISTPQC" "69 submissions" "22 broken"
12. NIST additional signatures on-ramp 40 candidates broken within weeks compared to 2017 round 1
13. NGCC "of the 84" OR "84 public-key" candidates broken percent "more than half" OR "two thirds" ... (ext)
14. "Competing for Attention" interview study participants cryptography competitions CCS 2025
15. Schneier SHA-3 2008 2009 "have been broken" candidates "of the 51" ...
16. NIST lightweight cryptography round 1 candidates practical forgery attacks broken list ... count of 56
17. "AEZoo" OR "AE Zoo" CAESAR candidates cryptanalysis overview "first round" broken ... withdrawn
18. "cryptographic competitions" history "were broken" "within a year" OR "within months" ... retrospectives lessons learned (ext)
19. NGCC 首轮 候选算法 被攻破 比例 AI 密码分析 对比 NIST SHA-3 竞赛 历史 破解率 (ext)
20. "NGCC" cryptanalysis AI Hacker News OR Schneier OR "Matthew Green" OR Aumasson blog "SHA-3" ... historical baseline (ext)
21. Fleischmann Forler Gorski "Classification of the SHA-3 Candidates" broken candidates count table
22. Abed Forler Lucks "General classification ... CAESAR" attack overview table ... withdrawn ... dates
23. Cloudflare blog post-quantum signatures on-ramp "of the 40" broken
24. NGCC AI cryptanalysis "SHA-3" 2008 "broken" "first round" ... skeptic ... pqc-forum discussion December 2026 (ext)
25. Kelsey OR Burr OR Chang SHA-3 competition retrospective "first round" candidates "broken" "within" weeks
26. Bernstein CAESAR DIAC 2014 slides "57 submissions" withdrawn broken
27. "survival analysis" OR "Kaplan-Meier" OR "time to break" cryptographic competition candidates ... hazard (ext)
28. pqc-forum NGCC "round 1" candidates broken compared "2017" "69" ... faster than NIST first round statistic
29. eSTREAM OR NESSIE OR "Password Hashing Competition" submissions "were broken" within first year count
30. "NGCC" "SHA-3 Zoo" OR "SHA-3 competition" candidates broken "in the first" months "51" ... "twice" OR "double" (ext)
31. "NGCC" "break rate" OR "attrition rate" OR "survival" candidates "pre-AI" competitions baseline ... December 2026 (ext)
32. AI cryptanalysis competitions "historical baseline" "first-round" candidates broken "78 days" OR "first three months" OR "first 90 days"
33. Saarinen NGCC talk OR interview OR blog "SHA-3" OR "CAESAR" ... "BRUTUS" history early cryptanalysis rate
34. "MechCrypto" NGCC agent-assisted cryptanalysis ... comparison earlier competitions
35. NIST additional signatures round 1 July 2023 "40" candidates "broken" within first month ... pqc-forum summary
36. "cryptographic competitions" "fraction" OR "proportion" OR "percentage" "broken" submissions over time each competition ... plot

arXiv API (title/abstract search, newest first): all:NGCC AND cryptanalysis (1 hit: 2612.20473); "cryptographic competitions" AND broken; "first-round candidates" AND "break rate"; "survival analysis" AND cryptographic AND candidates; "SHA-3 competition" AND CAESAR AND broken; "AI cryptanalysis"; "Next-generation Commercial Cryptographic"; "time to break" AND cryptographic AND competition. No further relevant hits.

Semantic Scholar API: one query answered ("AI cryptanalysis competition break rate baseline": only 2612.20473 and CryptanalysisBench relevant); the rest rate-limited (see d).

Documents fetched and searched in full text: qrcsp-20231202.pdf; competitions-20240113.pdf and -20201225.pdf; Bernstein talks 2020.01.30 (pp. 88-93) and 2019.06.10 (pp. 60-63); blog.cr.yp.to index (no 2026 post on NGCC or competition break rates; latest 14 Aug 2026); competitions.cr.yp.to (sha3, caesar, caesar-submissions, aes, estream, index); cr.yp.to/streamciphers/attacks.html; ten SHA-3 Zoo revisions (oldid 2760 to 3131) and its Cryptanalysis Categories page; Dagstuhl copy of Fleischmann-Forler-Gorski; NISTIR 7620, 8268, 8240, 8528; Moody 2022 slides; Dunkelman lecture 13; Radziszowski RIT SHA-3 slides (nothing relevant); Kelsey CHES 2013 slides (nothing relevant); arXiv 2612.20473; ngcc.dev TR2; Potvin PDF and Zenodo record; arXiv 2607.18538, 2609.17281, 2612.00760; CCS 2025 interview study; Wikipedia "NIST hash function competition"; IEEE Cipher conference report; Schneier 2008 essay; and the 2026 blog/news pages listed in items 3 and 7.

## (d) Not accessed, or only partly

- IACR ePrint: HTTP 403 on every direct request tried (2014/792 PDF, 2026/2232 and 2026/3050 abstract pages); not retried or worked around. Consequences: Abed-Forler-Lucks read only as a search snippet (its attack table and any dates not seen); BRUTUS 2014/850 not opened; Xiong-Wang and MechCrypto bodies not read (snippets and one README only); 2026/3132 and 2026/2266 read from ngcc.dev and arXiv copies instead.
- DBLP search API: bot-check page; not pursued. Semantic Scholar API: rate-limited after one query.
- AEZoo (aezoo.compute.dtu.dk) and the CAESAR mailing list / committee round reports: not located or opened; no CAESAR committee document tabulating breaks was found.
- NIST LWC round-1 official comments and the lwc-forum; pqc-forum threads on NGCC; hash-forum archive: not opened. Social media (Mastodon, X) and the NGCC forums: not searchable here.
- ngcc.dev TR2 (196 pp) and NISTIR 7620: keyword search only, not read end to end. hackernoon article: first 100k of 228k characters. kubeblogs article (23 Dec 2026): only a teaser page loaded.
- ScienceDirect copy of Abed et al., Springer chapter "The Start of the Competition" (10.1007/978-3-642-35999-6_6, says many of the 37 non-advancing SHA-3 candidates were broken or slow) [S only].
- The five AES submissions Bernstein counts as broken within 12 months are not named in his paper; not traced further.
