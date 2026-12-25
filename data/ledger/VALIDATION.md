# Ledger validation (2026-12-25)

schemes: 250  attacks: 1293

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
code             11     42
hash              4      4
isogeny           4      4
lattice          44     43
multivariate      4     24
other             4      9
symmetric        31     21

## attacks by event_class x discoverer
discoverer         human  llm-assisted
event_class                           
break-practical       81            35
break-theoretical     66            42
category-drop         76            33
claim-refuted         19             2
estimate-drop         66             6
implementation       162           342
side-channel          64            63
structural-flaw      116           120

## problems
- none
