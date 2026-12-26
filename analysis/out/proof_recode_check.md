# Blind re-coding of the proof feature

Sampled: 64; specifications obtained and coded by the second coder: 64; unobtainable: 0.

Agreement on yes against partial-or-no: **0.72**, Cohen's kappa **0.40**. On the three codes: 0.64, kappa 0.30.

| feature file   |   no |   partial |   yes |
|:---------------|-----:|----------:|------:|
| no             |    1 |         5 |     2 |
| partial        |    0 |         9 |     9 |
| yes            |    0 |         7 |    31 |

By process (agree / coded): KpqC 3/5, NGCC 18/24, NIST-ADDSIG 8/13, NIST-PQC 17/22.

Disagreements on yes against not: 18. Among candidates with a core event: feature file yes and second coder not, 4; feature file not and second coder yes, 4. Among candidates without: 3 and 7. Disagreement against having a core event, Fisher exact p = 0.780.

Hazard ratio of a claimed proof for the first core event (Wald 95%):

- all 200 candidates, feature file as it is: 0.33 [0.21, 0.53];
- all 200, with the second coder's value substituted for the 64 re-coded candidates: 0.29 [0.18, 0.45];
- the re-coded candidates alone, feature file: 0.48 [0.21, 1.10]; second coder: 0.21 [0.09, 0.52].

Disagreements:

| candidate | feature file | second coder | core event | second coder's confidence |
|---|---|---|---|---|
| kpqc-gcksign | partial | yes | yes | medium |
| kpqc-paloma | partial | yes | no | medium |
| ngcc-facto-dsa | yes | partial | yes | medium |
| ngcc-loongkem | yes | partial | yes | low |
| ngcc-lynxer | yes | partial | no | low |
| ngcc-sqisign2d2 | yes | partial | no | low |
| ngcc-tsuov | yes | partial | no | low |
| ngcc-weaver | partial | yes | no | medium |
| addsig-biscuit | yes | partial | yes | low |
| addsig-eaglesign | partial | yes | no | high |
| addsig-enhanced-pqsigrm | no | yes | yes | medium |
| addsig-hawk | yes | partial | yes | low |
| addsig-qr-uov | partial | yes | no | low |
| nist1-cfpkm | partial | yes | yes | medium |
| nist1-ding-key-exchange | partial | yes | no | medium |
| nist1-lepton | partial | yes | yes | high |
| nist1-racoss | no | yes | no | high |
| nist1-three-bears | partial | yes | no | medium |

