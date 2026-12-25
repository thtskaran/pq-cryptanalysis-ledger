# Codebook: post-attack cost of NGCC severe findings (v2.2)

Unit: one severe tracker finding (`coding_sheet.csv`, one row each; classes break-practical, break-theoretical,
category-drop). Source text: the tracker's own `title`, `affected` and `exploitation` fields, as in the snapshot of
2026-12-24. Nothing else is consulted.

Record three fields per finding.

**`sec_after_bits`**: the lowest attack cost the record states for a submitted parameter set, as log2 of the work
(operations, bit operations, gates, trials, hash or cipher evaluations, key trials), rounded to one decimal.
- Use the number as written: "2^118.4" -> 118.4; "caps ... at 256 bits" -> 256; "about 2^(lambda/2)" with levels
  128/256/512 -> 64 (the lowest level's value).
- If the record gives a formula in the security level (2^(lambda-1), 2^(lambda/2)), evaluate it at the LOWEST
  affected level named in `affected` or `title`.
- If several parameter sets are affected, take the smallest cost among them.
- If two cost models or refinements are given for the same set, take the lowest one that the record presents as
  its result (a "reported refinement" counts; a figure the record itself calls unvalidated, or quotes only to
  reject, does not).
- A run that was actually executed in seconds, minutes or hours, or described as "trivial", "polynomial time",
  "one signature", "from the public key alone at the cost of one signature" with NO work figure: write `unknown`.
  (Such findings are normally break-practical and count as strong through that class.)
- Do NOT use numbers that are not work: numbers of signatures, queries, sessions, messages or samples needed
  (2^64 signatures), memory, success probabilities, key or seed sizes in bits unless the record says security is
  capped AT that size ("has at most 256 bits of support" -> 256), byte counts, dimensions.
- If the only figure is a cost that depends on a data requirement the record states (e.g. "with 2^64 stored
  signatures, about 2^66.5 trials"), record the work figure (66.5) and set `conditional` to `data`.
- No usable figure: `unknown`.

**`sec_before_bits`**: the claimed classical security level, in bits, of the parameter set whose cost was recorded
(from the set's name or the record: "-128" -> 128; "below its 384-bit level" -> 384). `unknown` if the record does
not let you tell.

**`conditional`**: `no`; `data` (needs a stated number of signatures/sessions/queries); `model` (holds only in a
stated cost model or under an estimate the record calls conditional, heuristic or unvalidated); `spec-only` (the
record says the submitted implementation is unaffected and only a verifier/implementation written from the
specification is); `both` if more than one applies.

Write `unknown`, never a guess. One line of `basis` quoting the words the number came from.
