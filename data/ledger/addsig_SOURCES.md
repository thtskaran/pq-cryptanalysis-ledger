# Sources: NIST Additional Digital Signature Schemes slice (`addsig-*`)

Compiled 2026-12-07. Scheme list built from the NIST round-1 page and NIST IR 8528 Table 2 (40 accepted first-round candidates, announced 2023-07-17; the brief's list had "Wave" twice and omitted SQUIRRELS). Round 2 (14 candidates, 2024-10-24) from IR 8528 Table 3; round 3 (9 candidates, 2026-05-14) from IR 8610 Table 3 and the NIST news item. A 41st row `addsig-mirath` holds the MIRA+MiRitH merger so its round-2 events have a home (flagged in its notes).

Status conventions: round-1 eliminations dated 2024-10-24 (round-2 announcement); round-2 eliminations dated 2026-05-14 (IR 8610 / round-3 announcement); active round-3 candidates carry 2026-05-14 as `status_date` (date of the last decision); HAWK `withdrawn` 2026-07-29; MIRA/MiRitH `merged` 2024-07-03.

IR 8528 states (sec. 1.1) that it "focuses on the reasons why candidate algorithms were selected rather than providing detailed justifications for why candidate algorithms were not selected", so for all 26 round-1 eliminations the only official status is "not selected"; any "performance" reason in `notes` is labelled as inference. IR 8610 does give per-scheme reasons for the five round-2 eliminations.

Confidence legend: **high** = every date and claim read from a primary source (NIST report, NIST official-comment PDF, Google Groups thread, ePrint page with "received" date); **medium** = primary sources read but one field inferred (exact day, bit figure, category); **low** = from a secondary source or an abstract only, or memory.

Method note: ePrint abstract/metadata pages were read (received dates are from the "History" field); ePrint PDFs are bot-blocked, so per-parameter tables inside papers were only read where NIST hosted a copy or a subagent found slides. pqc-forum dates are the "Sent" headers in NIST's official-comment PDFs (US Eastern) or the Google Groups rendering (local time, may differ by a day). WebFetch quota ran out mid-task; later pages were fetched with curl. Four research subagents covered the 26 round-1 eliminations; their ePrint IDs were re-verified by me against eprint.iacr.org (titles, authors, received dates) before use. One ID I guessed myself (2024/1245 for the CROSS attack) turned out wrong and was discarded; the correct one is 2025/127.

## Cross-cutting sources
- NIST project page: https://csrc.nist.gov/projects/pqc-dig-sig (round-3 announced 2026-05-14; IR 8610 linked)
- Round-1 page: https://csrc.nist.gov/Projects/pqc-dig-sig/round-1-additional-signatures (40 names by family; Wave KATs/website gone 2025-09-24)
- Round-2 page: https://csrc.nist.gov/Projects/pqc-dig-sig/round-2-additional-signatures
- Round-3 page: https://csrc.nist.gov/Projects/pqc-dig-sig/round-3-additional-signatures (HAWK marked withdrawn)
- NIST news 2026-05-14: https://csrc.nist.gov/News/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc
- NIST IR 8528 (Oct 2024): https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8528.pdf (read in full)
- NIST IR 8610 (May 2026): https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf (read in full; refs [6]-[11], [30]-[33], [47], [48], [63], [68], [70]-[74])
- Round-1 official-comment PDFs: https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/<Name>-round1-dig-sig-official-comment.pdf — exist for 3WISE, ALTEQ, Ascon-Sign, Biscuit, CROSS, DME-Sign, EagleSign, EHTv3-v4, emle-sig2.0, Enhanced-pqsigRM, FuLeeca, HPPC, KAZ-SIGN, MAYO, MEDS, MiRitH, PERK, PROV, SDitH, SNOVA, SQUIRRELS, TUOV, VOX, Xifrat1-Sign-I, AIMer (all downloaded and read); none exist (404 / no link) for HAETAE, HuFu, LESS, MIRA, MQOM, Preon, QR-UOV, Raccoon, RYDE, SPHINCS-alpha, SQIsign, FAEST, HAWK, UOV, Wave.
- pqc-forum: https://groups.google.com/a/list.nist.gov/g/pqc-forum (threads cited per scheme); "Trivial multi-key attacks + attack on ALTEQ" (Beullens 2024-02-21, replies Rivain 2024-02-23, Qiao 2024-02-24/03-06): https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/tjhrrmv837w
- Anthropic 2026-07-28: https://www.anthropic.com/research/discovering-cryptographic-weaknesses (HAWK-256 2^64 -> 2^38; Claude Mythos Preview)
- HAWK thread (attack, verification, GPT-5.6 attack, withdrawal, NIST confirmation): https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4 ; withdrawal message https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ (Leo Ducas, 2026-07-29; Dustin Moody same day)
- https://hawk-sign.info/ (version history v1.1 2024-02-05, withdrawal notice); https://4m4.it/posts/withdrawal-of-hawk/index.html (secondary, heuristic 2^80.8 / 2^146.5 figures not used in the CSV)
- BUFF analysis eprint:2024/591 (2024-04-16) and eprint:2024/1069 (2024-07-01): not added as attack rows (BUFF properties, not unforgeability); mentioned in SQUIRRELS/MiRitH notes.

## Per scheme (URLs read; confidence)

### Code-based
- **addsig-cross** (high; 2025/127 per-set numbers medium): IR 8528 3.1; IR 8610 3.1; CROSS official comment (Weger 2023-12-01); eprint:2025/127 (2025-01-27), 2024/884 (2024-06-03, precursor), 2025/359 (2025-02-25), 2026/1313 (2026-06-24, abstract only).
- **addsig-enhanced-pqsigrm** (high): comment PDF; threads yQ1CKOLbGng (2023-07-29), 4_nUCDvDqqs (2023-09-29); eprint:2024/1134 (2024-07-12), 2022/1493 (design).
- **addsig-fuleeca** (high): comment PDF; thread KvIege2EbuM; eprint:2024/353 (2024-02-27); CRYPTO 2024 slides https://iacr.org/submit/files/slides/2024/crypto/crypto2024/528/slides.pdf (160/224/288 -> 111/155/199); TUM statement page https://www.ce.cit.tum.de/en/lnt/research/associate-professorship-of-coding-and-cryptography/fuleeca/ .
- **addsig-less** (high for events; magnitude of 2024/1272 and 2025/1017 unknown): IR 8528 3.2; IR 8610 3.2; eprint:2025/227 (2025-02-14), 2024/1272 (2024-08-12), 2025/1017 (2025-06-02), 2025/1424, 2026/1313. No round-1 official comment file; the 2023 invertibility/salt fixes to LESS mentioned by Saarinen/Beullens were not located as a dated post (gap).
- **addsig-meds** (high for dates; low for 2024/368 per-set numbers): comment PDF; threads CtCe8WXUoXI (2023-07-19/26), pbT_DnPrc2A (2024-03-07/13), 5JMFqozi1Bc (Beullens "Battle report"); eprint:2024/368 (2024-02-28), 2024/495 (2024-03-28), 2026/1313; new parameters 2024-05-15 (comment PDF).
- **addsig-wave** (medium; absence of attacks): wave-spec-web.pdf; eprint:2023/1263 (2023-08-21); eprint:2024/591; round-1 page.

### Isogeny
- **addsig-sqisign** (high for 2025/830; medium for the 2026/1486 parameter re-evaluation): IR 8528 3.14; IR 8610 3.3; eprint:2025/830 (2025-05-09), 2026/1486 (2026-07-20); HAWK thread messages 2026-07-30/31 (Apon, Ladd, Mattsson, MIKE team: "the recent attack by Wesolowski made us reevaluate our parameter sets, as SQIsign did").

### Lattice
- **addsig-eaglesign** (high; claimed category medium): comment PDF; threads zas5PLiBe6A, Nqb51xHtzGE; eprint:2024/1137 (2024-07-12), 2024/1234; EagleSign spec Table 1.
- **addsig-eht** (high): comment PDF EHTv3-v4; threads mFl_5Rq6-RU, bkJKBFq3TDY, rM7BkkoL2HE; code repos cited in posts. No ePrint for Ryan-Suhl found.
- **addsig-haetae** (high for 2023 events; low for the 2024-02-28 hash-length item): threads ImcSqGLFdoo, Hq-wRFDbIaU; kpqc-bulletin W7hB6JNsh-o, sOE8RRoX-2Q, FSqdwf4WcXc, LC9IpjasXac; eprint:2026/1344 (2026-06-30), 2026/3100 (2026-11-28), 2024/2077 (TU/e report ch. 9); https://kpqc.cryptolab.co.kr/haetae (versions 1.2.0 2026-08-25, 1.2.1 2026-12-04); HAETAE v3.0 spec sec. 8.
- **addsig-hawk** (high): IR 8528 3.3; IR 8610 3.4; eprint:2024/1173 (2024-07-20), 2024/441 (2024-03-14, inapplicable, notes only), 2025/280 (2025-02-18, notes only), 2025/287 (2025-02-19), 2025/928 (2025-05-22), 2026/1318 (2026-06-25; retraction 06-30 read on the ePrint page), 2026/1593 (received 2026-08-03; forum post 2026-07-28), 2026/1560 (2026-07-30), 2026/2198 (2026-09-24); HAWK thread (Weis 07-28 22:36; Apon 07-29; Luo 07-29 GPT-5.6/Codex; Mureau/Pellet-Mary relay 07-31 with "found by humans" disclaimer; Ducas withdrawal 07-29 15:32; Moody 07-29 20:39); hawk-sign.info; Anthropic post. HAWK-256 2^64 -> 2^38 from the Anthropic post (not in the ePrint abstract).
- **addsig-hufu** (high): thread Hq-wRFDbIaU (2023-07-29/30, 2023-09-03); eprint:2025/548 (2025-03-25); http://123.56.244.4/ (v1.1.0).
- **addsig-raccoon** (medium; absence): raccoonfamily.org; ePrint search; eprint:2023/1117, 2024/1291, 2024/184, 2025/278 (positive results only).
- **addsig-squirrels** (medium; absence): SQUIRRELS comment PDF (2023-07-20 HNF question, Tibouchi reply); eprint:2024/591 abstract; 2025/1576; squirrels-pqc.org.

### MPC-in-the-Head (family `symmetric` per the schema's parenthetical; the hard problem is in `assumption`)
- **addsig-biscuit** (high): comment PDF; threads sw8NueiNek0, f9iIfJ86dDA; eprint:2024/148 (2024-02-01; NIST-hosted full text read), 2023/1760 (2023-11-14), 2024/786 (2024-05-22), 2024/1069.
- **addsig-mira** / **addsig-mirith** / **addsig-mirath** (high for merger and status; medium for 2026 papers): IR 8528 3.4; IR 8610 3.6; merger post https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/pAEqDYwhXqM (Bidoux 2024-07-03); MiRitH comment PDF (2023-10-27 release only); eprint:2024/2070 (2024-12-24; IR 8610 cites it as 2024/1628, which is an unrelated threshold-Schnorr paper — verified), 2026/132 (2026-01-27), 2026/2733 (2026-11-03), 2025/1999.
- **addsig-mqom** (high for Beullens item; low for Polynomial XL date): IR 8528 3.5 (ref [13] DOI 10.1007/978-3-031-62746-0_6); IR 8610 3.7; thread tjhrrmv837w; eprint:2026/615, 2026/629 (proof work, no rows).
- **addsig-perk** (medium for the round-1 assumption item — origin not found, dated by IR 8528; high for 2025/2073): PERK comment PDF (2023-10-16, 2024-06-16, 2024-07-10 team posts); IR 8528 3.6; IR 8610 3.8; eprint:2025/2073 (2025-11-10).
- **addsig-ryde** (high): IR 8528 3.7; IR 8610 3.9; eprint:2024/2070.
- **addsig-sdith** (high): SDitH comment PDF (Carrier/Tillich 2023-07-31, Rivain 2023-08-04, Feneuil v1.1 2023-11-23); thread tjhrrmv837w; IR 8528 3.8; IR 8610 3.10.

### Multivariate
- **addsig-3wise** (high): comment PDF; thread fsfGqHCgGvY; eprint:2023/1535 (2023-10-07); 3WISE spec Table 1 (level 2 claim).
- **addsig-dme-sign** (high; 2024/333 details medium): comment PDF; threads E0mMMGI5eWE, aoXpl4TlNh4; eprint:2024/333 (2024-02-26); DME-minus post 2024-02-08 (comment PDF).
- **addsig-hppc** (high): comment PDF; thread KRh8w03PW4E; eprint:2025/1341 (2025-07-23), 2023/830 (design); spec Table 1 (level 2 claim).
- **addsig-mayo** (high for the forum numbers; medium for Hashimoto date and the MAYO2 sec_after): MAYO comment PDF (Kondo 2024-04-30, Beullens 2024-05-02 with the 131/156/199/268 table); IR 8528 3.10; IR 8610 3.12; eprint:2025/1143 (2025-06-17), 2025/1788 (2025-09-30, abstract truncated), 2025/2101 (2025-11-15).
- **addsig-prov** (high): comment PDF; eprint:2024/279 (2024-02-19), 2025/2101; https://prov-sign.github.io/ (v1.1 Feb 2024, v1.2 Apr 2024); thread tjhrrmv837w (PROV reply not seen).
- **addsig-qr-uov** (high for status; low for the 2025/1788 row's magnitude): IR 8528 3.11; IR 8610 3.13; eprint:2025/1137 (2025-06-16, odd-char extension, no effect), 2025/1788, 2026/298.
- **addsig-snova** (high for forum/ePrint dates; medium for per-set figures): SNOVA comment PDF (2024-01-19 parameter change, 2024-01-26, 2024-02-25, 2024-08-22, 2024-09-30); IR 8528 3.12; IR 8610 3.14; eprint:2024/096 (2024-01-22), 2024/110 (2024-01-25), 2024/1297 (2024-08-19), 2024/1374 (2024-09-02), 2024/1517 (2024-09-26), 2024/1770 (2024-10-30), 2024/1883 (2024-11-19), 2026/237 (2026-02-12; 310 -> 181 for SNOVA-V (29,6,5)), 2026/260, 2026/659 (2026-04-04), 2026/1548 (2026-07-29), 2026/2154 (2026-09-22).
- **addsig-tuov** (high that no break exists in the sources searched; medium on completeness): comment PDF; thread 2gZgFRImxRg; eprint:2024/193 (2024-02-08; withdrawn 2024-04-25).
- **addsig-uov** (high): IR 8528 3.9; IR 8610 3.11; eprint:2025/1143, 2026/298 (2026-02-18), 2025/1137.
- **addsig-vox** (high for forum and ePrint dates; medium for conference-paper date and 2024/219 sec_after): comment PDF; thread icHfTrzkfw4; eprint:2023/1822 (2023-11-27), 2024/166 (2024-02-05), 2024/196 (2024-02-09), 2024/219 (2024-02-13), 2025/842; NIST-hosted PQCrypto 2024 paper (read in full; 112/69/48 bits); https://vox-sign.com/ (v1.1 FOX 2024-05-17); IR 8528 refs [34],[35].

### Symmetric / hash
- **addsig-aimer** (high for 2023 items; medium for 2026/903 numbers taken from the AIMer v3.0 spec): AIMer comment PDF; threads BI2ilXblNy0, jcIEYtrXhPY; kpqc-bulletin BmQakokA80s, LC9IpjasXac; eprint:2023/1133 (2023-07-20), 2023/1397 (2023-09-18), 2023/1474 (2023-09-25), 2024/2077, 2025/981 (2025-05-28), 2025/2272 (2025-12-18), 2026/903 (2026-05-08), 2026/2235 (2026-09-27); https://aimer-signature.org/ (v3.0 spec 2026-07-31).
- **addsig-ascon-sign** (high): Ascon-Sign comment PDF (five messages 2023-11-28 to 2023-12-11).
- **addsig-faest** (high): IR 8528 3.13; IR 8610 3.5; eprint:2025/378 (2025-02-27), 2026/164.
- **addsig-sphincs-alpha** (medium-low; absence): eprint:2022/059, 2023/850 (design), 2025/2236; ePrint and forum searches; no official comment file.

### Other
- **addsig-alteq** (high): ALTEQ comment PDF; threads -LCPCJCyLlc, tjhrrmv837w, VLYMCflDR6M, GeGak096dvg, 5JMFqozi1Bc; eprint:2024/364 (2024-02-28), 2024/1396 (2024-09-05), 2024/368; https://pqcalteq.github.io/ (v1.1, salt patch).
- **addsig-emle-sig-2.0** (high): emle-sig2.0 comment PDF (20 messages inside thread zas5PLiBe6A); https://gitlab.com/raykzhao/emle-sig (2024 revision, no public analysis).
- **addsig-kaz-sign** (high for 2023; medium for whether v1.5-v1.6.3 were ever broken): KAZ-SIGN comment PDF; threads 2ljDcgtawFw, aCbi4BMDeUs, D7UxWtteNow, Ncu6mdVbstU, A4tT8aRrvcQ, jv72ZzYwAZQ, 6tm1JnBjBB4; eprint:2026/064 (2026-01-16), 2026/188.
- **addsig-preon** (medium; absence): Preon spec; ePrint and forum searches return nothing; https://preon.btq.com/ .
- **addsig-xifrat1-sign.i** (high): Xifrat1-Sign-I comment PDF (single message); thread 9FXtBZKWueA; spec (category 3 claim).

## AI-assisted findings checked (2025-2026)
- HAWK: Anthropic/Claude (2026-07-28, `llm-assisted`), Hengyi Luo/GPT-5.6+Codex (2026-07-29, `llm-assisted`), Mureau-Pellet-Mary (2026-07-30, explicitly human with editorial LLM help, `human`), Nelson et al. 2026/1318 (human; Saarinen mentions using GPT-5.6/Fable 5 only in his own attempts to check it).
- No other LLM-attributed result on any of the 40 candidates was found in the HAWK thread, IR 8610, or the ePrint pages read. Saarinen's "HOVER" McEliece results (same thread) are out of scope.

## Known gaps
- Per-parameter bit tables inside bot-blocked ePrint PDFs (2024/368 MEDS, 2025/127 CROSS, 2025/227 LESS per-set, 2024/110/096 SNOVA, 2026/298, 2025/1788) — rows carry `unknown` or an explicitly approximate figure.
- Whether UOV/MAYO/SNOVA/SQIsign changed parameters in their round-3 tweaks (deadline 2026-08-14) is not public in the sources read; outcomes marked `unknown` where appropriate.
- LESS round-1 monomial-check fix: located in the v2.3 recall census. The LESS official comment of 2023-07-21 is in `LESS-sign-round1-dig-sig-official-comment.pdf` (the file exists; an earlier note here said it did not) and is now a `structural-flaw` row.
- PROV's reply to the 128-bit seed issue not seen.
