# Codebook: does the design team have a prior attack record?

Written with `notes/breakthrough-search/PREREG_10_attack_record.md`, before any coding. Units are in
`units.csv`: one line per candidate (131), with its process, its public release date `t0` and a chunk label.

You are coding a fact about the people who designed each candidate, as it stood before `t0`. You are told
nothing about what later happened to any candidate. Do not look up attacks on, comments about, or the later
history of the candidate itself or of its designers' other candidates; if you already know, set it aside: the
code depends only on bibliographic records dated before `t0`.

## Step 1. Who the designers are
The people named as submitters or authors of the candidate's first submission. Sources, in order: the
organiser's list of first-round submissions (NIST 2017: "Round 1 Submissions" page; additional signatures:
"Round 1 Additional Signatures" page; KpqC: the round 1 list on kpqc.or.kr); if it names nobody, the title page
or cover sheet of the first specification. For a unit whose `t0` is later than its process's deadline (a merged
or late-entered scheme), use the first specification of that unit. Record `n_designers` (a count). Companies or
groups named without people count as zero people; if nobody is named anywhere, code `unobtainable`.

## Step 2. Does any designer have an attack record before t0
Look at each designer's list of publications (DBLP author page, IACR ePrint author listing, personal page).
Take care with common names: use co-authors, affiliation and subject to make sure the list is this person's.

`attack_record = yes` if at least one designer is an author of at least one work for which all of these hold:
1. **Public before `t0`.** A journal or proceedings paper, ePrint or arXiv report, thesis, or a written attack
   posted to a standardisation mailing list. If only the year is known and it equals the year of `t0`, find the
   date; if it cannot be found, the work does not count.
2. **Its main contribution is an attack.** The title or abstract presents a key recovery, message recovery,
   forgery, collision, distinguisher against the scheme's security claim, or a demonstration that published
   parameters fall short of their claimed security. A security analysis that concludes the scheme is safe, a
   survey, or an attack that is one section of a design paper does not count.
3. **Mathematical.** Not side-channel, fault, timing or implementation-specific.
4. **Against a named scheme or its published parameters.** Any kind of cryptographic scheme counts
   (encryption, signatures, key exchange, hash functions, ciphers, MACs, generators), post-quantum or not.
5. **Not their own.** No author of the attack is a designer of the attacked scheme (as far as the attack paper
   and the attacked scheme's authorship show).

`attack_record = no` if you have looked at every designer's publication list and found no such work.
`attack_record = unobtainable` if the designers cannot be identified or their publications cannot be found.

`problem_attack = yes` if, in addition or instead, a designer is an author before `t0` of a work whose main
contribution is a new or improved algorithm for a hard problem underlying a class of schemes (decoding,
lattice reduction, polynomial system solving, isogeny problems, factoring, discrete logarithms) with stated
complexity, but which names no scheme as broken. Otherwise `no`. Best effort.

You may stop looking for more works once one qualifying work is found for the unit. For a `no`, you may not
stop early.

## Output: one CSV line per unit
`scheme_id, n_designers, attack_record, evidence_id, evidence_title, evidence_year, attacked_scheme,
problem_attack, problem_evidence_id, checked, confidence, comment`

- `evidence_id`: DOI, ePrint number, arXiv number or DBLP key of the qualifying work (empty for a no).
- `checked`: how many of the designers' publication lists you actually looked at.
- `confidence`: high / medium / low.
- `comment`: at most 25 words; where the call was close, say why. **Do not write designers' names in this
  file**: say "designer 3" if you need to point at one. Keep your working list of names in your scratch
  directory, not in the repository.

## Close calls, decided now
- An attack on a scheme designed by a co-designer of the present candidate, but not by the attack's authors,
  counts.
- An attack paper whose author later joined the attacked scheme's team counts.
- Breaking a challenge instance or a toy version put out by the scheme's designers counts if the paper states
  it as an attack on the scheme's parameters; solving a generic challenge (lattice or factoring records) is
  `problem_attack`.
- Attacks on protocols built from schemes (TLS, messaging) do not count.
- A cryptanalysis paper that finds a weakness in a reduced-round or weakened variant only counts (it is an
  attack on a named scheme's published variant), with `confidence` not above medium.
