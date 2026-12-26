# Codebook: was the technique of a candidate's first severe result already published when the candidate was released?

Written with `notes/breakthrough-search/PREREG_09_known_technique.md`, before any coding. Units are in
`units.csv`: one line per severe result dated on a candidate's first-severe-event day (132 candidates, 145 lines),
with the candidate's public release date, the result's date, class, authors, source and the ledger's note.

For each line, read the source (the attack paper's abstract and introduction, the forum message, the official
comment, or the tracker finding) and the ledger note, and code `technique_status`. The question is always the
same: **could a reviewer equipped only with the literature that existed on the candidate's public release date
have produced this result by applying it?**

- **`known-applied`**: the result is obtained by applying an attack technique or attack family that was already
  published before the release date against schemes or problems of the same kind, with at most scheme-specific
  instantiation: putting the candidate's parameters into a known estimator or algorithm, or observing that the
  candidate has the structure a known attack needs. Typical evidence: the source cites the earlier attack as its
  method, or calls its result an application or adaptation of it, or the method is a standard one for the class
  (information-set decoding, lattice reduction and its estimators, MinRank and Kipnis-Shamir style attacks,
  Gröbner bases on a structure already known to be weak, reaction and decryption-failure attacks, key-mismatch
  attacks, known multi-target and birthday bounds).
- **`known-pitfall`**: the result exploits an omission or design error of a kind that was documented before the
  release date as an error for this class of schemes: a missing check or validation; a transform or proof step
  known to be required (re-encryption in a Fujisaki-Okamoto transform, domain separation, binding the message or
  the public key); a seed, salt, digest, challenge space or key space too small for the claimed level against a
  generic bound; reuse of a nonce or of randomness; the known leakage of signatures produced without rejection
  sampling.
- **`new`**: the result needs an attack idea, a structural observation or an algorithmic improvement that was
  not in the literature before the release date: the source presents the technique itself as new (a new attack,
  a new modelling, a new distinguisher), or it improves the state of the art for the underlying problem, or it
  relies on work published after the release.
- **`unclear`**: the source could not be opened and the note does not settle it, or the evidence is balanced.

Rules.
1. Judge from the source's own account first: what it says its method is and what it cites for it. Use your own
   knowledge of the literature only to date the prior work or to recognise a standard method the source does not
   bother to cite.
2. A scheme-specific observation that is needed to apply a known attack (for example, noticing that the public
   key hides a structure of a known-weak type) keeps the code `known-applied` when the source treats recognising
   it as routine. If recognising the structure is the source's contribution, code `new`.
3. The date that matters is the candidate's public release (`public_release`), not the date of the result. Prior
   work must be dated before it. For a result that reuses an attack first published against another candidate of
   the same process after release, code `new` (the technique was not available at release), and say so.
4. Do not judge how hard the result was to find, how severe it is, or whether the designers should have known.
5. **When in doubt between known and new, choose `new`.**

Fields (CSV): `scheme_id, ledger_row, technique_status, prior_work` (the earlier attack or documented pitfall,
with author and year, or `none`), `evidence` (the words the code rests on, under 40 words, and where they were
read), `source_opened` (yes / partly / no), `confidence` (high / medium / low), `note`.
One line per line of `units.csv`, in its order.

Sources. IACR ePrint PDFs may refuse automated readers: do not work around a bot check; use the abstract page,
another copy, the forum thread or the official comment file. For NGCC lines the source is the ngcc.dev tracker;
the tracker's finding text and the report it links are the account to code from.
