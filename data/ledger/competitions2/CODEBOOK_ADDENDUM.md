# Addendum to the competitions codebook: three more human-era competitions

Written with `notes/breakthrough-search/PREREG_08_competition_range.md`, before any coding. Everything in
`data/ledger/competitions/CODEBOOK.md` applies unchanged (what is severe, what is not, the fields, the dating
rule, "when in doubt, not severe"). This file adds the three competitions, their time origins and sources.

The list in `units.csv` was written from memory. **First check it against the organiser's own first-round list**
and code what the organiser lists; say in `note` if a name is missing, extra, or two names are one submission.

- **AES 1998.** `t0` = the day NIST announced the fifteen first-round candidates at the First AES Candidate
  Conference (20 August 1998; confirm). Also record, in `note` of the first row, the submission deadline (15 June
  1998). Sources: NIST's AES archive (https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines/archived-crypto-projects/aes-development
  and archived copies of csrc.nist.gov/encryption/aes/ at web.archive.org), the Round 1 public comments, the
  papers of the Second AES Candidate Conference (March 1999), NIST's report on the development of AES (October
  2000), and the attack papers. Candidates not among the five finalists leave observation on the day the
  finalists were announced (9 August 1999; confirm).
- **eSTREAM 2005.** `t0` = the first day the organisers made the accepted submissions and their specifications
  public (confirm from the eSTREAM pages, https://www.ecrypt.eu.org/stream/ and archived copies; the call closed
  on 29 April 2005 and the candidates were presented at SKEW, 26 to 27 May 2005). If that day cannot be read in a
  source, use the call deadline and say so. Record both dates in `note` of the first row. Sources: the eSTREAM
  candidate pages (each lists the cryptanalysis papers with dates), the eSTREAM report series
  (https://www.ecrypt.eu.org/stream/papers.html and its archived copies), ePrint. A candidate leaves observation
  when it was withdrawn or archived, or on the day the phase 2 list was announced without it (early 2006;
  confirm).
- **PHC 2014 (Password Hashing Competition).** `t0` = the day the submissions were posted
  (https://www.password-hashing.net/; the submission deadline was 31 March 2014; confirm the posting day, and if
  it cannot be read use the deadline and say so). Sources: the PHC candidates page and wiki, the
  `discussions@password-hashing.net` mailing-list archive (dated messages), ePrint. A candidate leaves observation
  when withdrawn or on the day the finalists were announced without it (December 2014; confirm).
  For a password hashing scheme the primary security goals are the properties the submission states: one-wayness
  (recovering a password or preimage faster than the stated work), collision resistance where it is claimed, and
  any stated bound on the attacker's cost (for example that the function cannot be computed with less than a
  stated amount of memory). An attack is severe only if it breaks one of those for the full function at
  recommended parameters; trade-offs that stay inside what the submission allows, side channels, and
  implementation bugs are not.

The lesson of SHA-3 applies: a result dated between the submission deadline and `t0` counts as day 0, and must be
flagged with the words `before t0` at the start of `note`, so that the analysis can also start the clock at the
deadline.

Output files: `coder_a_<chunk>.csv` and `coder_b_<chunk>.csv` in this directory, with the fields of the main
codebook, one row per candidate, in the order of `units.csv`.
