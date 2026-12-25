# Prior-art search: proof claims versus later breaks of PQC candidates

Search run 2026-12-25. Tags: **[V]** = I read the primary text (PDF text extracted and searched, or the page itself); **[V-kw]** = primary text obtained, examined by keyword search only, not read end to end; **[V-abs]** = primary abstract page only; **[S]** = search snippet or model-written page summary only.
Quoting: the tooling I work under allows me one short verbatim quote per report, so every other source statement below is a close paraphrase with a locator (section, page, or line in the extracted text). The extracted texts are kept in `/tmp/claude-1000/s/559030490202/scratchpad/novelty/sources_txt/` so the wording can be checked before anything is cited.

## (a) Verdict

**No earlier report found** of the quantitative result: nothing I could find relates a submission's proof claim to later breaks with counts, rates, a regression or a survival model, for any competition, and nothing reports a tally of the form "of N submissions with proofs, k were broken".
**Partial precedent exists only as untested qualitative claims and as taxonomies**: the hypothesis behind finding (1) and the split behind findings (1)/(2) are both in the literature (Damgård 2007, Bernstein 2019, Peikert 2021), and Bernstein 2023 says in print that the comparison has not been made.

How sure: this is a negative result from one day of searching. The parts most likely to hide a counter-example are the ones I could not open (section d): full texts of the two KpqC evaluation reports, Xiong-Wang and MechCrypto PDFs, Google Scholar's cited-by lists, and the pqc-forum beyond its own search box.

## (b) Closest items

### 1. Bernstein, "Quantifying risks in cryptographic selection processes", IACR ePrint 2023/1838 (2 Dec 2023) **[V]**
- URL: https://eprint.iacr.org/2023/1838 ; text read from a mirror of the 24 Nov 2023 version (https://cr-yp-to.viacache.net/papers/qrcsp-20231124.pdf), not the 2 Dec final. `sources_txt/qrcsp.txt`.
- What it says, Section 1.1 (lines 136-167 of the extracted text): it is easy to find literature suggesting that "provable security" reduces risk; Damgård's essay gives nothing beyond anecdotes for its claim about what design errors usually look like; measuring the security effect of a "select systems with reductions" rule (positive, negative, or insignificant) would first need the rule to be stated precisely (which reductions count, from which problems). On the opposite side, Koblitz and Menezes survey many failures of "provably secure" systems, but, in his words, "no data is collected in [66] regarding the number of failures of other cryptosystems", and there is no baseline count of systems of each type.
- Section 7.4 (lines 1187-1190): the literature proposes further predictors of security without scientifically testing them, and he points back to the provable-security citations as the example.
- Data in the paper: failure rates by selection stage only (33 of 69; 12 of 48; 10 of 28). **No tally by proof status, no proof variable coded, no dates.**
- Difference from the result: this paper states the gap; it does not fill it. Note for wording: the task brief says he "suggests it as a feature to code". What I found is slightly weaker: he names provable security as an unvalidated predictor and says a study would need a precise selection rule. I did not find a sentence proposing to code proof claims per submission (the brief may be drawing on the 2 Dec version or on Section 7.4's feature-correlation paragraph; check before quoting him as proposing it).
- Follow-ups: OpenAlex full-text search for the title returns three citing works (Potvin 2026, item 8 below; RFC 9955 "Hybrid Signature Spectrums", 2026; PQConnect, NDSS 2025). Semantic Scholar shows one citation. None is about proofs. The project notes already record GAUGE and the Post-AI paper citing it. ePrint search for the phrase "selection processes" returns only this paper. pqc-forum search for "Quantifying risks" returns nothing.

### 2. Peikert, pqc-forum thread "Looseness, security risks, and LWR vs. LWE" (messages of 18-22 June 2021) **[V-kw]**
- URL: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yx0wZuZP6ag (thread of about 25 messages, 92k characters; I extracted the passages around the empirical claims, I did not read every message).
- What it says: (i) an explicitly empirical claim that reductions which are tight in advantage but loose in time have, across the examples he knows, never hidden a real security gap, while advantage-loose reductions are behind several demonstrated losses (MQDSS is the named case); he calls the correlation very strong and says he has no explanation for it. (ii) A list of "ad-hoc" average-case lattice designs without worst-case hardness theorems that were later broken or weakened (early knapsack systems, short-basis generators, multilinear-map candidates, small-secret NTRU/LWE variants, overstretched NTRU), set against SIS and LWE, which have reductions and have resisted structural attack.
- Data: lists of examples. **No denominators, no counts, no competition population, no time axis.** Bernstein disputes the framing in the same thread.
- Difference from the result: this is the closest earlier statement of finding (1) (a reduction to the assumption goes with fewer breaks of the core mathematics), but it is an argument from remembered cases about reduction quality, for lattices only, not a measured rate over a defined set of candidates. It says nothing like finding (2) or (3).

### 3. Bernstein, "Comparing proofs of security for lattice-based encryption", IACR ePrint 2019/691 (June 2019; NIST 2nd PQC conference) **[V-kw]**
- URL: https://eprint.iacr.org/2019/691 ; text from https://csrc.nist.gov/CSRC/media/Events/Second-PQC-Standardization-Conference/documents/accepted-papers/bernstein-comparing-paper.pdf. `sources_txt/latticeproofs.txt`.
- What it says (Section 1, lines 263-300): a proof-based security argument can fail in four ways: the underlying problem is weaker than assumed; the proof is too loose; the attack is of a type the proof does not cover; the proof has an error. Each is illustrated by one historical "provably secure" failure. The body then compares what the known proof strategies achieve for 36 lattice KEM proposals from the NIST process. Section on review processes (lines 1983-1990) remarks that cryptography has far less study than software engineering of how long security problems take to be found.
- Data: a per-proposal comparison of proof coverage. **No relation of proof status to which proposals were broken.**
- Difference from the result: this is the conceptual source for splitting breaks into "attack on the assumption" versus "failure outside the proof" (the split between findings (1) and (2)), and the nearest thing to a coded proof-status table for competition candidates (lattice KEMs of one competition only). It does not test either against outcomes.

### 4. Damgård, "A 'proof-reading' of some issues in cryptography", ICALP 2007 **[V]**
- URL: https://cs.au.dk/~ivan/positionpaper.pdf. `sources_txt/damgard.txt`, lines 138-155.
- What it says: using Bleichenbacher's attack on PKCS#1 as the example, a reduction (even a loose one) shows the design has no shortcut around the hard problem, and he adds, as a matter of experience, that design errors mostly take the form of such shortcuts. No data.
- Difference from the result: a qualitative prediction. It predicts that proofs should mainly remove design-level failures. Findings (1) and (2) run the other way (association with core-mathematics breaks, none with design-level failures), so the result is new evidence against a published expectation, not a repeat of it. Worth citing as the claim being tested.

### 5. Koblitz and Menezes, "Critical perspectives on provable security: fifteen years of 'Another look' papers", Adv. Math. Commun. 13 (2019), ePrint 2019/1336 (updated 2024) **[V-kw]**
- URL: https://eprint.iacr.org/2019/1336 ; text from https://www.math.uwaterloo.ca/~ajmeneze/anotherlook/papers/critper.pdf. `sources_txt/critper.txt`, Table 1 at lines 959-985, discussion 1007-1010.
- What it says: Table 1 lists ten major provable-security claims whose proofs were later found fallacious (OAEP, Coron's signature bound, Boneh-Franklin IBE, GCM, HMQV, CBC-MAC/EMAC, triple encryption, XLS, a tweakable-encryption proof, an ideal-cipher/random-oracle result) with the paper that found each flaw; seven of the ten were in Crypto or Eurocrypt. It also notes the long delay that can separate a proof from the attack that invalidates it (OCB2: 2004 to 2018).
- Data: a hand-picked list of ten. **No denominator, no comparison group, no competition candidates.** This is the tally Bernstein (item 1) says lacks a baseline.
- Difference from the result: a case list of proof failures (the "proof-soundness gap" class inside finding (2)), not a rate and not a test of whether proofs help.

### 6. NGCC trackers and reports, 2026: a "Proof gap" class of findings, but no link to proof claims
- Saarinen and Ding, "NGCC Round 1: Independent Report on the First Two Months" (ePrint 2026/3132, NGCC-DEV-TR2, 30 Nov 2026) **[V-kw]**. https://eprint.iacr.org/2026/3132 ; full text from https://ngcc.dev/ngcc-dev-tr2.pdf (196 pp), `sources_txt/tr2.txt`. Findings carry a layer (Design / Implementation / Side-channel) and a status (Confirmed / Probable / Lead / Proof gap; ruleset p. 186: a Proof gap is a stated theorem or reduction that is invalid, incomplete or covers too small a query range, with no attack shown). By my count of finding headers in the extracted text, 31 of 569 listed findings have status Proof gap (5 High, 20 Medium, 2 Low, 4 Info); this count is mine, the report does not print it. Section 4 groups recurring design failures (leaky Fiat-Shamir signing, mask reuse, public keys exposing structure, and so on); Section 4.3 notes two findings that concern the premises of a proof. I searched every line containing proof, provable, theorem, reduction or "security argument" in the narrative sections: **no statistic on which candidates claimed proofs, and no cross-tabulation of proof claims against findings.**
- Saarinen, "Chinese NGCC Algorithms: The First Week of AI Cryptanalysis" (ePrint 2026/2266; arXiv 2612.20473, 13 Dec 2026) **[S, model summary of the arXiv HTML]**. https://arxiv.org/abs/2612.20473. 191 active findings: 76 design, 86 implementation, 29 side-channel; statuses 167 Confirmed, 10 Probable, 10 Leads, 4 Proof gaps. No breakdown of candidates by proof status.
- Wang, Cao, Wu, Li, Gao, "MechCrypto" (ePrint 2026/3050, 25 Nov 2026) **[V-abs]** plus repository README **[S]**. https://eprint.iacr.org/2026/3050 ; https://github.com/MechMath/NGCC-results. The abstract names security proofs as one of the artefacts an agent must keep consistent. The README uses the tracker's statuses and reports Confirmed / Proof gap counts per run (90/17 blind run of 13 Nov; 676/40 for the ngcc.dev snapshot of 9 Dec). No relation to candidates' proof claims.
- Xiong and Wang, "Cryptanalysis of the ICCS NGCC Round-1 Public-Key Candidates" (ePrint 2026/2232, 27 Sep 2026) **[V-abs]** plus repository README **[S]**. https://eprint.iacr.org/2026/2232 ; https://github.com/acprk/ngcc-round1-cryptanalysis. Eight design-level flaws, each said to repeat a pitfall known from NIST PQC; AI-assisted. The README mentions proofs for a few schemes (a reduction that does not apply to the submitted TRIKE key format; MAMBA-Frost proofs describing a different KEM than the test vectors). No general statement and no tally.
- Secondary coverage: postquantum.com, 23 Sep 2026 (104 findings on 65 candidates, 2 proof gaps) **[S]**; Forbes Technology Council, 7 Dec 2026 (61 implementation bugs and 43 design flaws among the first 104) **[S]**; MiniMax blog, 20 Nov 2026 (its model found gaps in proofs of peer-reviewed schemes; no tally) **[S]**.
- Difference from the result: these sources classify findings by layer and flag unsound proofs as a status. That overlaps the event coding behind findings (2) and (3) (design-level versus implementation; proof-soundness gaps). None codes whether a submission claimed a proof, and none relates such a claim to which candidates were broken. Finding (3) is not reported anywhere I looked.

### 7. Schwabe, "Some lessons learned from NIST PQC" (slides, 23 Apr 2025; revised from a PQCrypto 2022 invited talk) **[V-kw]**
- URL: https://cryptojedi.org/peter/data/panda-20250423.pdf. `sources_txt/schwabe.txt`, slide "2. Proving - so many failure modes".
- What it says: a tree of ways proofs failed in the NIST process (proof wrong with theorem right or wrong, scheme still secure or efficiently broken; proof does not apply to the scheme; theorem insufficient, with an attack hiding in non-tightness; proof too vague; theorem correct but useless), with Kyber and SPHINCS+ as worked cases, and a recommendation to use machine-checked proofs early. No counts.
- Difference: taxonomy of the "outside the proof" class, from a submitter's experience; no rates.

### 8. Other survival-style work (no proof variable)
- Gupta and Rana, "GAUGE", arXiv 2609.17281 (15 Sep 2026) **[V-kw]**. https://arxiv.org/abs/2609.17281. `sources_txt/gauge.txt`. Already in the project notes. I searched the text for covariate, provable, proof, reduction and worst-case: the only covariates in the backtest are family history and structure; **no proof or reduction covariate.**
- **New since the project notes:** Potvin, "How Long Encryption Lasts, and How Much of Today's Web Traffic Could Be Read Later: A Preregistered Survival Analysis and Exposure Estimate", Zenodo, v1.0, 14 Dec 2026 **[V-kw]**. https://doi.org/10.5281/zenodo.25174084. `sources_txt/potvin.txt`. Kaplan-Meier on 67 deployed confidentiality primitives (a primitive at one parameter set, taken from TLS, SSH, IPsec, mobile, Wi-Fi, Bluetooth, OpenPGP and US federal standards), 17 with a public practical break, survival at 25 years 0.63 (0.46 to 0.76); cites GAUGE and Bernstein 2023/1838. Units are deployed primitives, not competition candidates; **no covariates on proofs** (no occurrence of proof, provable or covariate in the text). Not prior art for the proof result, but a second competitor for the general "survival analysis of cryptographic breaks" claim that the notes do not yet list.

### 9. Smaller items
- Katz and Lindell's textbook (quoted in item 3's paper) asserts there are countless examples of unproven schemes being broken; no counts **[V via Bernstein 2019]**.
- Green, "In defense of provable security" (blog, 25 Jan 2013): many provably secure schemes fell to attacks outside the model; random-oracle schemes have a decent record; no data **[S]**. https://blog.cryptographyengineering.com/2013/01/25/in-defense-of-provable-security/
- Bernstein, blog "Understanding lattice risks", 30 Jun 2026 **[V-kw]**: argues worst-case-to-average-case reductions are a warning sign, not reassurance; anecdotes, no tally. https://blog.cr.yp.to/20260630-risk.html
- Bernstein's CAESAR-era "Features" page lists proofs as a feature that divides cryptanalytic work into three parts (the problem, attacks outside the constraints, proof errors); no outcome data **[V-kw]**. https://competitions.cr.yp.to/features.html
- Šarinay, "Interpreting hash function security proofs", ProvSec 2010: examines the arguments behind four "provably secure" hashes (MQ-HASH, FSB, SWIFFT(X), VSH); case study of four **[S]**. https://infoscience.epfl.ch/record/169626
- Andreeva, Mennink, Preneel, "Security reductions of the second round SHA-3 candidates" (ePrint 2010/381) and the 2012 follow-up (ePrint 2012/147): classify the reductions available for each SHA-3 candidate; no relation to which were broken visible in abstracts or snippets **[S]**.
- "SoK: How (not) to design and implement post-quantum cryptography" (ePrint 2021/462): qualitative remark that forcing an assumption into a paradigm can break the assumption, the proof, or both **[S]**.
- Das, "When Two Keys Become One" (ePrint 2026/3394, Dec 2026): breaks three key-exchange protocols that have proofs, with attacks that stay within the protocols' own security models; three cases, and a sign that the inside-or-outside-the-model distinction is in current use **[V-abs via ePrint search listing]**.
- NIST IR 8240, 8309, 8413, 8528, 8610 **[V-kw]**: each says proofs were encouraged but not required and discusses proofs scheme by scheme (for example the Kyber proof not applying to the compressed scheme, a bug in the qTESLA proof, the HAWK omSVP definition issue in IR 8610). Keyword search for proof and provable in all five found **no aggregate statistic relating proofs to eliminations or breaks.**
- KpqC evaluation reports (TU Eindhoven; ePrint 2023/1853 and 2024/2077): the tables of contents show per-candidate sections on provable-security claims **[S]**; abstract of the first is one sentence **[V-abs]**. Full texts not opened, so I cannot say whether either gives a summary count of flawed proofs. A per-candidate proof audit for one of the four cohorts is the most likely place for an unnoticed tally; read these before claiming novelty in print.

### Context from other domains (not prior art)
- Fonseca, Zhang, Wang, Krishnamurthy, "An empirical study on the correctness of formally verified distributed systems", EuroSys 2017: 16 bugs in three verified systems, all in the specification, shim layer or tools at the edge of the verified code, none in the verified protocols **[S]**. https://www.cs.purdue.edu/homes/pfonseca/papers/eurosys2017-dsbugs.pdf. Same shape as findings (1)+(2): the proved core holds, failures sit outside what was proved.
- Yang, Chen, Eide, Regehr, "Finding and understanding bugs in C compilers", PLDI 2011 (CompCert: bugs only in unverified parts) **[from memory, not checked this session]**.

## (c) Queries and sources checked

Web search (extended mode unless marked std):
1. "Quantifying risks in cryptographic selection processes" Bernstein "provable security" data failures cited
2. empirical study "security proof" OR "provable security" predicts whether cryptographic scheme broken hazard ratio survival analysis post-quantum candidates
3. NGCC candidates findings "security proof" "outside the proof" OR "outside the security proof" classification design-level AI-assisted 2026
4. "provably secure" submissions broken tally NIST post-quantum competition "security proofs" did not prevent breaks statistics (std)
5. GAUGE arXiv 2609.17281 survival analysis cryptographic assumptions "security reduction" covariate (std)
6. Koblitz Menezes "Critical perspectives on provable security" ... count of flawed proofs broken schemes (std)
7. Bernstein "Comparing proofs of security for lattice-based encryption" 36 submissions proof status table broken (std)
8. pqc-forum "security proof" submissions broken "provable security" "did not help" OR "fared better" OR "correlat" round 1
9. CAESAR competition candidates "security proof" broken statistics "with proofs" "were broken" (std)
10. SHA-3 competition candidates "security reductions" OR "provable security" candidates broken relation Andreeva Mennink Preneel (std)
11. Xiong Wang ePrint 2026/2232 NGCC public-key candidates design-level flaws "security proof"
12. ngcc.dev findings "Proof gap" category security proof candidates count report (std)
13. MechCrypto ePrint 2026/3050 ... "security proof" findings classification (std)
14. SoK flawed security proofs cryptography systematic survey count ... percentage
15. "blindfolded chimpanzee" NIST post-quantum Bernstein failure rates follow-up study predictors "security proof"
16. NIST additional signatures round 1 broken schemes analysis "security proof" ... 40 submissions lessons
17. KpqC round 1 evaluation report "security proof" broken candidates TU Eindhoven (std)
18. 2026 survey NGCC round 1 findings AI cryptanalysis taxonomy "security reduction" OR "security proof"
19. "security proofs" "post-quantum" candidates "Cox" OR "Kaplan-Meier" OR "hazard" "time to break" cryptanalysis dataset 2026
20. "Quantifying risks in cryptographic selection processes" cited in 2025 OR 2026 paper "failure rate"
21. "security proof" OR "security reduction" claimed in submission predictor of later break ... "NIST" "KpqC" "NGCC" survival
22. Damgård "A proof-reading of some issues in cryptography" "design errors usually materialize" (std)
23. pqc-forum "Looseness, security risks, and LWR vs. LWE" Peikert "advantage loss" "time loss" (std)
24. NGCC round 1 candidates "security proof" did not protect broken candidates ... December 2026
25. "provable security" "post-quantum" candidates broken "inside the security model" OR "outside the security model"
26. Abed Forler Lucks "General Classification of the Authenticated Encryption Schemes for the CAESAR Competition" "security proof" (std)
27. talk "lessons learned" broken post-quantum submissions statistics "security proofs" Real World Crypto OR PQCrypto 2024-2026
28. arXiv 2026 dataset attacks post-quantum candidates dated classified "proof" covariate "time to first break"
29. "with a security proof" OR "with security proofs" "without" schemes broken "more often" OR "less often" ... data
30. "security proof" candidates "broken" "proportion" OR "fraction" OR "odds ratio" OR "Fisher" ... NIST round 1 submissions
31. do security proofs prevent breaks? data from cryptographic competitions blog ... NIST PQC KpqC 2025 2026
32. "An Empirical Study on the Correctness of Formally Verified Distributed Systems" (std)
33. hash function OR block cipher competition "provable security" candidates versus "broken" statistics eSTREAM NESSIE SHA-3
34. CryptanalysisBench "security proof" Tier 1 breaks "design-level" KINDI lemma error (std)
35. Kim KAIST SCIS 2014 CAESAR survive candidates features prediction "security proof" (std)
36. "Report on evaluation of KpqC candidates" "provable security" claims flawed proofs summary (std)
37. "Competing for Attention" interview study participants cryptography competitions CCS 2025 security proofs (std)
38. "Two Clocks" post-quantum preprint survival analysis candidates "hazard ratio" proof claim 215 candidates (std; checks whether the study itself is already public: nothing found)
39. zenodo OR arxiv OR eprint 2026 "post-quantum" candidates "dated" attacks dataset "survival" "NGCC" "KpqC" hazard "proof"
40. SoK OR systematization "root causes" broken NIST PQC candidates ... "hardness assumption" versus "design flaw"
41. "provably secure" SHA-3 candidates FSB SWIFFTX ECOH eliminated ... (std)
42. Koblitz Menezes "random oracle model: a twenty-year retrospective" track record (std)
43. NGCC 第一轮 候选算法 安全性证明 被攻破 统计 分析 (Chinese; std)
44. Micciancio Regev lattice-based cryptography survey "worst-case" "never been broken" versus ad-hoc (std)

IACR ePrint site search, in the in-app browser (the search requires every term to match title or abstract): `"provable security" broken candidates empirical` (0); `NGCC` (18 results, all titles and abstracts read); `survival analysis broken cryptosystems` (0); `failure rate submissions security proofs broken` (0); `"provable security" empirical study` (2, unrelated); `"selection processes"` (1: Bernstein); `"security proofs" submissions broken statistics` (0); `"Post-AI"` (2); `"provable security" candidates broken tally` (0); `hazard cryptanalysis candidates dataset` (0); `"provable security" "post-quantum" broken submissions` (0); `"security proofs" "broken" survey failures competition` (0); `"proof gap"` (2, unrelated); `candidates broken statistics "security reduction" predict` (0); `"failure rates" cryptosystems` (3: Bernstein plus two unrelated); `"security proofs" lessons NIST broken` (0); `"provable security" risk empirical` (0); `AI-assisted cryptanalysis candidates "security proof"` (0). ePrint abstract pages opened in the browser: 2026/2232, 2026/3050, 2023/1853.

arXiv API (abstract search): post-quantum AND candidates AND (survival analysis OR hazard ratio OR Kaplan-Meier) (0); (provable security OR security proofs OR security reductions) AND (were broken OR later broken OR break rate OR failure rate) in cs.CR (1, unrelated); NGCC in cs.CR (2); (cryptanalysis OR cryptosystems) AND (time to break OR survival analysis OR hazard) in cs.CR (1, unrelated).

OpenAlex API: full-text search for the Bernstein title (3 citing works, listed in item 1). Semantic Scholar web search for the same title (1 citation shown).

NIST pqc-forum, its own search box in the browser: `"provable security" broken submissions rate` (1 thread); `"provable security" "broken" submissions proofs` (4 threads); `"Quantifying risks"` (0); `"security proofs" "were broken"` (0); `"provably secure" "track record"` (0). Thread opened: "Looseness, security risks, and LWR vs. LWE".

Primary texts obtained and searched (kept in `sources_txt/`): Bernstein 2023/1838 (mirror, 24 Nov 2023 version); NGCC-DEV-TR2; Koblitz-Menezes 2019; Bernstein 2019/691; Damgård 2007; Schwabe 2025 slides; GAUGE; Potvin 2026; NIST IR 8240, 8309, 8413 (upd1), 8528, 8610.
Pages read through a model-written summary: arXiv HTML of 2612.20473; MechMath/NGCC-results README; acprk/ngcc-round1-cryptanalysis README; ngcc.dev front page; postquantum.com NGCC article; Forbes piece of 7 Dec 2026; MiniMax blog of 20 Nov 2026; hackernoon "two clocks" essay of 9 Dec 2026 (unrelated to the study; anecdotal); eternax.ai ranking page (its "22.5% survival" is 9 of 40 on-ramp candidates advancing, nothing about proofs); Zenodo record page.
Project notes read first: `notes/sources/prior-art-experiments.md`, `prior-survival-work.md`, `competitors.md` (nothing in them on proofs versus breaks beyond the Bernstein line and the Kim & Kim lead).

## (d) Not accessed, or only partly

- **IACR ePrint PDFs** return HTTP 403 to automated fetching and the browser cannot extract text from PDFs. Not read in full: 2026/2232 (Xiong-Wang), 2026/3050 (MechCrypto), 2026/2266 (read via arXiv HTML summary instead), 2023/1853 and 2024/2077 (KpqC reports), 2019/1336 and 2019/691 (read from the authors' and NIST's copies instead). I did not try to get around the block.
- **Google Scholar**: returned its "unusual traffic" page (HTTP 429) on the first query. Not retried, so I have no Scholar cited-by list for Bernstein 2023/1838, Koblitz-Menezes or Damgård. Semantic Scholar's API also returned 429; its web page worked once.
- **OpenAlex "cites" filter**: I could not find the paper's OpenAlex work ID (title filter returned 0), so the citing-works list is from full-text search only and may be incomplete.
- **cr.yp.to** fails in the fetch tool (HTTP header parse error): the 2 Dec 2023 final of the Bernstein paper, his 24 Mar 2025 slides ("Can cryptographers be trusted?"; snippet shows the same 48% / 25% rates), and the NTRU Prime "risks of lattice KEMs" document of 31 Oct 2021 (its NIST copy exceeds the fetch size limit) were not read. The last one argues about claims that proofs control risk and could contain a tally; I did not see it.
- **Kim and Kim, "Who can survive in CAESAR competition at round zero?", SCIS 2014**: KAIST DSpace did not resolve. Still unread (also flagged in the project notes). It is a feature-based survival prediction for a competition; whether proof status is among its features is unknown.
- **"Competing for Attention" (CCS 2025 interview study)**: ACM PDF 403; abstract-level snippet only; interviews, no outcome data visible.
- **TU Eindhoven research portal** copy of the KpqC report: 403.
- **pqc-forum**: searched only through its search box with five queries; one thread scanned by pattern, not read in full. The kpqc-bulletin group and the official NGCC forum (PKC Forum) were not searched. ngcc.dev per-candidate report pages were not browsed.
- **TR2 and the NIST reports** were examined by keyword search over extracted text, not read cover to cover; a statistic phrased without the words proof, provable, theorem, reduction or "security argument" would have been missed.
- Several items above rest on model-written summaries of pages (marked [S]); numbers taken from them (for example the MechCrypto README counts) should be re-checked at the source before being quoted.
