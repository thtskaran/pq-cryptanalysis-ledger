# PQ Cryptanalysis Ledger: schema v1

Two CSV tables. One row per scheme in `*_schemes.csv`; one row per *security-relevant event* in `*_attacks.csv`. Use `unknown` where a value is not known; never guess. Dates are ISO `YYYY-MM-DD` (first public date: ePrint posting date, arXiv v1, pqc-forum post, or NIST announcement, whichever is earliest). Quote IDs as `eprint:2022/975`, `arxiv:2306.11641`, `pqc-forum:<url>`, `nist:IR8413`.

## schemes.csv
| column | values |
|---|---|
| scheme_id | slug, e.g. `nist1-kyber`, `addsig-hawk`, `kpqc-smaug`, `ngcc-xxx` |
| name | as submitted |
| competition | `NIST-PQC` / `NIST-ADDSIG` / `KpqC` / `NGCC` |
| type | `KEM` (incl. PKE) / `SIG` |
| family | `lattice` / `code` / `multivariate` / `isogeny` / `hash` / `symmetric` (MPC-in-the-head, ZK) / `braid` / `other` |
| structure | for lattice: `module`, `ring`, `ntru`, `unstructured`; for code: `goppa`, `qc-mdpc`, `qc-ldpc`, `rank`, `rs-like`, `other`; for multivariate: `uov`, `hfe`, `rainbow`, `other`; for isogeny: `sidh`, `csidh`, `other`; else `na` |
| assumption | short text, e.g. `Module-LWE`, `NTRU + Module-SIS`, `syndrome decoding (QC-MDPC)`, `UOV`, `SIDH` |
| submission_date | ISO; the round-1 deadline if nothing better (NIST-PQC 2017-11-30; NIST-ADDSIG 2023-06-01; KpqC 2022-10-31; NGCC: fill in) |
| max_round | highest round reached: `1`,`2`,`3`,`4`,`final` |
| final_status | `standardized` / `selected` (NIST chose; FIPS pending) / `alternate` / `eliminated` / `withdrawn` / `merged` / `active` (still in process) |
| status_date | date of final decision or withdrawal |
| claimed_category | NIST category of the *lowest* parameter set at submission, 1–5, or `unknown` |
| notes | free text |

## attacks.csv
| column | values |
|---|---|
| scheme_id | as above |
| event_date | ISO |
| source | `eprint:...` / `arxiv:...` / `pqc-forum:<url>` / `nist:...` / URL |
| authors | comma separated |
| event_class | `break-practical` (key/plaintext recovered on real hardware, any proposed param set) / `break-theoretical` (attack below claimed security, not run) / `estimate-drop` (new analysis lowers bits; scheme not below its category) / `category-drop` (lowered below the claimed NIST category) / `structural-flaw` (proof error, design flaw with unclear concrete cost) / `side-channel` / `implementation` / `claim-refuted` (an attack later shown wrong; put the refutation here with negative polarity) |
| scope | `all-params` / `some-params` / `one-param` / `variant` (only a variant or an earlier version) |
| sec_before_bits | claimed bits (classical) for the affected set, or `unknown` |
| sec_after_bits | after the attack, or `unknown` |
| practical | `yes` (demonstrated) / `no` |
| model | `classical` / `quantum` |
| discoverer | `human` / `ml-assisted` / `llm-assisted` |
| outcome | `withdrawn` / `params-tweaked` / `nist-eliminated` / `no-change` / `fixed` / `unknown` |
| days_after_submission | integer, computed later; leave blank |
| notes | one line: what the attack is |

Rules:
- Every scheme must appear in schemes.csv even if it has no attack rows. "No attack" is data.
- If a scheme was eliminated for *performance* reasons rather than security, say so in `notes` and add no attack row.
- A refuted attack gets TWO rows: the original attack and the refutation (`claim-refuted`).
- When in doubt about the class, pick the weaker class and explain in notes.
