# scheme_features.csv: definitions, sources, coverage

One row per `scheme_id` in `schemes.csv` (246 rows). All features are meant to be knowable **at submission time**. Only these columns of `schemes.csv` were read while coding: scheme_id, name, competition, type, family, structure, assumption, submission_date, claimed_category. `attacks.csv`, `*_attacks.csv`, and the notes/status/event columns were not read. The `*_SOURCES.md` files were only grepped for URLs. Features were coded the same way whether or not a scheme is known to have been attacked. Reference/spec text was read only for submission-time content (spec PDFs as submitted; NGCC specs are the Round-1 packages, in some cases the author-revised spec that the Tongsuo mirror keeps, see caveats).

## Columns
- `n_authors`: number of named submitters/authors on the spec or cover sheet (NGCC: names in the ICCS notice of 2026-09-20).
- `n_institutions`: distinct author institutions (best effort; same university counted once; `unknown` for most NGCC).
- `has_industry_author`: yes if any author is employed by a company at submission (research institutes and government agencies count as no).
- `has_prior_pq_designer`: yes if an author had designed an earlier public PQ scheme (submission, ePrint construction, or predecessor of this scheme). Best effort, from author knowledge, not systematically verified.
- `country_lead`: ISO code of the lead (first/principal) institution.
- `assumption_ref_year`: year the *core hardness assumption as instantiated* first appeared. Table used: LWE 2005, Ring-LWE 2010, Module-LWE/LWR(LWR 2012) 2012, NTRU 1996, Goppa/generic syndrome decoding 1978, QC syndrome decoding 2005, QC-MDPC 2013, QC-LDPC McEliece 2007, rank syndrome / GPT 1991 (LRPC/ideal rank 2013), UOV/Oil-Vinegar 1999, HFE 1996, MQ 1988, Rainbow 2005, SIDH 2011, supersingular isogeny 2006, hash-based 1979, MPC-in-the-head 2007, regular syndrome decoding 2003, PKP 1989, MinRank 1999, LCE 1997, RSA 1977, LIP 2021, braid/E-mult 2005, MCE 2022, ATFE 2022, (U/U+V) code distinguishing 2018, restricted SDP 2020. Where the scheme introduces its own assumption the year is the submission year (or the year of the paper that introduced it).
- `assumption_age_years`: submission year minus `assumption_ref_year`. `na` for NGCC hash functions (no hardness assumption).
- `assumption_novel`: yes if the assumption **or a structured variant it depends on** was introduced by this submission or within 2 years before (e.g. Module-LWR in SABER, LIP in HAWK, MCE in MEDS, learning-with-quantization in MAMBA, new OWFs in Galas/GreatWall/Lynxer). Note the age column uses the *core* assumption year, novel uses the variant; the two can disagree by design (e.g. SABER age 5, novel yes). Judgment-based, medium reliability.
- `n_parameter_sets`: parameter sets in the main spec table (security levels x variants).
- `lowest_claimed_category`: from schemes.csv (NIST category of the lowest set; NGCC 128-bit = 1).
- `has_security_proof`: yes = spec states a reduction/theorem to the stated assumption; partial = only a component, heuristic DFR, or new/own assumption with no reduction to a standard one; no = none. `proof_model`: ROM / QROM / standard / none. NGCC values come from an automated-assisted read of each spec (Sonnet subagents, regex plus reading), so treat as medium.
- `spec_pages`: pages of the main submitted spec PDF (largest non-cover supporting document for NIST 2017; NIST web spec for 2023; kpqc.or.kr round-1 PDF; Tongsuo mirror of NICCS packages for NGCC).
- `has_reference_code`: yes if a reference implementation was part of the submission package (required by NIST; verified by unpacking for the NIST 2017 zips; presence of directory for NGCC; assumed from the call requirement for NIST 2023).
- `has_constant_time_impl_claim`: yes if the spec text mentions constant-time (or side-channel-resistant) implementation (regex `constant-time`, timing attack etc. for NIST/KpqC; read by hand-assisted extraction for NGCC). A mention in a limitation ("not constant-time") would also trigger yes in the regex for NIST/KpqC; accept some noise.
- `pk_bytes`, `sig_or_ct_bytes`: public key and ciphertext (KEM) or signature (SIG) bytes for the lowest parameter set. From memory of spec tables for NIST/KpqC (medium) and from spec text for NGCC. `unknown` where not found.
- `design_type`: KEM / SIG / HASH (NGCC hash candidates). `design_pattern`: one-line description.
- `cohort`, `submission_date`: from schemes.csv.
- `feature_confidence`: high = authors/affiliations/sizes checked in a primary document I opened (spec, cover sheet, ICCS notice); medium = partly checked or partly from memory; low = mostly estimated, from the few facts available, or document unreadable.

## Sources per competition
- **NIST 2017 (69)**: all 69 round-1 submission zips from csrc.nist.gov round-1-submissions (Supporting_Documentation PDFs; cover sheets for authors/affiliations).
- **NIST 2023 (41)**: 40 spec PDFs ("spec-web") from csrc.nist.gov/projects/pqc-dig-sig/round-1-additional-signatures. Mirath is a later MIRA+MiRitH merger without a round-1 spec (schemes.csv dates it 2023-06-01; its row is low confidence and is the union of the two teams).
- **KpqC (17)**: kpqc.or.kr round-1 PDFs (16 of 17; IPCC PDF is corrupt so only estimates) plus SMAUG-T round-2 document.
- **NGCC (119)**: ICCS candidate notice (84 public-key candidates with submitter lists; used for n_authors); Tongsuo-Project/NGCC-candidates mirror of NICCS round-1 spec PDFs (76 specs; Polar-KEM, VDOO, Tins and Rhyme's spec are missing or unreadable; the 7 KEX specs other than MAMBA-NIKE and NIIKE are absent); the 35 hash candidates have only ngcc.dev one-line labels, so all hardness/author features are unknown/na for them. NIST IR 8240/8528 were not needed beyond schemes.csv.
- Author/institution/prior-designer knowledge not stated in the documents comes from the coder's background knowledge and is the main source of error (see caveats).

## Coverage (% of rows with a value other than unknown/na)
| feature | NIST 2017 (n=69) | NIST 2023 (n=41) | KpqC (n=17) | NGCC (n=119) | ALL (n=246) | ALL excl. NGCC hash (n=211) |
|---|---|---|---|---|---|---|
| n_authors | 100% | 95% | 100% | 71% | 85% | 99% |
| n_institutions | 100% | 95% | 100% | 39% | 70% | 81% |
| has_industry_author | 100% | 95% | 100% | 71% | 85% | 99% |
| has_prior_pq_designer | 100% | 95% | 100% | 71% | 85% | 99% |
| country_lead | 99% | 95% | 100% | 71% | 85% | 99% |
| assumption_ref_year | 97% | 100% | 100% | 70% | 85% | 99% |
| assumption_age_years | 97% | 100% | 100% | 70% | 85% | 99% |
| assumption_novel | 100% | 100% | 100% | 71% | 86% | 100% |
| n_parameter_sets | 75% | 78% | 94% | 61% | 70% | 82% |
| lowest_claimed_category | 83% | 100% | 88% | 71% | 80% | 93% |
| has_security_proof | 100% | 100% | 100% | 61% | 81% | 95% |
| proof_model | 100% | 100% | 100% | 61% | 81% | 95% |
| spec_pages | 99% | 98% | 94% | 61% | 80% | 93% |
| has_reference_code | 100% | 100% | 100% | 64% | 83% | 96% |
| has_constant_time_impl_claim | 99% | 98% | 88% | 61% | 80% | 93% |
| pk_bytes | 32% | 37% | 29% | 58% | 45% | 53% |
| sig_or_ct_bytes | 30% | 29% | 24% | 56% | 42% | 49% |
| design_type | 100% | 100% | 100% | 100% | 100% | 100% |
| design_pattern | 100% | 100% | 100% | 100% | 100% | 100% |

Confidence mix: NIST-PQC: high 37, medium 27, low 5; NIST-ADDSIG: high 24, medium 9, low 8; KpqC: high 12, medium 3, low 2; NGCC: high 0, medium 26, low 93.

## Caveats (read before modelling)
1. `n_authors`, `n_institutions`, `has_industry_author`, `has_prior_pq_designer` are partly from memory for NIST 2017/2023 and weakly estimated for NGCC; use `feature_confidence` to filter. NGCC `has_industry_author`/`has_prior_pq_designer`/`n_institutions` are mostly `low`: affiliations are not in most NGCC specs. Many NGCC `no` values are defaults, not verified facts.
2. NGCC spec copies on the Tongsuo mirror can be later author revisions (the repository says later revisions take precedence for code; spec PDFs come from the Round-1 packages), so spec_pages/sizes may differ slightly from the exact submission-day text. The Round-1 submission_date in schemes.csv for NGCC is the deadline 2026-06-30.
3. NIST 2017 `pk_bytes`/`sig_or_ct_bytes` are filled only where recalled with good confidence (about a third); rest are unknown, not guessed.
4. Rainbow/LUOV-style `assumption_novel` and `has_prior_pq_designer` encode design judgments; they are not independent of the family column.
5. The user-specified reference years were respected (LWE 2005, RLWE 2010, MLWE 2012, NTRU 1996, McEliece 1978, QC-MDPC 2013, UOV 1999, HFE 1996, SIDH 2011, CSIDH 2018, hash 1979, MPCitH 2007, LIP 2021, MQ 1988, braid 2005 for E-multiplication rather than 2000).
6. Downloads are under scratchpad dl/features/ (not in the project): NIST zips, NGCC mirror, ICCS notice, KpqC PDFs. The tables used to build the CSV are the Python files in the scratchpad work directory (tables.py, build.py).
