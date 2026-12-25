# Codebook: fate of the largest parameter set in a strong break

Restates the rules of `notes/breakthrough-search/PREREG_04_top_parameter_set.md`, which was committed before any
coding. Unit: one candidate in `coding_sheet.json` (92 KEM and signature candidates with a strong first event
inside their observation window). The sheet lists the candidate's strong rows inside that window, with the
ledger's source and note for each, and for NGCC tracker rows the tracker's own title, affected sets and
exploitation text.

Question per candidate: **when this candidate was strongly broken, would a deployer who had chosen its
highest-security parameter set still have had 128 bits of classical security?** Take all the candidate's strong
rows in the sheet together.

Record these fields.

**`levels`**
- `multi`: the submission offered parameter sets at more than one claimed security level at the time of the
  attack (for example 128 / 192 / 256 bits, NIST categories 1 / 3 / 5, or two levels only).
- `single`: one claimed level only (several sets at the same level, such as fast and small variants, are still
  `single`).
- `unknown`.

**`top`**: the fate of the highest-security parameter set.
- `falls` if any of these holds:
  (a) a source gives the attack's cost against that set, or against all sets, and it is below 2^128 classical
      operations;
  (b) the attack was run on that set (key, plaintext or forgery obtained);
  (c) the attack's cost does not depend on the parameter sizes, so no parameter set of the submission resists
      it: polynomial time in the parameters, a verification or protocol bypass, a trapdoor or key read off public
      data, a universal forgery, a break that the source says applies to every parameter set at practical cost.
- `survives` if a source states a post-attack cost of 2^128 or more for that set, or states that the attack does
  not apply to it (for example "the attack does not work for the level-5 parameters").
- `unknown` if the sources do not evaluate that set and the cost grows with the parameters in a way that does not
  settle it (for example a key recovery run at the smallest set, exponential in the dimension, with no estimate
  for the largest).

**`basis_kind`**
- `primary`: you opened the attack's own source in this pass (paper, abstract page, forum post, official comment,
  team response, status report by the process organiser, tracker report) and the code rests on words in it.
- `secondary`: the code rests only on the ledger's note or on a survey. Such a unit counts as `unknown` in the
  primary test, so say so plainly rather than stretching.

**`top_cost_bits`**: the post-attack cost the source gives for the highest set, as log2, or `unknown`.

**`conditional`**: `no`; `data` (needs a stated number of signatures, queries or sessions); `model` (holds only in
a stated cost model, or is an estimate the source calls heuristic or unverified); `spec-only` (the source says
the submitted implementation is unaffected); `both`.

**`basis`**: the words the code rests on, quoted (under 40 words), and where they were read (URL or file).

**`sources_opened`**: what you opened. **`could_not_open`**: what you could not.

Rules of thumb
- Use the source's own numbers. Do not extrapolate a cost to a set the source does not evaluate; that is
  `unknown`.
- "All parameter sets are broken" in an abstract, with a practical attack, is `falls` under (c) or (b).
- An attack below the claimed level of the top set but at or above 2^128 (say 2^190 against a 256-bit claim) is
  `survives`: the deployer keeps 128 bits.
- A statement that parameters "must be increased" at every level, with no cost for the top set, is `unknown`.
- When two strong rows disagree about the top set, the later or more complete analysis wins; say which.
- Write `unknown`, never a guess.
