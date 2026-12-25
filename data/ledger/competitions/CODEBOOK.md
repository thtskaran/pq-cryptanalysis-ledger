# Codebook: first severe result against first-round candidates of three earlier open competitions

Restates `notes/breakthrough-search/PREREG_06_outside_baseline.md`, committed before any coding. One row per
candidate in `units.csv`. Follow the organiser's first-round list: if it treats two names in `units.csv` as one
submission, or lists a submission that is missing, code what the organiser lists and say so in `note`.

Competitions, time origin (`t0`) and where the record is:
- **SHA-3 2008.** `t0` = the date NIST announced and posted the 51 accepted first-round candidates (December
  2008; confirm the day on NIST's page or announcement and record it). Sources: NIST's first-round page, archived
  (https://web.archive.org/web/2012/http://csrc.nist.gov/groups/ST/hash/sha-3/Round1/submissions_rnd1.html), with
  an official-comments file per candidate (`documents/<Name>_Comments.pdf`, dated e-mails); the SHA-3 Zoo, archived
  (https://web.archive.org/web/2016/http://ehash.iaik.tugraz.at/wiki/The_SHA-3_Zoo, one page per candidate with
  the cryptanalysis papers); NIST IR 7620 (status report on the first round); the attack papers themselves
  (ePrint, authors' pages). Candidates not selected for round 2 leave observation on the day NIST announced round
  2 (July 2009; confirm).
- **CAESAR 2014.** `t0` = the first-round submission deadline, 15 March 2014 (confirm on
  https://competitions.cr.yp.to/caesar.html), when submissions were posted. Sources:
  https://competitions.cr.yp.to/caesar-submissions.html (the list, with withdrawals and analysis links); the
  crypto-competitions mailing list (https://groups.google.com/g/crypto-competitions); ePrint; AEZoo if reachable.
  A candidate leaves observation when withdrawn or when the second-round list was announced without it.
- **NIST lightweight 2019.** `t0` = the date NIST announced the 56 round-1 candidates (April 2019; confirm).
  Sources: https://csrc.nist.gov/projects/lightweight-cryptography/round-1-candidates (official-comment PDF per
  candidate), NIST IR 8268, the lwc-forum, ePrint. Candidates not selected for round 2 leave on the day of that
  announcement (August 2019; confirm).
web.archive.org sometimes answers 503; wait and try again, or try another snapshot year in the URL. IACR ePrint
may block automated readers: do not work around a bot check; use the abstract page, the organiser's comment file,
or another copy, and say what you could not open.

## What is severe
A public attack that meets all of these:
1. it is against a **primary security goal that the submission claims**: for a hash function, collision,
   preimage or second-preimage resistance; for a cipher or authenticated cipher, key recovery, state recovery,
   plaintext recovery, or forgery;
2. it applies to the **full primitive as submitted** (all rounds, the specified mode), for at least one proposed
   parameter set or digest size;
3. it is in the **security model the submission claims** (single key and nonce-respecting, unless the submission
   claims more);
4. its stated cost (time, with data and memory inside the limits the submission allows) is **below the claimed
   security level**, or it was actually run.
`break-practical` if an example or a run is reported (colliding messages, a recovered key, a forged tag);
`break-theoretical` otherwise.

## What is not severe (record the first of these under `first_weak_*`)
Reduced-round or modified versions; attacks on a component only (free-start, semi-free-start or pseudo
collisions and near-collisions on a compression function, unless the paper turns them into an attack on the
hash); distinguishers, including indifferentiability and zero-sum distinguishers; length-extension; attacks that
need nonce reuse, related keys or released unverified plaintext when the submission does not claim that
robustness; implementation and specification bugs fixed without a security loss; side channels; an attack that
its authors withdrew or that was refuted (say so).
When in doubt between severe and not, choose not severe and explain.

## Fields (CSV, one row per candidate)
`competition, candidate, t0, end_of_observation, severe_within_78d` (yes / no), `first_severe_date` (ISO date of
the earliest severe result inside observation, or `none`), `first_severe_class` (break-practical /
break-theoretical / none), `first_severe_authors, attacker_group` (surname of the first-named author plus the
year, e.g. `Khovratovich2008`), `first_severe_source` (URL), `basis` (the words the code rests on, under 40
words, and where they were read), `first_weak_date, first_weak_kind, first_weak_source` (or `none`),
`sources_opened, could_not_open, note`.

The date of a result is its first public date: the date of the forum or comment e-mail, the ePrint posting date,
or the date on the paper or web page, whichever is earliest and can be read in a source. If only a month is known
write the last day of that month and say so in `note`; if only a year, write `unknown` and explain.
`severe_within_78d` is yes when `first_severe_date` is at most 78 days after `t0` (a result dated before `t0`
counts, as day 0). A code that rests only on a secondary summary and not on a dated primary document must say
`secondary` at the start of `basis`.
