# Recall census: the 49 candidates the sample did not draw (2026-12-25)

Written before any census search was run, after the sample audit (`RESULTS.md`) was finished.

## Why
The sample audit found a severe result the ledger lacked for 4 of 39 "no severe event" candidates and left the
other no-event candidates unsearched. This census searches all of them, so that the ledger's no-event set has
been checked once in full rather than estimated. After the sample's corrections the main analysis has 84 KEM and
signature candidates with no severe event; 35 were in the sample, 49 were not: NIST PQC 2017 (24), NIST
additional signatures (7), NGCC (18). KpqC was sampled in full. The 49 are `census_unsampled.json`.

## Rules
The same as `PROTOCOL.md`: the same definition of a miss, the same exclusions, the same two passes (a searcher
with web search, then every reported miss read at its primary source before it is counted), the same cut-off
(2026-12-07). The categories `RESULTS.md` rejected stay rejected: cost-model-only shortfalls, results the authors
withdrew, attacks that evaluate only a merged successor, tracker findings filed under the implementation layer,
and the documented MATZOV coding choice.

## Reporting
Confirmed misses are added to the ledger as corrections. The census count is reported next to the sample's, not
pooled into the sample's interval: the sample rate (4 of 39) stays the pre-registered estimate, and the census
says how many of the remaining 49 had a miss. The two borderline cases of the sample audit (RYDE, Phoenix) are
decided in the same pass, by the rule the ledger already applies to comparable rows, and the decision is recorded.

## Limits
As before: both passes are AI-assisted. A census by the same kind of searcher finds what that searcher can find.
