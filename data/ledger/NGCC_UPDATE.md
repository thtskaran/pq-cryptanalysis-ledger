# NGCC tracker update (v2.2)

Snapshot of https://ngcc.dev/reports/ taken 2026-12-25 (site footer: updated 2026-12-24 09:17 UTC): **963 finding records** in 119 reports (956 active, 7 withdrawn). E-mail addresses in credit lines are not copied.

## Check against the rows v2.1 already holds

- 569 of the 569 tracker rows in `ngcc_attacks.csv` are still on the tracker (0 are not); 0 have a different date.
- The classification rule as re-implemented here reproduces the v2.1 `event_class` of 566 of 569 (Critical, Confirmed design findings are checked only for being one of the three severe classes).
- The tracker has since changed the severity of 24 of them: kem-01-5 High→Low, sign-01-10 High→Medium, sign-02-6 High→Medium, kem-06-7 High→Medium, kem-07-5 High→Medium, kem-10-1 High→Low, kem-10-7 High→Medium, kem-11-3 High→Low, sign-06-8 High→Medium, sign-07-6 Medium→Critical, kem-13-5 Medium→Low, kem-20-3 High→Medium, kem-23-5 High→Medium, kem-24-1 Medium→High, sign-16-3 High→Medium, sign-16-4 High→Medium, sign-16-5 High→Low, sign-17-3 High→Medium, kem-34-7 High→Medium, kem-36-10 High→Medium, sign-31-8 High→Medium, kem-39-8 High→Medium, kem-40-6 High→Medium, kem-41-2 High→Medium. All are implementation- or side-channel-layer rows, which no survival analysis counts; the v2.1 rows are left as they were.

## New findings

394 findings are on the tracker and not in v2.1; none is dated before TR2's cut-off (earliest 2026-11-22).

- **190 dated 2026-11-22 to 2026-12-07**, inside the window v2.1 analysed: added to the ledger as `ngcc_update_attacks.csv` (implementation 149, structural-flaw 27, side-channel 6, break-theoretical 3, category-drop 3, break-practical 1, estimate-drop 1).
- **204 dated after 2026-12-07** (to 2026-12-24): classified and kept in `ngcc_tracker_after_cutoff.csv`, not merged, because the other three cohorts have not been re-searched past 2026-12-07 (implementation 119, structural-flaw 44, side-channel 23, category-drop 9, break-theoretical 4, claim-refuted 2, estimate-drop 2, break-practical 1).

## New severe rows, and how each was classified

| finding | date | scheme | status | class | merged | basis |
|---|---|---|---|---|---|---|
| kem-03-6 | 2026-11-23 | ngcc-bag-loong | Confirmed | category-drop | yes | maximal-minors cost from the specification's own formula falls below all four targets; no attack run |
| kem-04-3 | 2026-11-23 | ngcc-bag-piglet | Confirmed | category-drop | yes | maximal-minors key recovery estimated at 2^118.4 against the 128-bit target; no attack run |
| kem-06-8 | 2026-11-23 | ngcc-bra | Confirmed | category-drop | yes | maximal-minors key recovery estimated below the BRA targets in the specification's cost model; no attack run |
| hash-21-6 | 2026-12-03 | ngcc-neulaser | Confirmed | break-practical | yes | second preimages in 2^17 work, run in about 50 ms per word |
| kem-41-6 | 2026-12-03 | ngcc-zen | Lead | break-theoretical | yes | rule: Critical design finding with status Lead |
| sign-03-5 | 2026-12-03 | ngcc-cedrus-plus-c | Confirmed | break-theoretical | yes | the specified verifier omits two checks (the submitted verifier is unaffected); same wording class as the v2.1 row 'The specified OTS verifier omits its encoding checks' |
| kem-11-6 | 2026-12-03 | ngcc-compass-kem | Lead | break-theoretical | yes | rule: Critical design finding with status Lead |
| sign-24-8 | 2026-12-11 | ngcc-sigurd | Confirmed | category-drop | no | key-free forgery costs 2^253.4 / 2^509.4, below the 256- and 512-bit targets |
| sign-05-9 | 2026-12-11 | ngcc-chinith | Confirmed | category-drop | no | key-free forgery at 2^(lambda - log2 d) hash calls, below target; not run at full size |
| sign-12-8 | 2026-12-11 | ngcc-galas | Confirmed | category-drop | no | two fixed key bits leave exhaustive search at 2^(lambda-2) |
| sign-12-9 | 2026-12-11 | ngcc-galas | Confirmed | category-drop | no | key-free forgery at 2^(lambda-1.58) hash calls, below target; full-size search not run |
| sign-13-9 | 2026-12-11 | ngcc-greatwall | Confirmed | category-drop | no | key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run |
| sign-14-9 | 2026-12-11 | ngcc-lynxer | Confirmed | category-drop | no | key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run |
| sign-14-10 | 2026-12-11 | ngcc-lynxer | Confirmed | break-practical | no | fresh-message forgery from the public key for 61% of keys; 100 of 100 accepted by the reference verifier |
| sign-21-9 | 2026-12-11 | ngcc-resolved-alpha | Confirmed | category-drop | no | key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run |
| sign-24-9 | 2026-12-11 | ngcc-sigurd | Confirmed | break-theoretical | no | a few signatures reveal the witness when the encoder is the specified single code, not the submitted one; same wording class as the v2.1 row 'One signature reveals the complete signing witness' |
| kex-03-19 | 2026-12-12 | ngcc-cretake | Probable | break-theoretical | no | rule: Critical design finding with status Probable |
| kex-03-20 | 2026-12-12 | ngcc-cretake | Lead | break-theoretical | no | rule: Critical design finding with status Lead |
| kex-05-14 | 2026-12-12 | ngcc-loom | Probable | break-theoretical | no | rule: Critical design finding with status Probable |
| kex-09-11 | 2026-12-12 | ngcc-triq-kex | Confirmed | category-drop | no | same-key multi-instance decoding puts all four sets below target (conditional estimates) |
| sign-19-13 | 2026-12-12 | ngcc-phoenix | Confirmed | category-drop | no | a verifier written from Algorithm 19 accepts forgeries below the level; the submitted verifiers do not |

Costs: the tracker's "Exploitation" line now states a cost for many findings; it is quoted in each new row's note. `sec_after_bits` is left `unknown`, as for every v2.1 tracker row, so the strong definition treats old and new rows alike.

Technique and attacker-group codes for the 7 merged severe rows are in `ngcc_update_techniques.csv` (one coder, no second pass); `ledger_merge.py` appends them to `attack_techniques.csv` with their row positions.

