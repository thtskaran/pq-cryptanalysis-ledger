# Ledger descriptives (Section 3.3)

schemes: 250 (KEM/SIG 215, hash 35); event rows: 1296; AI-credited rows: 643

## Event rows by competition x class (all rows, incl. NGCC hash functions)

| competition   |   break-practical |   break-theoretical |   category-drop |   claim-refuted |   estimate-drop |   implementation |   side-channel |   structural-flaw |   All |
|:--------------|------------------:|--------------------:|----------------:|----------------:|----------------:|-----------------:|---------------:|------------------:|------:|
| KpqC          |                10 |                   4 |               8 |               0 |               8 |                2 |              3 |                 3 |    38 |
| NGCC          |                41 |                  60 |              40 |               5 |               6 |              466 |             65 |               166 |   849 |
| NIST-ADDSIG   |                21 |                  14 |              29 |               3 |              16 |                7 |             11 |                10 |   111 |
| NIST-PQC      |                37 |                  38 |              36 |              13 |              41 |               29 |             48 |                56 |   298 |
| All           |               109 |                 116 |             113 |              21 |              71 |              504 |            127 |               235 |  1296 |

## Severe rows (severe class, scope != variant, retractions removed, KEM/SIG only): 268

### by year x discoverer

| year   |   human |   llm-assisted |   All |
|:-------|--------:|---------------:|------:|
| 2017   |       9 |              0 |     9 |
| 2018   |      31 |              0 |    31 |
| 2019   |       9 |              0 |     9 |
| 2020   |      23 |              0 |    23 |
| 2021   |       5 |              0 |     5 |
| 2022   |       9 |              0 |     9 |
| 2023   |      41 |              0 |    41 |
| 2024   |      21 |              0 |    21 |
| 2025   |       5 |              0 |     5 |
| 2026   |      28 |             87 |   115 |
| All    |     181 |             87 |   268 |

### by competition x discoverer

| competition   |   human |   llm-assisted |   All |
|:--------------|--------:|---------------:|------:|
| KpqC          |      21 |              0 |    21 |
| NGCC          |      19 |             85 |   104 |
| NIST-ADDSIG   |      51 |              2 |    53 |
| NIST-PQC      |      90 |              0 |    90 |
| All           |     181 |             87 |   268 |

## Time to first severe event (days after public release), schemes with an event

| competition   |   count |    25% |   50% |    75% |   share_within_7d |   share_within_78d |
|:--------------|--------:|-------:|------:|-------:|------------------:|-------------------:|
| KpqC          |      13 | 130    | 231   | 250    |              0    |               0.15 |
| NGCC          |      54 |   5    |   7   |  13    |              0.52 |               1    |
| NIST-ADDSIG   |      26 |   1.25 |  13   | 224.25 |              0.38 |               0.58 |
| NIST-PQC      |      38 |  15    | 119.5 | 605.5  |              0.16 |               0.39 |

pooled: n=131, median 15 d, share within 365 d 0.84

## Discoverer of the first severe event (schemes with an event in the main analysis)

| competition   |   first_events |   any_ai_credit |   ai_credit_only |
|:--------------|---------------:|----------------:|-----------------:|
| KpqC          |             13 |               0 |                0 |
| NGCC          |             54 |              46 |               45 |
| NIST-ADDSIG   |             26 |               1 |                1 |
| NIST-PQC      |             38 |               0 |                0 |
