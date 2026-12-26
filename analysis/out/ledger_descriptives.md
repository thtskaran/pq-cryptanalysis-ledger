# Ledger descriptives (Section 3.3)

schemes: 250 (KEM/SIG 215, hash 35); event rows: 1299; AI-credited rows: 643

## Event rows by competition x class (all rows, incl. NGCC hash functions)

| competition   |   break-practical |   break-theoretical |   category-drop |   claim-refuted |   estimate-drop |   implementation |   side-channel |   structural-flaw |   All |
|:--------------|------------------:|--------------------:|----------------:|----------------:|----------------:|-----------------:|---------------:|------------------:|------:|
| KpqC          |                10 |                   4 |               9 |               0 |               8 |                2 |              3 |                 3 |    39 |
| NGCC          |                38 |                  63 |              40 |               5 |               6 |              466 |             65 |               166 |   849 |
| NIST-ADDSIG   |                21 |                  14 |              29 |               3 |              16 |                7 |             11 |                11 |   112 |
| NIST-PQC      |                37 |                  39 |              37 |              13 |              41 |               29 |             48 |                55 |   299 |
| All           |               106 |                 120 |             115 |              21 |              71 |              504 |            127 |               235 |  1299 |

## Severe rows (severe class, scope != variant, retractions removed, KEM/SIG only): 272

### by year x discoverer

| year   |   human |   llm-assisted |   All |
|:-------|--------:|---------------:|------:|
| 2017   |       9 |              0 |     9 |
| 2018   |      31 |              0 |    31 |
| 2019   |      12 |              0 |    12 |
| 2020   |      23 |              0 |    23 |
| 2021   |       5 |              0 |     5 |
| 2022   |      10 |              0 |    10 |
| 2023   |      41 |              0 |    41 |
| 2024   |      21 |              0 |    21 |
| 2025   |       5 |              0 |     5 |
| 2026   |      28 |             87 |   115 |
| All    |     185 |             87 |   272 |

### by competition x discoverer

| competition   |   human |   llm-assisted |   All |
|:--------------|--------:|---------------:|------:|
| KpqC          |      22 |              0 |    22 |
| NGCC          |      19 |             85 |   104 |
| NIST-ADDSIG   |      51 |              2 |    53 |
| NIST-PQC      |      93 |              0 |    93 |
| All           |     185 |             87 |   272 |

## Time to first severe event (days after public release), schemes with an event

| competition   |   count |    25% |   50% |    75% |   share_within_7d |   share_within_78d |
|:--------------|--------:|-------:|------:|-------:|------------------:|-------------------:|
| KpqC          |      13 | 113    |   221 | 246    |              0    |               0.23 |
| NGCC          |      54 |   5    |     7 |  13    |              0.52 |               1    |
| NIST-ADDSIG   |      26 |   1.25 |    13 | 224.25 |              0.38 |               0.58 |
| NIST-PQC      |      39 |  15    |   127 | 601    |              0.15 |               0.38 |

pooled: n=132, median 15 d, share within 365 d 0.84

## Discoverer of the first severe event (schemes with an event in the main analysis)

| competition   |   first_events |   any_ai_credit |   ai_credit_only |
|:--------------|---------------:|----------------:|-----------------:|
| KpqC          |             13 |               0 |                0 |
| NGCC          |             54 |              46 |               45 |
| NIST-ADDSIG   |             26 |               1 |                1 |
| NIST-PQC      |             39 |               0 |                0 |
