# Sources: NIST PQC Round-1 digital-signature slice (`nist1-*`, SIG)

Compiled 2026-12-07. Scheme list built from NIST IR 8240 (69 first-round candidates; "20 digital signature schemes") cross-checked against the csrc.nist.gov round-1 page. The 20 signature submissions: CRYSTALS-DILITHIUM, DRS, DualModeMS, FALCON, GeMSS, Gravity-SPHINCS, Gui, HiMQ-3, LUOV, MQDSS, Picnic, Post-quantum RSA-Signature, pqNTRUSign, pqsigRM, qTESLA, RaCoSS, Rainbow, RankSign, SPHINCS+, WalnutDSA. (DME, BIG QUAKE, Giophantus, Odd Manhattan, Edon-K are encryption/KEM, not signatures.)

Confidence legend: **high** = every date/claim read directly from a primary source (NIST report, official-comment PDF, ePrint page with "received" date); **medium** = primary sources read but one field (exact day, parameter/category claim) inferred; **low** = partly from memory or secondary sources.

## Cross-cutting sources (all read in full or in the relevant sections)
- NIST IR 8240 (round-1 report): https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.8240.pdf (candidate list p.3-4; sections 3.18-3.26)
- NIST IR 8309 (round-2 report): https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf (sections 3.18-3.26; refs [41],[46],[51],[52],[54],[56],[57])
- NIST IR 8413-upd1 (round-3 report): https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf (sections 4.4-4.5; refs [11]-[13],[109],[165],[166],[250]-[254],[264],[270]-[275],[284])
- NIST IR 8545: https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf (downloaded; KEM-only, no signature content used)
- NIST PQC news page: https://csrc.nist.gov/projects/post-quantum-cryptography/news (FIPS 203/204/205 approved 2024-08-13; drafts 2023-08-24; selections 2022-07-05; round 3 2020-07-22; round 2 2019-01-30; no FIPS 206 item through 2026-10-27)
- NIST IR 8547 final page: https://csrc.nist.gov/pubs/ir/8547/final (Oct 2026; no FN-DSA status statement)
- https://csrc.nist.gov/pubs/fips/206/ipd -> HTTP 404 on 2026-12-07
- Round-1/2/3 official-comment PDFs: https://csrc.nist.gov/CSRC/media/Projects/Post-Quantum-Cryptography/documents/round-{1,2,3}/official-comments/<scheme>-official-comment.pdf (all signature ones downloaded and read; message dates are the "Sent" headers, US time)
- 2nd NIST PQC Standardization Conference programme: https://csrc.nist.gov/events/2019/second-pqc-standardization-conference
- D. J. Bernstein, "Quantifying risks in cryptographic selection processes", eprint:2023/1838 (ePrint PDF is bot-blocked; text taken from https://cr.yp.to/papers/qrcsp-20231202.pdf, byte-identical to the on-disk copy notes/sources/bernstein-qrcsp-2023.txt)
- ePrint "received" dates read from each https://eprint.iacr.org/<id> page.

## Per scheme

### nist1-dilithium (confidence: high; Guo-Johansson date low)
- IR 8240 3.18, IR 8309 3.18, IR 8413 4.4.1 (+ refs [165] Guo-Johansson ASIACRYPT 2021, [166] MATZOV)
- Round-1/2/3 official comments (Lyubashevsky 2018-01-02 bug; Howe 2018-09-18; Lyubashevsky 2021-02-08 hash-length fix; Peikert 2021-10-09 binding)
- eprint:2018/355 (received 2018-04-18), eprint:2018/821 (2018-09-06), eprint:2023/302 (2023-02-28), eprint:2023/1850 (2023-12-01)
- https://zenodo.org/records/6412487 (MATZOV v1 published 2022-04-04)
- https://www.iacr.org/archive/asiacrypt2021/130900114/130900114.pdf (Guo-Johansson; no ePrint found; event_date set to ASIACRYPT 2021 opening day, not verified)
- FIPS 204 approval date: NIST news page (2024-08-13).

### nist1-falcon (confidence: high for events; FIPS 206 status medium)
- IR 8240 3.19, IR 8309 3.19, IR 8413 4.4.2
- Round-2 comments (Pornin 2019-08-03 impl; Pornin 2019-09-18 sampler bugs found by Saarinen), round-3 comments (Kuhn 2022-04-02 citing eprint:2022/405)
- eprint:2019/478 (2019-05-13), eprint:2021/772 (2021-06-09), eprint:2022/057 (2022-01-18), eprint:2022/405 (2022-03-31)
- FIPS 206: no public draft found on csrc.nist.gov (news page, /pubs/fips/206/ipd 404, IR 8547 final silent); web search (2026-11 secondary pages) agrees no public draft yet. final_status therefore `selected`.
- No lattice estimate-drop row: IR 8413 lists no Falcon-specific estimate refinement; MATZOV/Guo-Johansson target LWE (Dilithium/Kyber). Not added.

### nist1-qtesla (confidence: high)
- IR 8240 3.20, IR 8309 3.26 (+ref [57] round-2 comments)
- Round-1 comments (Lyubashevsky 2017-12-22; Longa 2018-06-15 new parameter families), round-2 comments (Lyubashevsky/Schwabe 2019-04-14 break of hint variants and SIS gap; Bindel 2019-08-20 retraction of heuristic sets)
- eprint:2018/355 (fault attack also covers qTESLA)

### nist1-pqntrusign (confidence: medium)
- IR 8240 (not selected; no reason given)
- Round-1 comments (Perlner 2018-03-12 and same-day clarification; Zhang 2018-03-13 reply; Seiler 2018-03-17 norm-check)
- Bernstein 2023/1838 section 6.2 (disputes NIST's "attack" wording). claimed_category not verified -> `unknown`.

### nist1-drs (confidence: high)
- IR 8240; round-1 comments (Ducas 2017-12-26 spec questions; Ducas 2018-03-28 announcing eprint:2018/294; Yu 2018-04-19 update; Plantard 2018-11-30 DRS v2)
- eprint:2018/294 (received 2018-03-28; abstract: below 80 bits for first parameter set, 100,000 signatures)
- Bernstein 2023/1838 4.2 (DRS broken, 80).

### nist1-rainbow (confidence: high)
- IR 8240 3.24, IR 8309 3.20 ([41],[46]), IR 8413 4.5.3 ([11],[13],[264],[284])
- Round-2 comment (Ding 2020-06-22 parameter update), round-3 comments (Beullens 2020-10-26; Beullens 2022-02-25; Ding reply 2022-02-26)
- arxiv:2002.08322 (v1 2020-02-14), eprint:2020/702 (2020-06-11), eprint:2020/1343 (2020-10-26), eprint:2021/1677 (2021-12-21), eprint:2022/214 (2022-02-25)

### nist1-luov (confidence: medium on first-public date of the subfield differential attack; rest high)
- IR 8240 3.22, IR 8309 3.24 ([54] = eprint:2019/1490)
- 2nd NIST PQC conference accepted paper "New Attacks on Lifted Unbalanced Oil Vinegar" (Ding, Schmidt, Zhang, Deaton, Vishakha), presented 2019-08-23: https://csrc.nist.gov/CSRC/media/Events/Second-PQC-Standardization-Conference/documents/accepted-papers/ding-new-attacks-luov.pdf (listing read, PDF not opened)
- Round-2 comment (Beullens 2019-09-07 field change)
- eprint:2019/1490 (2019-12-30), eprint:2020/967 (2020-08-11; abstract: 210 minutes, half of parameter sets)
- Bernstein 2023/1838 4.3 (LUOV broken later, demo). Round-1 category claim (2,4,5) from the 2019-09-07 team message.

### nist1-gemss (confidence: high)
- IR 8240 3.21, IR 8309 3.21 ([41]), IR 8413 4.5.1 ([12],[109],[264],[265])
- Round-1 comment (Bernstein 2018-04-30 on MQ asymptotics; no attack)
- arxiv:2002.08322, eprint:2020/1424 (2020-11-15), eprint:2021/1677 (2021-12-21; GeMSS128 2^72)
- Bernstein 2023/1838 4.4 (GeMSS/DualModeMS/Gui not clearly broken)

### nist1-mqdss (confidence: high)
- IR 8240 3.23, IR 8309 3.25 ([56])
- Round-1 comment (Samardjiska 2018-09-03: rounds halved, v1.1), round-2 comment (Zaverucha 2019-08-05 with attached "Forgery Attacks on MQDSSv2.0")
- eprint:2020/837 (2020-07-12); Bernstein 2023/1838 4.4 (round-1 MQDSS not broken)

### nist1-himq3 (confidence: high)
- IR 8240; round-1 comments (Beullens 2018-05-02 proof; Beullens 2018-10-24 key recovery; Shim 2018-10-25 confirmation + new parameters)
- Bernstein 2023/1838 4.4 (unclear vs AES-128)

### nist1-dualmodems (confidence: medium)
- IR 8240; round-1 comments (Louisy 2018-08-21 questions; Ryckeghem reply) -- no attack
- Bernstein 2023/1838 4.4 and 7 (HFEv- quantity 2^39.96; "too inefficient" quote attributed to NIST, source not independently verified)

### nist1-gui (confidence: high)
- IR 8240; round-1 comments (Beullens 2018-04-27/30 generic attack; Yang 2018-06-14 agreeing k=3)
- Bernstein 2023/1838 4.4

### nist1-sphincsplus (confidence: high; Stern/Kelsey dates medium because of timezone)
- IR 8240 3.26, IR 8309 3.23 ([51],[52]), IR 8413 4.4.3 ([250]-[254])
- Round-1 comments (Prest 2018-04-13 fault attack; Peikert 2018-05-24 proof applicability; Huelsing reply 2018-05-29), round-2 (Huelsing 2019-09-26 new proofs), round-3 (Kudinov 2020-07-23; Huelsing/Kudinov 2021-10-31/11-02; Antonov 2022-04-20; Huelsing 2022-06-10 v3.1)
- pqc-forum thread "Diversity of signature schemes" read in the browser: Stern (shown 2021-02-12 03:30 local; quoted header Thu 2021-02-11 2:00 PM), Fluhrer 2021-02-13, Kelsey 2021-02-17 local (~2021-02-16 US), Huelsing patch 2021-03-17: https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2LEoSpskELs
- pqc-forum "Changes to SPHINCS+ specification to prevent multi-user attacks" (2022-01-17): https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/F9ZUtWCij54
- eprint:2018/102 (2018-01-29), eprint:2018/674 (2018-07-13), eprint:2022/346 (2022-03-14), eprint:2022/1061 (2022-08-15)
- FIPS 205 approval 2024-08-13; SP 800-230 ipd 2026-04-13 (NIST news page)

### nist1-gravity-sphincs (confidence: medium)
- IR 8240 (not selected; no reason); round-1 comments (Lafrance 2018-01-10 WOTS vs WOTS+; Prest 2018-04-13 fault attack; Vives 2018-11-02 optimisation)
- eprint:2018/102, eprint:2018/674; Bernstein 2023/1838 6.2 (fault attacks not counted as breaks)

### nist1-picnic (confidence: high)
- IR 8240 3.25, IR 8309 3.22, IR 8413 4.5.2 ([270]-[275])
- Round-1 comment (Zaverucha 2018-12-05: Dinur-Nadler attack + salt), round-3 comments (Bernstein 2021-05-04; Zaverucha 2021-05-04)
- eprint:2018/1212 (2018-12-19), eprint:2020/1034 (2020-08-27), eprint:2021/578 (2021-05-03), eprint:2022/019 (2022-01-08). Banik et al. ToSC 2020(4) and eprint:2021/255 cited in IR 8413 but not given rows (dates not independently checked).
- Bernstein 2023/1838 4.2 and 5.3 (round-1 Picnic broken (64); round-2 Picnic treated as new system)

### nist1-pqsigrm (confidence: high)
- IR 8240; round-1 comments (Alperin-Sheriff 2017-12-28 performance; Perlner 2018-01-02, 2018-01-10, 2018-03-09; Lee 2018-04-11 and 2018-06-04 modifications)
- Bernstein 2023/1838 4.2 ([88] = Perlner 2018-03-09). Enhanced pqsigRM (NIST-ADDSIG) and eprint:2024/1134 are out of scope.

### nist1-ranksign (confidence: high)
- IR 8240; round-1 comment (Gaborit 2018-04-03 withdrawal)
- eprint:2018/339 (received 2018-04-16; arXiv 1804.02556). Note: eprint:2018/201 is NOT the RankSign paper (checked).
- Bernstein 2023/1838 4.2

### nist1-walnutdsa (confidence: high)
- IR 8240; round-1 comments (Beullens 2018-01-15, 2018-02-01, 2018-04-04; Blackburn 2018-01-22; Atkins 2018-04-04 new params, 2018-05-23 cloaking fix; Menshov 2018-05-04)
- eprint:2017/1160 (2017-11-30), eprint:2018/318 (2018-04-04), eprint:2018/393 (2018-05-01)
- Bernstein 2023/1838 4.2

### nist1-racoss (confidence: medium; claimed category unknown)
- IR 8240; round-1 comments (Panny/Huelsing/Lange/Bernstein 2017-12-23 x4; Fukushima 2018-01-08; Lange 2018-03-07)
- https://huelsing.net/wordpress/?p=571 (three flaws, 2017-12-23)
- eprint:2018/831 (2018-09-06; RaCoSS-R from ISEC 2018-07-25)
- Bernstein 2023/1838 4.2

### nist1-pqrsa-sig (confidence: low)
- IR 8240 (listed; not selected). No official-comment PDF for the signature variant exists on the round-1 page. No security event found; performance-only elimination inferred from Bernstein 2023/1838 section 7 quoting NIST ("too inefficient").

## Bernstein reconciliation (eprint:2023/1838, tables 6.1.1-6.1.2, criterion = smallest round-1 parameter set known to be easier to break than AES-128 key search, i.e. NIST's 2^143-gate floor; "demo" = demonstrated, number = estimated cost; "broken later" cut-off 2023-11-01)

| scheme | Bernstein | this ledger | agreement / comment |
|---|---|---|---|
| DRS | broken round 1 (80) | break-theoretical 2018-03-28, 128->80 | agree |
| Picnic | broken round 1 (64) | break-theoretical 2018-12-05, 128->64, fixed by salt | agree on the round-1 version; ledger also records later LowMC estimate-drops |
| pqsigRM | broken round 1 (demo) | break-practical 2018-03-09 | agree |
| RaCoSS | broken round 1 (demo) | break-practical 2017-12-23 (+ RaCoSS-R 2018-09-06) | agree |
| RankSign | broken round 1 (demo) | break-practical 2018-04-03, withdrawn | agree |
| WalnutDSA | broken round 1 (demo) | break-practical 2018-04-04 (2018/318) and 2018-05-01 (2018/393) | agree |
| LUOV | broken later (demo) | break-practical 2020-08-11 (2020/967) | agree; ledger also has the 2019 category-drop |
| Rainbow | broken later (demo) | break-practical 2022-02-25 (2022/214) | agree |
| qTESLA | not broken | break-practical row is scope=variant (round-2 hint sets) | agree: round-1 qTESLA not broken; retraction of heuristic sets logged as structural-flaw |
| MQDSS | not broken | category-drop 128->95 on round-2 params | agree: Bernstein notes the attack hits the tweaked (halved-round) version, not round-1 MQDSS; the ledger row targets the version then in the process |
| SPHINCS+ | not broken (2^217 vs cat 5 SHA-256) | category-drop rows (fixed) | agree: all rows are category-5/3 SHA-256 instantiation issues, none below AES-128 |
| GeMSS | not broken ("not a clear break", 2^46 quantity for round-1 params) | category-drop (2020/1424, 2021/1677) | partial disagreement: NIST IR 8413 calls the attack catastrophic and 2021/1677 estimates GeMSS128 at 2^72 (< 2^143); the ledger follows NIST but does not escalate to break-theoretical because the cost model (omega, memory) is contested |
| HiMQ-3 | not broken (unclear vs AES-128) | category-drop 128->110 | mild disagreement: designers themselves conceded their sets "are not sufficient" for level 1; 2^109.9 F_256 operations is almost certainly under 2^143 gates, but we keep category-drop (not break) |
| Gui | not broken (2^135 gates "not a clear break") | category-drop one-param | mild disagreement: Beullens' 2^135-gate estimate is below NIST's 2^143 floor and designers changed k; kept as category-drop |
| DualModeMS, Gravity-SPHINCS, pqNTRUSign, pqRSA-Signature, Dilithium, Falcon | not broken | no break rows (fault/side-channel/proof/implementation rows only) | agree; Bernstein explicitly excludes fault attacks (Gravity-SPHINCS) and disputes NIST's pqNTRUSign "attack" wording, which the ledger records as structural-flaw only |

Net: every signature Bernstein marks broken (6 in round 1, 2 later) has a dated, sourced attack row; the ledger is stricter than Bernstein only for GeMSS, HiMQ-3 and Gui, where it records category-drops (not breaks) that he classifies as not clearly below AES-128.
