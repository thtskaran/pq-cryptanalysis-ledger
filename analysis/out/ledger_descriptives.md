# Ledger descriptives (Section 3.3)

schemes: 250 (KEM/SIG 215, hash 35); event rows: 1293; AI-credited rows: 643

## Event rows by competition x class (all rows, incl. NGCC hash functions)

| competition   |   break-practical |   break-theoretical |   category-drop |   claim-refuted |   estimate-drop |   implementation |   side-channel |   structural-flaw |   All |
|:--------------|------------------:|--------------------:|----------------:|----------------:|----------------:|-----------------:|---------------:|------------------:|------:|
| KpqC          |                10 |                   4 |               7 |               0 |               8 |                2 |              3 |                 3 |    37 |
| NGCC          |                48 |                  53 |              40 |               5 |               6 |              466 |             65 |               166 |   849 |
| NIST-ADDSIG   |                21 |                  13 |              27 |               3 |              17 |                7 |             11 |                11 |   110 |
| NIST-PQC      |                37 |                  38 |              35 |              13 |              41 |               29 |             48 |                56 |   297 |
| All           |               116 |                 108 |             109 |              21 |              72 |              504 |            127 |               236 |  1293 |

## Severe rows (severe class, scope != variant, retractions removed, KEM/SIG only): 263

### by year x discoverer

| year   |   human |   llm-assisted |   All |
|:-------|--------:|---------------:|------:|
| 2017   |       9 |              0 |     9 |
| 2018   |      31 |              0 |    31 |
| 2019   |       9 |              0 |     9 |
| 2020   |      23 |              0 |    23 |
| 2021   |       4 |              0 |     4 |
| 2022   |       9 |              0 |     9 |
| 2023   |      41 |              0 |    41 |
| 2024   |      19 |              0 |    19 |
| 2025   |       5 |              0 |     5 |
| 2026   |      26 |             87 |   113 |
| All    |     176 |             87 |   263 |

### by competition x discoverer

| competition   |   human |   llm-assisted |   All |
|:--------------|--------:|---------------:|------:|
| KpqC          |      20 |              0 |    20 |
| NGCC          |      19 |             85 |   104 |
| NIST-ADDSIG   |      48 |              2 |    50 |
| NIST-PQC      |      89 |              0 |    89 |
| All           |     176 |             87 |   263 |

## Time to first severe event (days after public release), schemes with an event

| competition   |   count |    25% |   50% |   75% |   share_within_7d |   share_within_78d |
|:--------------|--------:|-------:|------:|------:|------------------:|-------------------:|
| KpqC          |      12 | 125.75 |   226 | 247   |              0    |               0.17 |
| NGCC          |      54 |   5    |     7 |  13   |              0.52 |               1    |
| NIST-ADDSIG   |      23 |   1    |     8 | 201.5 |              0.43 |               0.65 |
| NIST-PQC      |      37 |  15    |   112 | 592   |              0.16 |               0.41 |

pooled: n=126, median 14 d, share within 365 d 0.87

## Discoverer of the first severe event (schemes with an event in the main analysis)

| competition   |   first_events |   any_ai_credit |   ai_credit_only |
|:--------------|---------------:|----------------:|-----------------:|
| KpqC          |             12 |               0 |                0 |
| NGCC          |             54 |              46 |               45 |
| NIST-ADDSIG   |             23 |               1 |                1 |
| NIST-PQC      |             37 |               0 |                0 |
