# Prior-art search for attempt 9 (share of first severe results obtained with techniques known at release)

Run 2026-12-27, after the pre-registered test passed and before the adversarial review reported. Five web
searches (standard mode); result pages read as returned; nothing opened beyond them except where noted. Tags:
**[S]** search result summary only; **[N]** already read for an earlier note of this project.

## Verdict
**No earlier report found** of a count, for any defined population of competition candidates, of how many breaks
used techniques or pitfalls already published when the candidate was submitted, nor of a classification of
breaks as new against known with a denominator. What exists is qualitative, or covers a handful of cases.

## Closest items
1. Xiong and Wang, "Cryptanalysis of the ICCS NGCC Round-1 Public-Key Candidates", ePrint 2026/2232 **[N,
   abstract]**: says its design flaws each repeat a pitfall already known from the NIST process, for the
   candidates that paper breaks (sixteen). A statement about one team's findings in one process; no count over
   all candidates, no human-era comparison, no rule for "known".
2. Saarinen and Ding, NGCC round-1 report, ePrint 2026/3132 **[N, keyword search of the full text]**: a section
   on recurring vulnerability classes (the same error in several candidates). Recurrence inside NGCC, not
   whether the technique predated release; no share.
3. Bernstein, "Quantifying risks in cryptographic selection processes", ePrint 2023/1838, and "Cryptographic
   competitions", J. Cryptology 2024 **[N]**: failure rates by selection stage and by months since proposal; no
   classification of how the failures were obtained.
4. Schwabe, "Some lessons learned from NIST PQC" (slides, 2022 and 2025) **[N]**: a taxonomy of how proofs
   failed; no counts.
5. CryptanalysisBench, arXiv 2607.18538 **[N, Sections 4.1 and 5.2 read by fetch agents]**: for the 49 tasks with
   a known practical break it separates, by auditing agent traces, recall of the published attack from
   source-level rediscovery. That is a statement about how AI agents re-find breaks that are already published,
   not about whether the original break needed a new technique.
6. A white-box cryptography contest analysis (CHES 2017 CTF) **[S]**: all 94 challenge programs broken, most
   within hours by automated attacks. A different kind of object (obfuscated implementations), but the nearest
   thing found to "most early breaks need nothing new" with a denominator.
7. NIST IR 8528 (first round of the additional signatures) and NIST's round reports **[N for 8240, 8309, 8413,
   8528]**: lists of attacks per candidate; no classification by novelty of technique.

## Searches
1. fraction of NIST post-quantum round 1 submissions broken by "known attacks" OR "well-known attack" already
   published before submission analysis of how candidates were broken lessons learned
2. "lessons learned" NIST PQC broken candidates "known pitfalls" OR "repeat" OR "rediscovered" attacks submissions
   could have been avoided checklist cryptographic competition preventable breaks study
3. NGCC 2026 candidates flaws "known from the NIST" OR "repeat a pitfall" OR "same mistakes as" NIST PQC share of
   findings reuse known attack techniques Xiong Wang cryptanalysis round-1 public-key candidates
4. post-quantum signature candidates broken "known attack" OR "existing attack" share how many round 1 additional
   signatures breaks used previously published techniques survey cryptanalysis overview 2024
5. "cryptographic competitions" breaks "could have been found" OR "preventable" OR "known techniques" proportion
   of broken submissions analysis why candidates broken quickly empirical classification attacks novel versus known

## Limits
One session of searching through a general web search; no direct search of the pqc-forum archive, Google
Scholar's cited-by lists, or conference rump-session talks, where an informal tally could exist. Folklore that
"most broken submissions fell to known attacks" is likely common among cryptanalysts; what was not found is a
measurement.
