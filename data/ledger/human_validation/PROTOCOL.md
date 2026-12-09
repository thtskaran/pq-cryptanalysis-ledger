# Human validation of the PQ Cryptanalysis Ledger

**Why this exists.** The ledger rows, the severity classes and the attack-technique codes were produced with an AI model, and the second-coder agreement reported in the paper (κ = 0.89 on severe/non-severe, κ = 0.91 on technique) is agreement between two AI passes. Errors made by two passes of similar models can be correlated. This packet lets one or two human cryptanalysts measure the ledger's accuracy independently. Results will be reported in the next version of the paper whatever they show.

**Sample.** `sample_60.csv`: 60 severe rows drawn at random (seed 2027), stratified by process: NIST PQC 2017 (20), KpqC (10), NIST additional signatures (10), NGCC (20).

**What to check, per row** (fill the blank columns; leave the original columns untouched):
1. `date_ok`: is `event_date` the first public disclosure of this result (forum post, ePrint, talk)? `y`, or the signed difference in days.
2. `class_ok`: is the class right? `break-practical` = key recovery or forgery demonstrated or clearly feasible; `break-theoretical` = an attack below the claimed security level that was not run; `category-drop` = the claimed NIST category no longer holds, by a margin. Give the right class if not.
3. `severe_ok`: would you call this a severe result against the scheme as submitted? (`y`/`n`)
4. `technique_ok`: is the technique code (vocabulary in `../TECHNIQUES.md`) the mechanism the attack exploits? Give the right code if not.
5. `assumption_or_design`: does the attack target the underlying hard problem or its algebraic structure (A), or a scheme-specific design mistake that leaves the hard problem intact (D)?
6. `discoverer_ok`: is the AI/human attribution right, as far as the source's credit line shows?
7. `missing_earlier_event`: do you know an earlier severe result against this scheme that the ledger lacks? Cite it.

**Recall check (optional, about 30 minutes).** For 10 schemes of your choice that you know well, list every severe result you remember, then compare with `../attacks.csv`. Report what is missing.

**Reporting.** Return the filled CSV. Agreement will be reported as raw agreement and Cohen's κ against the ledger for class, severity, technique and A/D level, with the reviewer's name only if they wish to be acknowledged.
