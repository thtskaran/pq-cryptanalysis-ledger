# Codebook: what security statement does a submission's specification make?

For each candidate in `units.csv`, read the specification as submitted to its competition (the main specification
document and anything it explicitly incorporates as its security proof). Code two things. Do not judge whether a
proof is correct, complete or tight, and do not use anything you know about what later happened to the scheme.

## `theorem`
Does the specification contain a **formal statement** that the **full scheme** achieves the **security notion it
claims** (for a KEM or PKE: IND-CCA, or IND-CPA if that is all it claims; for a signature: EUF-CMA or SUF-CMA; for
a key exchange: its stated AKE notion)?

A formal statement is a Theorem, Proposition, Lemma, Corollary or Claim, or a sentence that asserts the security
notion under named assumptions and presents it as proved (for example "X is IND-CCA2 secure in the random oracle
model if problem Y is hard", followed by a proof, a proof sketch, or a citation to where it is proved).

- **`full`**: such a statement exists for the full scheme. This includes:
  - a theorem proved in the body or in an appendix, or only sketched;
  - a theorem whose proof is by citation: the specification states the full-scheme security and refers to a
    named generic result (a Fujisaki-Okamoto variant, Fiat-Shamir, hash-and-sign, a published proof of the same
    construction) applied to properties it states for the components;
  - a theorem that carries side conditions (a decryption-failure bound, a heuristic the proof assumes, an
    idealised model such as the random oracle or generic group model).
- **`component`**: there is security reasoning in reduction style, but no formal statement for the full scheme
  and its claimed notion. This includes:
  - theorems only for building blocks (one-wayness or IND-CPA of an underlying PKE when the scheme claims
    IND-CCA; soundness or zero-knowledge of an identification scheme; properties of a hash, commitment or
    trapdoor function) with the step to the full scheme not stated as a theorem or explicit proved claim;
  - an informal argument that the full-scheme proof "follows", "is the same as" or "can be done as in" another
    scheme, without stating the result;
  - a statement explicitly labelled as a conjecture or as heuristic security of the full scheme.
- **`none`**: no reduction-style statement at all. The security section only discusses known attacks, parameter
  estimates or design rationale.

Decision order: look for a full-scheme statement first (search the document for theorem, proposition, lemma,
corollary, claim, "is secure", IND-CCA, IND-CPA, EUF-CMA, SUF-CMA, unforgeab, reduction, and the equivalents in
the document's language; NGCC specifications may be in Chinese: 定理, 引理, 命题, 推论, 安全性证明, 归约). If one
exists for the full scheme and the claimed notion, code `full` and stop. Otherwise decide between `component`
and `none`. When a statement covers a non-optimised or simplified version and the specification says in words
that it carries over to the submitted scheme, code `full`; if it says nothing about carrying over, `component`.

## `assumption`
For `full` and `component`: the hardness assumption(s) the statement rests on.
- **`standard`**: every computational assumption it needs is a problem that was named and studied in published
  work before this submission, and the specification cites or names it as such (LWE, Ring-LWE, Module-LWE,
  NTRU, SIS, syndrome decoding, rank syndrome decoding, MQ, UOV, isogeny problems from earlier papers, one-wayness
  of a standard primitive such as AES or SHA-3, and structured variants that already had literature).
- **`own`**: at least one assumption it needs is introduced by this submission (the specification defines it as
  new, or gives no earlier reference for it), or is the one-wayness, pseudorandomness or indistinguishability of
  an object designed in this submission (a new cipher, a new trapdoor, a new distribution of keys).
- **`na`** for `theorem = none`.

## Fields (CSV)
`scheme_id, theorem, assumption, where` (document, section and page of the deciding statement, or of the security
section if there is none), `quote` (the statement, or the sentence that decides the code, under 40 words; for
`none`, what the security section contains instead), `document_url, confidence` (high / medium / low), `note`.
If the specification cannot be obtained, write `unobtainable` in `theorem` and say what you tried.
