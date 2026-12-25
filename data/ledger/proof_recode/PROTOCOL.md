# Blind re-coding of the proof feature (2026-12-25)

Written before the re-coding was run, after attempt 5 of `notes/breakthrough-search/LOG.md` had passed its
pre-registered test. Purpose: the result of attempt 5 rests on `has_security_proof` in `scheme_features.csv`,
which one AI pass coded. An AI coder knows the history of the NIST candidates from its training, so it could have
coded the feature with the outcome in mind. This checks the feature against the submitted specifications.

Sample: 64 of the 200 candidates with a coded value, drawn at random within process
(`numpy.random.default_rng(20261231)`: 22 NIST PQC 2017, 13 additional signatures, 5 KpqC, 24 NGCC); `sample.csv`.

Coder: a fresh AI pass that is given the candidate names and the definition only. It is told not to open the
ledger, the feature file, any attack source, or any text about what happened to a candidate after submission,
and to code from the specification as submitted.

Definition (the feature file's own): `yes` = the specification states a reduction or theorem from the scheme's
security (the security notion it claims) to its stated hardness assumption; `partial` = only a component is
proved, or the argument is heuristic, or the scheme rests on a new assumption of its own with no reduction to a
standard one; `no` = no security proof or reduction is given. Whether the proof is correct, or was later found
flawed, is not to be judged.

Reported: raw agreement and Cohen's kappa for yes against partial-or-no; the disagreements listed; whether
disagreement is related to having a core event (differential misclassification); and the hazard ratio of
attempt 5 recomputed with the re-coded value substituted where the two differ. Nothing in the main analysis is
changed on the strength of this check; if it shows the feature to be unreliable (kappa below 0.6) or differential,
attempt 5 is logged as not established.
