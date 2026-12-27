# Addendum to the attack-record codebook: six symmetric competitions

The rules are those of `data/ledger/attack_record/CODEBOOK.md`, unchanged: read that file in full first. This
addendum only says where the designers of each candidate are listed. Units are in `units.csv` in this folder:
competition, candidate, the public release date `t0`, and a chunk label.

Designers = the people named as submitters or designers of the candidate's first-round submission. Sources:

- **AES 1998**: NIST's list of the fifteen first-round candidates and their submitters (NIST AES archive,
  "AES Round 1 Information"; the NIST Round 1 report, 1999, lists submitters).
- **eSTREAM 2005**: the eSTREAM project's page for each submitted stream cipher (ECRYPT eSTREAM, "phase 1"
  candidate list), or the submission paper's author list.
- **SHA-3 2008**: NIST's "SHA-3 Round 1 Candidates" page (submitters), or the SHA-3 Zoo entry for the
  candidate (designers).
- **CAESAR 2014**: the CAESAR submissions page (https://competitions.cr.yp.to/caesar-submissions.html), first
  round, which lists designers for each submission.
- **PHC 2014**: the Password Hashing Competition candidates page (https://www.password-hashing.net/), which
  lists the designers of each first-round candidate.
- **NIST lightweight 2019**: NIST's "Round 1 Candidates" page of the Lightweight Cryptography project
  (submitters), or the title page of the specification.

If these name nobody, use the title page of the first specification. Companies or groups named without people
count as zero people; if nobody is named anywhere, code `unobtainable`.

Notes specific to these competitions:
- Attacks on hash functions, block ciphers, stream ciphers, MACs and authenticated-encryption schemes all
  count, under the codebook's five conditions. Reduced-round attacks count with confidence not above medium
  (the codebook's rule). Attacks on a mode's or protocol's use of a primitive count if a named scheme is
  attacked; attacks on TLS or other deployed protocols do not.
- "Before `t0`": the candidate's public release date in `units.csv`. An attack published during the
  competition, after `t0`, does not count, whoever it is on.
- Do not look up what happened to any candidate in your chunk or to its designers' other candidates in any of
  these competitions.

Output: the same twelve fields as in the codebook, with `scheme_id` replaced by `unit_id` (copy it exactly
from `units.csv`).
