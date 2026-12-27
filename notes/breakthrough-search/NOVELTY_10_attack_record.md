# Prior-art search for attempt 10 (design team's prior attack record and the hazard of a first severe result)

**Verdict: no earlier measurement found outside this project.** No paper, report, forum thread or blog post
located in this search codes, for a defined set of cryptographic proposals or competition candidates, whether the
designers had previously published attacks (or any other property of the design team) and relates it to whether
or how fast the design was broken; what exists is opinion ("Schneier's law"), one anecdotal count by Schneier on
the fifteen AES candidates (1999), and measurements on software contests and code bases. The question is,
however, **partly anticipated inside this project**: `has_prior_pq_designer` (design experience, coded from
memory) already has an estimated hazard ratio of 0.53 (0.32 to 0.87) in an exploratory adjusted model, and the
author and institution counts are in the Section 4.4 predictor, so attempt 10 is a new exposure but not the
project's first team-level covariate.

Run 2026-12-27, after `PREREG_10_attack_record.md` was committed (00e485e) and without looking at
`data/ledger/attack_record/` or at any outcome of attempt 10. Read-only apart from this file.

Tags: **[V]** read at the source in this session (page text or PDF text); **[V-abs]** abstract page only;
**[S]** search-result summary only, not opened; **[P]** file of this project.

## Closest items

### A. Cryptography: counts or statements about designers

1. **Schneier, "Security in the Real World: How to Evaluate Security"**, Computer Security Journal, 1999 (from a
   talk at CSI NetSec, St. Louis, 15 June 1999). https://www.schneier.com/essay-031.html **[V]**
   - What it reports: of the 15 AES submissions four had been broken by then; the five candidates ranked top in a
     poll of cryptographers were, in his words, "designed by teams that have
     cryptanalysts on them"; designers who have not broken published algorithms should not expect their designs
     to be studied.
   - Data: the 15 AES candidates, counted informally; the broken four and the top five are not named, no rule
     for "has cryptanalysts", no cross-tabulation of the two, no test.
   - Closeness: **the nearest thing found in cryptography; an anecdote with counts, not a measurement.** It is
     about selection by poll (perceived quality), not about which candidates were broken. It should be cited as
     the earliest statement of the association on a competition's candidates.
2. **Schneier, "Memo to the Amateur Cipher Designer"**, Crypto-Gram, 15 Oct 1998.
   https://www.schneier.com/crypto-gram/archives/1998/1015.html **[V]**; **"Schneier's Law"**, blog, 15 Apr 2011.
   https://www.schneier.com/blog/archives/2011/04/schneiers_law.html **[V]**; **"A Self-Study Course in
   Block-Cipher Cryptanalysis"**, Cryptologia 24(1), 2000, doi 10.1080/0161-110091888754 **[S]**.
   - The folk statement and its corollary (only people who have spent years breaking designs produce good ones).
     The 2011 post traces the idea to Babbage (1864) and Kahn, says Doctorow named it in 2004, and links the
     Dunning-Kruger paper as a related effect. No data on designs or designers in any of the three; neither the
     post nor its comments cite a test.
   - Closeness: **opinion without data.**
3. **Bernstein, "Quantifying risks in cryptographic selection processes"**, ePrint 2023/1838.
   https://eprint.iacr.org/2023/1838 **[P, full text in `notes/sources/bernstein-qrcsp-2023.txt`]**
   - Measured: currently-known-failure rates of three selection stages over the 69 NIST 2017 submissions (33
     broken; 12 of 48 round-1 survivors; 10 of 28 round-2 picks). Section 7.1 states the hypothesis that
     designers will already have removed the dangers apart from rare mistakes and occasional submissions by
     non-experts, and rejects the 90% figure attached to it. Section 7 suggests coding features of submissions
     (pages of security analysis, the word "conservative").
   - No covariate describing the designers; no model. Closeness: **related measurement (break rates of the same
     population), not this one.**
4. **Bernstein, "Cryptographic competitions"**, J. Cryptology 37 (2024), version of 13 Jan 2024.
   https://cr.yp.to/papers/competitions-20240113.pdf **[V, PDF text searched for: Schneier, amateur, experience,
   reputation, track record, team, submitters, skill]**
   - A model p(M) for the chance that a proposal is publicly broken within M months, with the AES candidates as
     illustration; experience is mentioned only for the CAESAR selection committee and for software
     optimisation. Nothing on designers as predictors. Closeness: **related framing, no designer measurement.**
5. **Brown, "Layering diverse cryptography to lower risks of future and secret attacks: post-quantum
   estimates"**, ePrint 2021/608 **[V-abs]**, and the pqc-forum thread "Estimates favoring layered diverse PQC",
   17 to 19 May 2021, https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OpFVbuMYk8c **[V, last post
   truncated]**
   - A risk model with invented inputs; in the thread Bernstein proposes estimating break probabilities from
     real attack histories, and Brown describes that as a pool of cryptographers of varying unknown skill
     proposing schemes. Skill is a latent quantity in a prior, never observed or coded. Closeness: **opinion and
     modelling without data.**
6. **Trummová, Schmüser, et al., "Competing for Attention: An Interview Study with Participants of Cryptography
   Competitions"**, CCS 2025. https://teamusec.de/pdf/conf-ccs-trummova25.pdf **[V, PDF text]**
   - 20 interviews with participants of AES, SHA-3, NESSIE, eSTREAM, CAESAR, NIST LWC, NIST PQC, the additional
     signatures and KpqC. Some participants said big teams and teams with well-known members have an easier time
     developing and defending a submission, and this was widely assumed to give stronger submissions; about half
     said they or their team analysed other submissions. No outcome data.
   - Closeness: **opinion (reported perceptions), about team size and standing, not attack record.**
7. **NIST status reports**: IR 8240 (2019), IR 8309 (2020), IR 8413-upd1 (2022), IR 8545 (2025), IR 8528 (2024,
   first round of the additional signatures). https://nvlpubs.nist.gov/nistpubs/ir/ **[V, PDF text of all five
   searched for: experience, track record, reputation, submission team, submitters, team size, number of
   submitters/authors, countries, amateur]**
   - Attacks are listed per candidate. The only statement about teams is the evaluation criterion that a simple
     design reflects the team's understanding and confidence (IR 8528 section 2.5; similar wording in IR
     8240). No statistic about teams. Closeness: **none.**
8. **NGCC reports of 2026**: Saarinen and Ding, ePrint 2026/3132; Saarinen, ePrint 2026/2266 (arXiv 2612.20473);
   Wang et al. (MechCrypto), ePrint 2026/3050; Xiong and Wang, ePrint 2026/2232 **[V-abs, all four]**
   - Findings by candidate, severity, design against implementation, recurring vulnerability classes, share
     found with AI. No abstract mentions any property of the submitting teams. PDFs not read (see Limits).
     Closeness: **none found.**
9. **Green et al., "How Hard Have We Looked? Measuring Public Cryptanalytic Effort"**, https://bitsofwork.org
   **[V]**
   - Maps about three thousand author identities to assumption classes and estimates research effort per class.
     It does not label authors as designers or attackers, holds no per-scheme break outcome tied to a design
     team, and disclaims prediction. Closeness: **none; a possible data source for an exposure, not a prior
     result.**
10. **White-box contests (WhibOx 2017, 2019, 2021, 2024)** **[S]**: designers and breakers are the same pool of
    participants and every or nearly every submission was broken (94 of 94 in 2017; 97 of 97 within two days in
    2021). The write-ups found (ePrint 2020/342; ePrint 2022/385, where the top breaking team and the winning
    design team write together) describe attacks and designs; none relates a designer's breaking record to how
    long that designer's own submissions lasted. The contest sites publish the raw tables from which this could
    be computed. Closeness: **the data exist, no analysis found.**

### B. This project's own earlier treatment

11. **Design experience as a covariate** **[P]**: `has_prior_pq_designer` in `data/ledger/scheme_features.csv`
    (an author had designed an earlier public post-quantum scheme; "best effort, from author knowledge",
    `data/ledger/FEATURES.md`).
    - `ADVERSARY_FAMILY_report.md`, section 3: in the Cox model for core events adjusted for novel assumption,
      own assumption, prior designer and no full-scheme theorem, the covariate's own hazard ratio is **0.53
      (0.32 to 0.87)**. Exploratory, not pre-registered, four processes including NGCC.
    - Used as an adjuster in `ADVERSARY_05_report.md` (B5) and `ADVERSARY_07_report.md`, and named in the paper
      (Section 3, "after adjusting for a novel or own assumption, a prior designer and the absence of a full
      security statement").
    - Closeness: **related measurement on the same population, different exposure.** A team with an earlier
      designer will often also contain someone with a published attack, so the two exposures are likely to be
      strongly associated; attempt 10's primary model does not include `has_prior_pq_designer`. A reader who
      knows the 0.53 will ask whether an attack-record effect is anything more than this one re-measured.
12. **Team size and institutions in the break predictor** **[P]**: paper Section 4.4 and
    `notes/03-key-results-running.md` (E3). Author and institution counts are among the "hard" features of the
    logistic model for a severe event within a year (AUC 0.80 on the 2023 signatures). Standardised
    coefficients recorded in the notes: more authors +0.25 to +0.32 (more likely broken), more institutions
    -0.77 (less likely); the paper names a single institution as part of the high-risk profile. `has_industry_author`
    exists in the feature file and was used as an adjuster only.
    - Closeness: **related measurement (team size, institutions, industry), already in the paper.**
13. `notes/sources/prior-art-experiments.md`, section C2 and gap 1 **[P]**: an earlier search of this project
    (7 Dec 2026) for team size or experience as predictors of scheme failure found no study and listed "team
    size/experience" among the covariates nobody had modelled. Consistent with this search.

Nothing else in `notes/` or `paper/paper.md` treats designers: no file mentions Schneier's law, an attack
record, or cryptanalysis experience of designers (grep over all `.md` files, PREREG_10 excluded).

### C. Nearest analogues outside cryptography (software built and then attacked)

14. **Ruef, Hicks, Parker, Levin, Mazurek, Mardziel, "Build It, Break It, Fix It: Contesting Secure
    Development"**, CCS 2016 (arXiv 1606.01881); extended as **Parker et al.**, ACM TOPS 23(2), 2020 (arXiv
    1907.01679). https://arxiv.org/abs/1907.01679 **[V, ar5iv full text]**
    - Measured: in contests where teams first build a specified system and then attack one another's, which team
      properties predict (a) whether a security bug was found in a team's build and (b) how many bugs a team
      found in others'. Data: three contests, 156 teams, 406 participants.
    - Found, for builds (logistic model, Table 6): each extra team member lowers the odds of a security bug
      (odds ratio 0.705, 95% 0.5 to 1, p = 0.051, reported as just short of significance); average years of
      programming experience, number of languages known and the security-course (MOOC) indicator did not stay
      in the model; language type and contest dominate. **No covariate for the builders' attack experience was
      measured.** In the other direction (Table 9): break-it teams that had also qualified as builders found
      about four more security bugs (coefficient 4.03, 95% 0.13 to 7.92, p = 0.045).
    - Closeness: **the nearest measured analogue** (a competition, designs attacked by peers, team covariates,
      outcome = broken or not), in software, and it tests "builders make better breakers", not "breakers make
      better builders".
15. **Edmundson, Holtkamp, Rivera, Finifter, Mettler, Wagner, "An Empirical Study on the Effectiveness of
    Security Code Review"**, ESSoS 2013. https://people.eecs.berkeley.edu/~daw/papers/coderev-essos13.pdf **[V]**
    - 30 hired web developers reviewed one application with seven known vulnerabilities. Years of experience in
      development, web development or security, education and certifications did not correlate significantly
      with the number of vulnerabilities found; years of security experience correlated only with the accuracy
      of reports; number of earlier security reviews was marginal (r = 0.31, p = 0.09).
    - Closeness: **analogue about finding, not designing; experience did not predict.**
16. **Acar, Stransky, Wermke, Mazurek, Fahl, "Security Developer Studies with GitHub Users: Exploring a
    Convenience Sample"**, SOUPS 2017. https://www.usenix.org/conference/soups2017/technical-sessions/presentation/acar
    **[V-abs]**
    - 307 GitHub users wrote security-relevant code. Self-reported years of experience related to both
      functionality and security; student status, professional status and security background did not.
    - Closeness: **analogue; a security background did not predict more secure output.**
17. **Bosu, Carver, Hafiz, Hilley, Janni, "Identifying the characteristics of vulnerable code changes"**, FSE
    2014, doi 10.1145/2635868.2635880 **[V-abs]**: 267,046 review requests in 10 open-source projects, 413
    vulnerable changes; changes by less experienced contributors were 1.8 to 24 times more likely to be
    vulnerable. **Meneely et al., "When a Patch Goes Bad"**, ESEM 2013, doi 10.1109/ESEM.2013.19 **[V-abs]**:
    124 vulnerability-contributing commits in Apache httpd; a commit was twice as likely to be one when its
    author was new to the file. **Meneely and Williams, "Secure open source collaboration: an empirical study
    of Linus' law"**, CCS 2009, doi 10.1145/1653662.1653717 **[V-abs]**: in the RHEL4 kernel, files changed by
    nine or more developers were 16 times more likely to have a vulnerability. **Shin, Meneely, Williams,
    Osborne**, IEEE TSE 2011, doi 10.1109/TSE.2010.81 **[V-abs]**: developer-activity metrics among predictors
    of vulnerable files in Firefox and the RHEL kernel.
    - Closeness: **analogues for "experience" and "team size" as predictors of flaws**; general or
      project-specific experience, not attack experience.
18. Not found for the nearest non-software analogues either: adversarial-example defences (Tramèr et al. 2020
    broke 13 published defences; a 2025 benchmark counts over thirty broken) **[S]**: no study of whether
    defence authors with attack papers fare better; attack-defence CTFs **[S]**: no study correlating a team's
    offensive and defensive results was returned (a 2016 Naval Postgraduate School thesis on DEF CON 22 strategies
    was not opened). Scientometric studies relate team size to retractions in general science (smaller teams,
    more retractions; Scientometrics 2021) **[S]**; nothing specific to cryptography.

## What was searched and returned nothing relevant

- **IACR ePrint** search box, in the browser (the search requires every term): `"Schneier's law"`; `designers
  "cryptanalysis experience" broken submissions`; `"survival analysis" cryptographic schemes broken`; `empirical
  study cryptographic competition submissions broken statistics`; `"track record" designers cryptanalysts
  competition`; `"lessons learned" NIST post-quantum standardization process broken candidates`; `predicting
  which cryptosystems will be broken hazard`; `designers cryptanalysts experience` (3 unrelated hits);
  `bibliometric`; `scientometric`; `amateur designers`; `Schneier designers break own`; `Schneier amateur`;
  `statistics broken schemes authors experience`; `failure rates submissions` (8 hits, only 2023/1838 relevant);
  `cryptographic competitions broken candidates` (2026/2266; 2014/792, a design classification of CAESAR
  candidates); `NGCC` (19 hits, the four above read as abstracts).
- **arXiv API**, 18 queries over abstracts, among them: "Schneier's law"; Schneier AND law in cs.CR;
  "cryptographic competition" with empirical/statistical/survival; cryptanalysis AND designers AND "track
  record"; post-quantum AND submissions AND broken with predict/hazard/survival; NIST AND candidates AND broken
  AND designers; cryptosystems AND "survival analysis"; "time to break"; "failure rate" AND submissions;
  Kaplan-Meier AND cryptographic; cryptography AND "co-authorship"; cryptographic AND scientometric. Only
  CryptanalysisBench, the NGCC first-week paper, a 2021 survey of NIST signatures and BIBIFI came back.
- **NIST pqc-forum**, the group's own search, 13 queries: `"Schneier's law"`; `Schneier designers break` (2 hits,
  neither on this); `"track record" designers` (1 hit, a Classic McEliece category thread); `amateur
  submissions broken`; `"anyone can design"`; `"cryptanalysis experience"`; `"experienced cryptanalysts"
  designers submissions broken`; `inexperienced designers`; `reputation submitters broken`; `"number of
  authors" OR "number of submitters" broken`; `"failure rate" submissions designers` (3 hits, on decoding
  failure rates and the risk document); `"designed by" cryptanalysts confidence`; `cryptanalysts "design team"
  OR "submission team" experience broken`. All others: no conversations matched.
- **General web search** (38 queries, 4 in extended mode), covering: an empirical test of Schneier's law;
  designers' experience, track record, team size or author count against NIST PQC breaks; survival analysis of
  cryptographic schemes; SHA-3, CAESAR, eSTREAM, AES, Password Hashing Competition, NIST lightweight and WhibOx
  candidates by submitter type; lessons-learned talks (Schwabe 2022 and 2025; no talk by a NIST author on
  submitter experience found); KpqC evaluation reports (ePrint 2023/1853: per-scheme analysis, no team
  statistics in what the search showed); bibliometrics of post-quantum cryptography (general field-level
  studies only); chaos-based image ciphers by designer community (no count found); blogs of Green, Aumasson,
  Saarinen, Beullens and Bernstein (nothing on designers' attack records); Dunning-Kruger and cryptographic
  designs (nothing measured).
- **Google Scholar**: three queries returned no matching article (`"Schneier's law" empirical designers
  cryptanalysis experience broken`; `"cryptographic competitions" designers "cryptanalysis experience" OR
  "attack experience" broken submissions empirical`; `"Schneier's law" cipher designers evidence`, whose three
  hits were a penetration-testing handbook chapter, a thesis and a practitioner book). The fourth query was met
  by Google's unusual-traffic page; I stopped there.
- **Crossref** bibliographic search, five queries on the same themes: nothing relevant. **OpenAlex** search:
  refused with HTTP 429 (its lookup by DOI worked and supplied the abstracts in section C).

## Limits

- IACR ePrint PDFs were not opened (abstract pages only, as instructed); so the full texts of 2026/3132,
  2026/3050, 2026/2232 and the KpqC reports were not checked for a passing remark about submitting teams. The
  project's earlier keyword search of 2026/3132 (`NOVELTY_09`) did not look for this.
- Kim and Kim, "Who can survive in CAESAR competition at round zero?", SCIS 2014 **[S]**, remains unread (the
  KAIST link was dead on 7 Dec). A citing paper describes it as predicting which characteristics of the
  *submissions* help survival; nothing suggests it uses properties of the designers, but that is unverified.
- Google Scholar's cited-by lists (for Schneier's memo, Bernstein 2023/1838, BIBIFI) were not walked, because of
  the block. Talks, rump sessions, mailing lists other than the pqc-forum, and social-media threads are not
  covered by any of the searches; an informal tally (for example, a slide counting broken round-1 submissions
  by whether a known cryptanalyst was on the team) could exist there.
- Literature in Korean (KpqC) and Chinese (NGCC forums) was not searched.
- The software analogues were chosen from what the searches returned and what could be verified from abstracts;
  that literature is large and this is not a review of it.

## What this means for the wording of attempt 10

- "As far as I know nobody has measured it on a set of candidates" (`PREREG_10`, section 1) is supported by
  this search, with the limits above. It should be written as "we found no earlier measurement", and Schneier's
  1999 remark on the AES candidates should be cited next to the 1998 memo as the earliest informal count.
- The result must be presented alongside the project's own `has_prior_pq_designer` estimate (0.53, exploratory),
  since the two exposures overlap and that one was seen before attempt 10 was registered.
- BIBIFI is the precedent to cite for the design of the question (team covariates against "was the build
  broken" in a build-and-attack contest); it did not measure builders' attack experience.
