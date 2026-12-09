# Ledger validation (2026-12-08)

schemes: 250  attacks: 1103

## by competition
competition  type
KpqC         KEM      8
             SIG      9
NGCC         HASH    35
             KEM     50
             SIG     34
NIST-ADDSIG  SIG     41
NIST-PQC     KEM     53
             SIG     20

## schemes by family x severe-event
n_severe      False  True 
family                    
braid             0      1
code             12     41
hash              5      3
isogeny           4      4
lattice          46     41
multivariate      4     24
other             4      9
symmetric        31     21

## attacks by event_class x discoverer
discoverer         human  llm-assisted
event_class                           
break-practical       81            34
break-theoretical     66            39
category-drop         73            33
claim-refuted         19             2
estimate-drop         66             5
implementation       110           245
side-channel          64            57
structural-flaw      115            94

## problems
- none
