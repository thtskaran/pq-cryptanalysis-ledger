# Recall audit of the PQ Cryptanalysis Ledger (2026-12-25)

Written before any search was run.

## Question
Of the candidates the ledger records as having **no severe event** up to the cut-off (2026-12-07), how many in fact
had one? v2.1 measured precision (rows that exist are right) but not recall.

## Population and sample
Population: KEM and signature candidates with no first severe event in the main analysis (`survival.build_table`,
all-severe definition): NIST PQC 2017, NIST additional signatures 2023, KpqC 2022, NGCC 2026.
Sample: simple random sample without replacement within each process, `numpy.random.default_rng(20261225)`, sizes
12 / 10 / 5 (all) / 12. The drawn sample is `sample.json`.

## What counts as a miss
A public result dated on or before 2026-12-07 that the ledger's own rules (`data/ledger/SCHEMA.md`) class as severe
and that is not in the ledger as a severe row for that scheme:
- `break-practical`: key, plaintext or forgery recovered for a proposed parameter set;
- `break-theoretical`: an attack below the claimed security level, not run;
- `category-drop`: a proposed parameter set shown to fall below its claimed category;
and with scope other than a non-submitted variant or a superseded earlier version. Side channels, implementation
bugs, proof gaps without a concrete cost, estimate changes that stay within the claimed category, and attacks on a
merged successor (a separate unit in the ledger) are not misses. A result the ledger holds under a weaker class
that should be severe under these rules is reported separately as an *under-classification*, and counted as a miss.

## Procedure
1. One searcher per process (an AI agent with web search) receives the sampled schemes with the rows the ledger
   already holds and is asked to find any miss, with a primary source (ePrint / arXiv / forum post / official
   report), its date and a proposed class. Searchers are told to report "nothing found" when that is the case and
   to list what they searched.
2. Every reported miss is then checked against its primary source by a second pass (the session that wrote this
   protocol) before it is counted. A claim whose source cannot be read, or that does not meet the definition, is
   recorded as rejected with the reason.
3. Reported per process: sampled, confirmed misses, miss rate with an exact (Clopper-Pearson) 95% interval; and
   the effect of the confirmed misses on the one-year and 78-day figures if applied to the whole ledger is NOT
   extrapolated: confirmed misses are added to the ledger as corrections, and the miss rate is reported as the
   estimate of what remains.

## Limits, stated in advance
Both passes are AI-assisted, like the ledger. A searcher that shares the ledger builder's blind spots will share its
misses. The audit can show the ledger is incomplete; it cannot show it is complete. NGCC events exist mostly on
one tracker, so recall there is recall against the other NGCC sources (MechCrypto, the Xiong-Wang artifact, ePrint).
