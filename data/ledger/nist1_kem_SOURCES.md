# Sources: NIST PQC Round-1 KEM/PKE slice (`nist1-*`, KEM)

Compiled 2026-12-07. Scheme list = the 49 public-key encryption / KEM submissions among the 69 first-round candidates of NIST IR 8240 (p. 3-4; "49 public-key encryption (PKE) or key encapsulation mechanisms"), cross-checked against the csrc.nist.gov round-1 page. The 49: BIG QUAKE, BIKE, CFPKM, Classic McEliece, Compact LWE, CRYSTALS-KYBER, DAGS, Ding Key Exchange, DME, Edon-K, EMBLEM/R.EMBLEM, FrodoKEM, Giophantus, Guess Again, HILA5, HK17, HQC, KCL, KINDI, LAC, LAKE, LEDAkem, LEDApkc, Lepton, LIMA, Lizard, LOCKER, LOTUS, McNie, Mersenne-756839, NewHope, NTRUEncrypt, NTRU-HRSS-KEM, NTRU Prime, NTS-KEM, Odd Manhattan, Ouroboros-R, Post-quantum RSA-Encryption, QC-MDPC KEM, Ramstake, RLCE-KEM, Round2, RQC, RVB, SABER, SIKE, SRTPI, Three Bears, Titanium. (RaCoSS, RankSign, DualModeMS etc. are signatures and live in the `nist1_sig_*` slice; DME is counted here because NIST's 49 includes it and only its KEM/PKE was implemented.)

Files: `nist1_kem_schemes.csv` (49 rows), `nist1_kem_attacks.csv` (236 rows). Merged schemes (NTRUEncrypt + NTRU-HRSS-KEM -> NTRU; HILA5 + Round2 -> Round5; LEDAkem + LEDApkc -> LEDAcrypt; LAKE + LOCKER + Ouroboros-R -> ROLLO; NTS-KEM -> Classic McEliece) carry `final_status=merged`, and the successor's later events are filed under the round-1 id with `scope=variant` (NTRU events under `nist1-ntru-hrss-kem` only).

Confidence legend: **high** = every date/claim read from a primary source (NIST report text, official-comment PDF text, ePrint/arXiv page with posting date, Google Groups thread); **medium** = primary sources read but one field (exact day, claimed category, bits) inferred or taken from a secondary page; **low** = partly from memory or from an abstract only. Any row whose notes say "from memory", "not verified", "confidence low" or "PDF blocked" is low regardless of the scheme tag.

## Cross-cutting sources (read in full or in the relevant sections; local text extracts under the session scratchpad `dl/nist1kem/`)
- NIST IR 8240: https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.8240.pdf (candidate table p.3-4; sections 3.1-3.17; gives NO per-scheme reason for round-1 eliminations)
- NIST IR 8309: https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf (sections 3.1-3.17 on KEMs)
- NIST IR 8413-upd1: https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf (sections 4.1.1, 4.2.1-4.2.4, 4.3.1-4.3.4, Table 10)
- NIST IR 8545: https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf (sections 3.1-3.4)
- NIST round-1 submissions page https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization/round-1-submissions (withdrawn markers; submitter lists; official-comment links) and the round-1 update history https://csrc.nist.gov/CSRC/media/Projects/Post-Quantum-Cryptography/documents/round-1/history-pqc-round-1-updates.pdf (withdrawal dates: RVB 2018-01-08; HK17, SRTPI 2018-01-09; Edon-K 2018-02-20)
- Round-1 official-comment PDFs (all 43 KEM files downloaded and text-extracted): https://csrc.nist.gov/CSRC/media/Projects/Post-Quantum-Cryptography/documents/round-1/official-comments/<Name>-official-comment.pdf ; round-2/3/4 files: https://csrc.nist.gov/CSRC/media/Projects/post-quantum-cryptography/documents/round-{2,3,4}/official-comments/<Name>-round{2,3,4}-official-comment.pdf (no file exists for round-2 HQC/RQC, round-3 BIKE, round-4 SIKE). Comment dates are the "Sent" headers (US time).
- NIST, D. Moody, "Round 2 of the NIST PQC competition: what was NIST thinking?" (PQCrypto 2019 slides; list of 13 round-1 schemes NIST "lacked full confidence in the security of"): https://csrc.nist.gov/CSRC/media/Presentations/Round-2-of-the-NIST-PQC-Competition-What-was-NIST/images-media/pqcrypto-may2019-moody.pdf
- Wikipedia "NIST Post-Quantum Cryptography Standardization" (round-1 attack list used only as leads)
- D. J. Bernstein, "Quantifying risks in cryptographic selection processes", eprint:2023/1838, full text at `notes/sources/bernstein-qrcsp-2023.txt` (sections 4.1-4.4, 5.2) -- see reconciliation below.
- ePrint pages give the "received" date used as event_date; arXiv abs pages give v1 dates; Google Groups thread pages give post dates.

## Per scheme

### nist1-kyber (confidence: high for rows from local files/ePrint; medium for the MATZOV figures; low for the 2020/743 and 2019/948 applicability and for the Guo-Johansson ASIACRYPT 2021 date)
- oc/CRYSTALS-KYBER.txt (D'Anvers 2018-01-17; Zhao 2018-01-23; Schwabe 2018-04-10); oc2/CRYSTALS-KYBER.txt (Bernstein 2020-05-30 UTC; Schwabe 2020-06-04); oc3/CRYSTALS-KYBER.txt (Bernstein 2020-12-01 thread; Lyubashevsky 2021-01-31; Bernstein 2022-07-27); IR8240 3.1; IR8309 3.2; IR8413 4.1.1 + Table 10.
- https://eprint.iacr.org/2018/211 (2018-02-26), /2019/948 (2019-08-20), /2020/743 (2020-06-18), /2020/912 (2020-07-23), /2023/302 (2023-02-28), /2024/1049 (2024-06-28; public announcement 2023-12-15 per https://kyberslash.cr.yp.to/), /2024/555 (2024-04-10; author bug note 2024-04-18); https://zenodo.org/records/6412487 (MATZOV, published 2022-04-04); pqc-forum threads o2roJXAlsUk, Fm4cDfsx65s, 4MBurXr58Rs, W2VOzy0wz_E, HSWz_zXj7VY, rJYnyTEi92E; https://blog.cr.yp.to/20231003-countcorrectly.html; https://pq-crystals.org/kyber/resources.shtml (spec v2.0 2019-03-30, v3.0 2020-10-01, v3.01 2021-01-31); https://csrc.nist.gov/pubs/fips/203/final (2024-08-13; draft 2023-08-24).
- Guo-Johansson ASIACRYPT 2021: no ePrint found; dated to the conference opening (2021-12-06), same convention as the signature slice.

### nist1-saber (confidence: high; MATZOV row medium; 2020/743 row low)
- oc2/SABER.txt (Bernstein 2019-06-08), oc3/SABER.txt (Albrecht 2020-09-08; Saber team 2020-09-09); IR8240 3.8; IR8309 3.4; IR8413 4.3.4 + Table 10; https://eprint.iacr.org/2021/079 (2021-01-22); https://www.esat.kuleuven.be/cosic/pqcrypto/saber/ (corrected Core-SVP 118/189/260); zenodo MATZOV record; eprint 2023/302. No round-1 comment file exists for SABER.

### nist1-ntru-hrss-kem / nist1-ntruencrypt (confidence: high; NTRU-HRSS claimed_category=1 inferred from IR8413 (medium))
- oc/NTRU-HRSS-KEM.txt (one non-security comment 2019-01-13); oc/NTRUEncrypt.txt (2018-01-23, 2018-05-19, 2018-06-05 bug reports/fixes); oc2/NTRU.txt; oc3/NTRU.txt (Dutto 2020-07-31; Dachman-Soled et al. comment 2020-07-30; Bernstein 2022-08-30); IR8240 3.5; IR8309 3.3; IR8413 4.3.2 + sec 3.
- Merger: pqc-forum thread https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SrFO_vK3xbI (Schanck 2018-11-30 = status_date); https://ntru.org/ ; https://eprint.iacr.org/2020/292 (2020-03-06), /2021/718 (2021-05-31), /2021/790 (2021-06-14), /2022/1125 (2022-08-30).

### nist1-ntru-prime (confidence: high for rows; medium for sec_after=153 and for the claim that round-2 relabeling followed the cost-model dispute)
- oc/NTRU-prime.txt (Alperin-Sheriff 2018-04-23; Bernstein 2018-04-25/26; 2018/998 thread 2018-10-22/23); oc2/NTRU-Prime.txt (Stehle 2019-05-03); oc3/NTRU-Prime.txt (team 2020-09-21); IR8240 3.6; IR8309 3.8; IR8413 4.3.3; https://eprint.iacr.org/2018/998 (received 2018-10-22; withdrawn 2018-12-03); eprint 2021/718.

### nist1-frodokem (confidence: high; eFrodoKEM/salt motivation medium)
- oc/Frodo.txt (Bernstein/Hamburg/Peikert 2018-04-21..26); oc2/FrodoKEM.txt (Bernstein 2019-05-24; team 2019-07-02); oc3/FrodoKEM.txt (Saarinen 2020-12-10; fix 2020-12-11); IR8240 3.2; IR8309 3.6; IR8413 4.3.1 + sec 3; https://eprint.iacr.org/2018/211, /2018/687 (2018-07-17), /2018/1089 (2018-11-09; notes only), /2020/292, /2020/743, /2021/912 (2021-07-05), /2022/952 (2022-07-23), /2022/1580 (2022-11-14), /2025/1861 (2025-10-07); https://frodokem.org/ (ISO dates; Amd 2:2026).

### nist1-newhope (confidence: medium; 2019/948 row low)
- oc/NewHope.txt (only a 2018-12-04 build report); oc2/NewHope.txt (Hamburg 2019-03-05; Bernstein 2019-06-08; Poeppelmann 2019-07-10; Bernstein/Stehle/Apon 2020-07-23/24); IR8240 3.4; IR8309 3.12; https://eprint.iacr.org/2019/075 (2019-01-25), /2019/435 (2019-04-29), /2019/948.

### nist1-lac (confidence: high for forum rows and ePrint dates; medium for 2018/1089 and 2020/063; low for 2019/948 membership)
- oc/LAC.txt (whole round-1 thread Jan-Dec 2018: Alperin-Sheriff 2018-01-12/14/18/02-16; Lu 2018-01-23/02-23; Hamburg 2018-02-15/04-12; D'Anvers 2018-04-12/11-20; Lu 2018-12-10); oc2/LAC.txt (Zhang 2019-04-23; Hamburg 2019-09-16); IR8240 3.3; IR8309 3.10 + refs [34]-[38]; https://eprint.iacr.org/2018/1009 (2018-10-24), /2018/1089, /2018/1172 (2018-12-03), /2019/292 (2019-03-19), /2019/1308 (2019-11-13), /2020/063 (2020-01-21).

### nist1-round2 / nist1-hila5 (confidence: high for round-1/merger rows; medium for Round5 round-2 rows; Bellare-Davis-Guenther row medium (ePrint page read, PDF not))
- oc/Round2.txt (D'Anvers 2018-01-12; Hamburg 2018-01-12; Alperin-Sheriff 2018-05-25 and retraction 2018-06-06); oc/Round5.txt (Garcia-Morchon merger announcement 2018-08-04 = status_date; Ducas 2018-08-07; Hamburg 2018-08-24); oc2/Round5.txt (Hamburg 2019-09-16; Saarinen 2019-09-23); oc/HILA5.txt (Bernstein et al. 2017-12-28; Hamburg 2018-01-30; Saarinen 2018-03-22/31; 2018-04-09); IR8240 3.7; IR8309 3.15 + refs [42][43]; https://eprint.iacr.org/2017/1214 (2017-12-18), /2019/949 (2019-08-21), /2019/1019 (2019-09-11), /2020/241 (2020-02-25); HILA5 spec v1.02 from github.com/mjosaarinen/hila5 (category 5 claim).

### nist1-three-bears (confidence: high; claimed_category 2 from the round-2 spec (medium))
- oc/ThreeBears.txt (Hamburg 2018-01-30/31); oc2/Three-Bears.txt (Bernstein 2019-07-04; Hamburg 2019-07-07..09; 2019-07-25 update); IR8240 3.9; IR8309 3.17; https://www.shiftleft.org/papers/threebears/threebears-spec.pdf.

### nist1-bike (confidence: high for local-file and ePrint rows; medium for the BIKE-flip patch date)
- oc/BIKE.txt (Gligoroski 2018-01-05; Perlner 2018-07-25; team 2018-08-04); oc2/BIKE.txt (Endignoux 2019-03-11; Hamburg 2019-07-01; Saarinen 2020-02-07); oc4/BIKE.txt; IR8240 3.12; IR8309 3.5; IR8413 4.2.1; IR8545 3.2; https://eprint.iacr.org/2020/1232 (2020-10-09), /2021/1485 (2021-11-15), /2023/659 (2023-05-10), /2025/153 (2025-01-31); https://github.com/awslabs/bike-kem README.

### nist1-classic-mceliece (confidence: high for 2020-2024 rows; medium for the 2026 cluster, which rests on ePrint abstracts; no team response verified)
- oc/Classic-McEliece.txt (task-force note 2018-06-28); oc2/Classic-McEliece.txt; oc3/Classic-McEliece.txt (Fleming 2020-11-09, 2021-01-04; isdfq 2021-06-21; CM team 2021-11-19; Esser/CM exchange 2022-06-06..21); oc4/Classic-McEliece.txt; IR8240 3.10; IR8309 3.1; IR8413 4.2.2 + refs [135][136]; IR8545 3.3 + refs [46][68]; https://eprint.iacr.org/2021/1243 (2021-09-20), /2021/1634 (2021-12-17), /2022/514 (2022-05-02), /2023/950 (2023-06-17), /2023/1536 (2023-10-07), /2024/1193 (2024-07-24), /2026/1232 (2026-06-10), /2026/1630 (2026-08-07), /2026/1786 (2026-08-24), /2026/1984 (2026-09-11), /2026/1986 (2026-09-11), /2026/1339, /2026/1778; https://classic.mceliece.org/ (nist.html, iso.html, papers.html). Submission date 2017-11-29 from classic.mceliece.org.

### nist1-hqc (confidence: high for official-comment and ePrint rows; medium for the Guo-Johansson 2020 row (spec-change date used); low for the three rows dated by spec changelog (2022-10-01, 2025-08-22, 2026-10-12))
- oc/HQC.txt (Liu-Pan-Xie 2018-01-17; team 2018-12-15); oc3/HQC.txt (Saarinen 2020-11-01); oc4/HQC.txt; IR8240 3.13; IR8309 3.7; IR8413 4.2.3 + refs [208]-[210]; IR8545 3.1; https://pqc-hqc.org/doc/hqc_specifications_v5.1.pdf (changelog); https://portal.research.lu.se/en/publications/a-new-decryption-failure-attack-against-hqc; https://eprint.iacr.org/2020/910 (2020-07-23), /2021/1485, /2022/724 (2022-06-07), /2023/102 (2023-01-27), /2024/299 (2024-02-21), /2025/018 (2025-01-05), /2026/693 (2026-04-08), /2025/2259, /2026/795, /2025/2218; NIST PQC project/news pages (no draft FIPS for HQC found as of 2026-12-07).

### nist1-nts-kem (confidence: high for rows; merger day unknown -> status_date 2020-02-01 is a placeholder for "February 2020" (IR8309 3.13); classic.mceliece.org says the teams joined forces in March 2020)
- oc/NTS-KEM.txt; oc2/NTS-KEM.txt (Norris 2019-07-18, not security); oc/Classic-McEliece.txt (vs-NTS-KEM note 2018-06-28; reply 2018-10-01); IR8240 3.11; IR8309 3.13; https://eprint.iacr.org/2020/150 (Maram; received 2020-02-13); https://eprint.iacr.org/2020/1578 (Chou; received 2020-12-21); pqc-forum "New version of NTS-KEM" thread Gf5ucjoDok4 (December 2019 re-encapsulation update; seen only via search snippet).

### nist1-ledakem / nist1-ledapkc (confidence: high)
- oc/LEDAkem.txt (Xagawa 2018-01-09; Pelosi 2018-01-10; team 2018-10-01; merger 2018-11-15 = status_date); oc/LEDApkc.txt (Fabsic 2018-02-07; Baldi 2018-02-09); oc2/LEDAcrypt.txt (Bernstein 2019-06-24; Baldi 2019-07-05); IR8240 3.14; IR8309 3.11; https://eprint.iacr.org/2018/140 (2018-02-07), /2020/455 (2020-04-20; NIST copy https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930254 for Theorem 1.1 figures); pqc-forum threads JKWz6E25VwU, keVkQclRSeM, QyAj6fYIimg (2020-03-19), yOSfwa2BK2U, LZXD_WFqzs8, aOaEdJ7GPOY, LV5P7wn90Ds.

### nist1-lake / nist1-locker / nist1-ouroboros-r (confidence: high for round-1 and 2020 rows; medium for the per-set bits of arXiv 1910.00810 (taken from the "previous" column quoted in 2002.08322 and the teams' 2019-10-04 post), for the WCC 2019 date and for eprint 2022/1031)
- oc/LAKE.txt (Gligoroski 2017-12-28, 2018-01-07; Gaborit fix 2017-12-30; Perlner 2018-03-28); oc/LOCKER.txt (Gligoroski 2017-12-30, 2018-01-07); oc2/ROLLO.txt (Saarinen 2020-02-07/08; Bernstein 2020-02-08); IR8240 3.15; IR8309 3.14 + refs [40][41]; http://pqc-rollo.org/ (merger 2018-11-30 = status_date; update 2020-04-21); https://arxiv.org/abs/1910.00810 (v1 2019-10-02; also eprint 2019/1446) and its Table 5; https://arxiv.org/abs/2002.08322 (v1 2020-02-14) and its tables; pqc-forum threads EOflNQsQJRE, CrrjKl2_4Cw (2019-10-04), IDCr8gzB4cE (2020-03-12), p7o1N2-sXFw (2020-04-22), JW2_S8aQPbY (2020-06-24), 8eM8ZzN13ps; https://www.lebesgue.fr/sites/default/files/proceedings_WCC/WCC_2019_paper_44.pdf; https://eprint.iacr.org/2019/845 (2019-07-19), /2021/477 (2021-04-15), /2022/1031 (2022-08-09). No official-comment file exists for Ouroboros-R.

### nist1-rqc (confidence: high; eprint 2023/994 and 2022/1031 rows low-medium)
- oc/RQC.txt (Bidoux 2018-12-14); IR8240 3.16; IR8309 3.16; https://pqc-rqc.org/doc/rqc-specification_2020-04-21.pdf; arXiv 1910.00810 / 2002.08322 (RQC tables); pqc-forum threads ntUCTspuQ_Q, 2QVXK9auzOw, JW2_S8aQPbY; https://eprint.iacr.org/2023/994 (2023-06-26). Round-2 comment file 404.

### nist1-big-quake (confidence: medium)
- No official-comment file. NIST April-2018 slides https://csrc.nist.gov/CSRC/media/Presentations/Big-Quake/images-media/Big-Quake-April2018.pdf (params cat 1/3/5); https://bigquake.inria.fr/; Moody PQCrypto-2019 slides (BIG QUAKE absent from the security-concern list); https://eprint.iacr.org/2019/797 (2019-07-14) + LATINCRYPT 2019 slides; https://eprint.iacr.org/2020/241 (received 2020-02-25; PDF not read, attack details from Bernstein 2023/1838 sec 4.3 quoting it).

### nist1-dags (confidence: high)
- oc/DAGS.txt (Smith-Tone 2018-01-09; Barelli-Couvreur post + Persichetti reply 2018-05-16; update 2018-12-18); https://arxiv.org/abs/1805.05429 (v1 2018-05-14), eprint 2018/456 (2018-05-21); https://arxiv.org/abs/1905.03635 (v1 2019-05-09) PDF; eprint 2018/1203 (2018-12-18); Moody slides.

### nist1-edon-k (confidence: high)
- oc/Edon-K.txt (attack and rebuttal 2018-01-05; script + withdrawal 2018-02-20); oc/history.txt (withdrawn 2018-02-20); https://arxiv.org/abs/1802.06157 (v1 2018-02-16).

### nist1-mcnie (confidence: high for 2017 rows; medium for Lau-Tan (conference date, Springer page login-walled) and eprint 2019/845 (abstract only))
- oc/McNie.txt (Wang, Gaborit, Barreto, Kim 2017-12-24/26 incl. new parameters); Semantic Scholar record for doi:10.1007/978-3-319-97916-8_2 (2018-09-03); https://eprint.iacr.org/2019/845; Moody slides.

### nist1-qc-mdpc-kem (confidence: medium; no attack rows -- "no attack" is data)
- No official-comment file; NIST April-2018 slides https://csrc.nist.gov/CSRC/media/Presentations/QC-MDPC-KEM/images-media/QC-MDPC-April2018.pdf (parameter table from eprint 2012/409; GJS considered); Moody slides (not on the security list); IR8240 (listed only).

### nist1-rlce-kem (confidence: high for 2018 rows; medium for the 2026 row)
- oc/RLCE-KEM.txt (Alperin-Sheriff 2018-01-05; Wang 2018-04-10 confirming the Couvreur-Lequesne-Tillich attack and naming the affected IDs; Lequesne 2018-05-30); https://arxiv.org/abs/1805.11489 (v1 2018-05-29); https://eprint.iacr.org/2026/2716 (2026-11-01); Moody slides. The 2^42 estimate for the smallest set is Bernstein's (2023/1838) reading of the O(w n^2 k^2) bound.

### nist1-lepton (confidence: high for the Gaborit row; medium for the misuse row)
- oc/Lepton.txt (Gaborit 2017-12-29 mail quoted in the 2018-02-10 official comment; Yu 2017-12-31; concession 2018-01-03); oc/history.txt; NIST April-2018 slides https://csrc.nist.gov/CSRC/media/Presentations/Lepton/images-media/Lepton-April2018.pdf (adjusted security table); https://eprint.iacr.org/2019/525 (received 2019-05-20; Semantic Scholar date 2019-05-19 used) + open-access PDF (infoscience.epfl.ch); Moody slides.

### nist1-sike (confidence: high except the Hertzbleed author list (memory; medium))
- oc/SIKE.txt (Perlner 2018-03-29; Adj et al. 2018-04-03; Jaques 2018-04-04; Jao 2018-04-05); oc2/SIKE.txt; oc3/SIKE.txt (Saarinen 2020-12-06; Jao 2020-12-07); IR8240 3.17; IR8309 3.9; IR8413 4.2.4; IR8545 3.4; https://eprint.iacr.org/2022/975 (received 2022-07-30), /2022/1026 (2022-08-08), /2022/1038 (2022-08-10), /2018/313, /2019/103, /2019/298, /2020/1457; pqc-forum threads ygqtBcCdfF4 (2022-07-31) and jAj_8Hreqc0 (2022-06-15); SIKE team note https://csrc.nist.gov/csrc/media/Projects/post-quantum-cryptography/documents/round-4/submissions/sike-team-note-insecure.pdf (PDF created 2022-09-15); https://www.sike.org/.

### nist1-pqrsa-enc (confidence: medium; no attack rows -- impractical, not broken)
- oc/post-quantum-RSA-encryption.txt (one non-technical comment 2019-01-28); https://eprint.iacr.org/2017/351; pqc-forum thread xFxHuxPXTO4 (2018-03); IR8240 (listed only).

### nist1-mersenne-756839 (confidence: medium; the single row's concrete effect on the submitted parameters is unverified)
- No official-comment file; https://eprint.iacr.org/2017/1171 (received 2017-12-06; abstract only, PDF blocked), /2017/522, /2017/481, /2019/1027.

### nist1-ramstake (confidence: high)
- oc/Ramstake.txt (Alperin-Sheriff 2018-02-14; Szepieniec 2018-02-18; D'Anvers-Tiepelt 2019-01-06); https://eprint.iacr.org/2019/292; pqc-forum thread GwacB9NqwFg; https://github.com/aszepieniec/ramstake.

### nist1-guess-again / nist1-hk17 / nist1-rvb / nist1-srtpi (confidence: high)
- oc/guess-again.txt (Panny 2017-12-21); oc/HK17.txt (Bernstein-Lange 2017-12-25; Wang 2017-12-26; Li et al. 2017-12-27; Bernstein 2018-01-01; withdrawal mail 2018-01-08), https://eprint.iacr.org/2017/1259 (received 2017-12-31); oc/RVB.txt (Panny 2017-12-25; Roellgen withdrawal 2018-01-05); oc/SRTPI.txt (Yang 2018-01-04; Granot withdrawal 2018-01-08); oc/history.txt for the NIST posting dates used as status_date. Claimed NIST categories not found in these submissions (bits only) -> unknown.

### nist1-compact-lwe (confidence: high)
- oc/Compact-LWE.txt (2018-01-05/06/13/14 posts); https://eprint.iacr.org/2018/020 (received 2018-01-05; revised 2018-07-08 adding key recovery), /2017/742; Compact-LWE April-2018 NIST slides (192-bit claim). No NIST category stated anywhere -> unknown.

### nist1-ding-key-exchange (confidence: medium)
- No official-comment file (NIST page has no link; PDF 404); Ding April-2018 NIST slides (n=512 category 1; ephemeral-only); https://eprint.iacr.org/2019/030 (received 2019-01-17; withdrawn 2019-01-21); https://eprint.iacr.org/2020/1288 (not about the submission; no row); pqc-forum 8DvX3yF5bZc (Bernstein 2020-07-07 generic hybrid-attack remark; no row).

### nist1-emblem (confidence: high for rows; medium for claimed category (from eprint 2018/331 schemes.py))
- oc/EMBLEM-and-R-EMBLEM.txt (Seo 2018-04-12; Bernstein 2018-11-22); oc/NTRU-prime.txt (Bernstein's EMBLEM-611 estimates 2^68.9/2^76); EMBLEM April-2018 slides; https://raw.githubusercontent.com/estimate-all-the-lwe-ntru-schemes/estimate-all-the-lwe-ntru-schemes.github.io/master/schemes.py (claimed 128.3 bits, category 1). Class upgraded to category-drop (Core-SVP 76 vs 128 claimed; see Bernstein reconciliation).

### nist1-kcl / nist1-kindi / nist1-lima (confidence: KCL high rows, medium category; KINDI medium; LIMA high rows, medium category)
- oc/KCL-okcn.txt (rename 2017-12-27; Saarinen 2018-05-26; Zhao 2018-06-16); KCL April-2018 slides; schemes.py of eprint 2018/331 (KCL-MLWE cat 4; KINDI k=3 n=768 cat 2; LIMA-sp n=1018 cat 1); KINDI: no comment file (404), April-2018 slides, https://arxiv.org/abs/2607.18538 (v1 2026-07-20; CryptanalysisBench, LLM-found proof error; unconfirmed); LIMA: oc/LIMA.txt (Smart 2018-01-17; v1.1 2018-09-20), https://lima-pq.github.io/about/.

### nist1-lizard / nist1-lotus / nist1-odd-manhattan / nist1-titanium (confidence: high for events; medium for Odd Manhattan category and the Titanium 2019/1179 row)
- oc/Lizard.txt (2018-02-16/23/27); pqc-forum threads 1shsCuJ9rAE, nZBIBvYmmUI (Nguyen 2018-06-13); oc/LOTUS.txt (Lepoint 2017-12-29; Phong 2017-12-30) + https://www2.nict.go.jp/security/lotus/LOTUS_specifications.pdf; oc/Odd-Manhattan.txt (Lepoint 2017-12-29; Plantard 2018-11-30) + https://thomas-plantard.github.io/odd_manhattan/2017/specification.pdf; oc/Titanium.txt (v1.1 2018-12-27) + https://users.monash.edu.au/~rste/Titanium_NIST.pdf + https://eprint.iacr.org/2019/1179 (2019-10-10). ePrint/forum searches found no cryptanalysis of Lizard, LOTUS, Odd Manhattan or MP-LWE.

### nist1-giophantus (confidence: high for 2017-12-22, 2018-01-11, 2018-06-11, 2018-06-13; medium for 2020-10-05; low-medium for 2019-09-19 and 2020-01-10 (abstract/metadata only))
- oc/Giophantus.txt (Castryck-Vercauteren 2018-01-11; Akiyama 2018-01-12; Beullens-Castryck-Vercauteren 2018-06-11; Nguyen 2018-06-13); pqc-forum threads 4pHVuQTNAmc, 4umpcStUJrQ, nZBIBvYmmUI, QuCvXsiEiT8 (Akiyama 2018-07-31); https://eprint.iacr.org/2017/1224 (2017-12-22), /2017/1241 (revised 2018-07-30); https://www.aimsciences.org/article/doi/10.3934/amc.2020014; OpenAlex records for doi:10.1007/978-3-030-38471-5_17 and doi:10.1145/3384940.3388958.

### nist1-cfpkm (confidence: high for attacks; medium for category)
- oc/CFPKM.txt (Steinfeld 2018-01-02; Albrecht-Postlethwaite-Virdia 2018-01-02 forwarded by NIST); pqc-forum threads t0IQjM-UhpU, 5Lh6RteWKpY (Saarinen 2018-05-26); CFPKM.zip spec (doc.pdf: PoSSo with Noise; 128/182-bit claims).

### nist1-dme (confidence: high; DME-Sign 2023 row medium)
- oc/DME.txt (Beullens 2017-12-23/28, 2018-01-05; Luengo replies; 2018-10-17; 2018-12-21); pqc-forum threads YiRH4tDXe_k, QcKGJg5j0zI (2018-10-08), pR-O1CjHBtY (2018-10-16), X9g57h7xsOQ, E0mMMGI5eWE (2023-07-26), ddiF_54kD6k (2024-02-08); https://arxiv.org/abs/2002.10775 (v1 2020-02-25) + PDF; https://eprint.iacr.org/2024/333 (2024-02-26), /2022/1538.

## Bernstein reconciliation (eprint:2023/1838, sections 4.2-4.3; criterion = smallest round-1 parameter set currently known to be easier to break than AES-128, i.e. NIST's ~2^143-gate floor; "demo" = demonstrated attack, number = estimated cost in bits)

Bernstein marks 33 of 69 round-1 submissions broken; 25 of those are KEM/PKE (15 during round 1, 10 after). Every one has at least one attack row here with a date and source.

| scheme | Bernstein | this ledger | agreement / comment |
|---|---|---|---|
| CFPKM | broken round 1 (demo) | break-practical 2018-01-02 (Steinfeld; Albrecht-Postlethwaite-Virdia) | agree |
| Compact LWE | broken round 1 (demo) | break-practical 2018-01-05 (eprint 2018/020; Bootle-Tibouchi-Xagawa) | agree |
| DAGS | broken round 1 (demo) | break-practical 2018-05-14 (arXiv 1805.05429), category-drop 2019-05-09 on the tweaked set | agree |
| DME | broken round 1 (est. 81) | break-theoretical 2017-12-28 / 2018-01-05 (Beullens, ~2^74-2^81), partial refutation 2018-10-08, break-practical CCA 2018-10-16, break-theoretical 2020-02-25 (96 bits) | agree on "broken"; note the designers dispute the decomposition estimate Bernstein relies on, but the 2018-10-16 CCA attack and the 2020 96-bit structural attack independently put DME below its level-5 claim (and below AES-128 only via the disputed estimate) |
| Edon-K | broken round 1 (demo) | break-theoretical 2018-01-05, break-practical 2018-02-16; withdrawn 2018-02-20 | agree |
| EMBLEM/R.EMBLEM | broken round 1 (by ~7 bits, lattice estimates) | category-drop 2018-04-12 (Core-SVP 76 for the smallest set vs 128 claimed; parameters enlarged) | agree in substance; recorded as category-drop (estimator-based, no attack run) rather than break-theoretical. Bernstein himself calls this comparison reversible by scaling-factor details |
| Giophantus | broken round 1 (demo) | structural-flaw 2018-01-11, break-practical 2018-06-11 (IND-CPA distinguisher), category-drop 2018-06-13 | agree |
| Guess Again | broken round 1 (demo) | break-practical 2017-12-21 | agree |
| HILA5 | broken round 1 (demo) | break-practical 2017-12-18 (Pindakaas) | agree; note it breaks the IND-CCA claim only, IND-CPA/round-1 Category-5 claim untouched, which Bernstein also counts as a break because the submission claimed CCA |
| HK17 | broken round 1 (demo) | break-practical 2017-12-25 (+3 follow-ups); withdrawn | agree |
| Lepton | broken round 1 (35-70 bits) | category-drop 2017-12-29 (Gaborit) | agree |
| McNie | broken round 1 (~43 bits) | category-drop 2017-12-24 (Gaborit), + Lau-Tan 2018 and reaction attack 2019 | agree |
| RLCE-KEM | broken round 1 (~42 bits, short-key sets) | break-theoretical 2018-04-10 (poly-time key recovery for ID 1/3/5), break-practical 2026-11-01 on the long-key ID-0 set | agree |
| RVB | broken round 1 (demo) | break-practical 2017-12-25; withdrawn | agree |
| SRTPI | broken round 1 (demo) | break-practical 2018-01-04; withdrawn | agree |
| BIG QUAKE | broken later (Bellare-Davis-Guenther oracle-cloning attack, eprint 2020/241) | break-theoretical 2020-02-25 (ePrint page read; attack details via Bernstein's quotation of [14]) | agree; classed theoretical because no run is reported on the page I read, though cost is ~one decryption |
| LAKE | broken later (71 bits via ROLLO-I-128, arXiv 2002.08322) | category-drop 2020-02-14 (scope=variant: ROLLO-I round-2 params, 128 -> 70) | agree; Bernstein extrapolates the ROLLO-I figure to the smaller round-1 LAKE set, this ledger files it as a successor-variant event |
| LEDAkem / LEDApkc | broken later (eprint 2020/455 weak keys, ~2^97) | break-theoretical 2020-04-20 (scope=variant: LEDAcrypt), elimination 2020-07-22 | agree; Bernstein notes (and this ledger agrees) that Xagawa's 2018 CCA attack was not a break of the claimed CPA security |
| LOCKER | broken later (93 bits via ROLLO-II-128) | category-drop 2020-02-14 (scope=variant, 128 -> 93) | agree (same extrapolation caveat as LAKE) |
| NTS-KEM | broken later (Chou IND-CCA2 attack, eprint 2020/1578) | break-practical 2020-12-21 + Maram proof gap 2020-02-13 | agree; note the attack targets the pre-December-2019 versions and was already fixed when published |
| Ouroboros-R | broken later (70 bits via ROLLO-III-128) | category-drop 2020-02-14 (scope=variant, 128 -> 70); ROLLO-III dropped | agree |
| Round2 | broken later (Bellare-Davis-Guenther) | break-theoretical 2020-02-25 (eprint 2020/241) | agree; Bernstein explicitly does NOT count Hamburg's 2018-01-12 category question as a round-1 break, nor do we (estimate-drop) |
| RQC | broken later (77 bits, arXiv 2002.08322) | category-drop 2020-02-14 (128 -> 77), parameters tweaked 2020-04-21 | agree |
| SIKE | broken later (demo) | break-practical 2022-07-30 (eprint 2022/975) + follow-ups | agree |

Schemes Bernstein does NOT count as broken but where this ledger has substantive rows (no disagreement; his criterion is strictly "below AES-128"): LAC (category-drop rows are on LAC-256 vs its category-5 claim, still above 2^143), Kyber/Saber (MATZOV estimate-drops in the RAM model, disputed by Ducas-Pulles), Classic McEliece (2026 heuristic estimates post-date his paper; Saarinen 2026/1786 would, if confirmed, put mceliece348864 at 2^126.77 i.e. below his criterion), BIKE (Wang-Wang-Wang 2^119.88 multi-target estimate on level 1 post-dates his cut-off and is patched by BIKE-flip), FrodoKEM (he cites [19] as not reducing below AES-128; we record it as estimate-drop), NewHope/LAC/Lepton key-reuse attacks (misuse model, scope=variant), DRS/Picnic etc. are signatures. Bernstein lists Ding Key Exchange, KCL, KINDI, LIMA, Lizard, LOTUS, Mersenne-756839, NTRU*, Odd Manhattan, pqRSA, QC-MDPC KEM, Ramstake, Three Bears, Titanium, FrodoKEM, HQC, BIKE, Classic McEliece, Kyber, SABER, NewHope, LAC as unbroken; this ledger has no break-practical/category-drop row on their submitted parameter sets either (Ramstake's timing attack is side-channel; KINDI's 2026 LLM-found issue is unconfirmed and classed structural-flaw).

## Known gaps / least-certain items
1. Guo-Johansson ASIACRYPT 2021 dual attack: no ePrint id; dated to the conference (low).
2. Classic McEliece 2026 papers (GIJS 2026/1630, Saarinen 2026/1786, Weis 2026/1984): abstracts only; no team response or parameter change verified.
3. HQC rows dated by spec changelog (2020-05-04, 2022-10-01, 2025-08-22, 2026-10-12): first public dates of the underlying posts/papers not found.
4. NTS-KEM merger day (February 2020 per IR8309; placeholder 2020-02-01).
5. eprint 2019/948 and 2020/743 target lists (which round-2 schemes) not verified from the PDFs (bot-blocked); rows for Kyber/Saber/NewHope/LAC/Round5 flagged low.
6. Claimed NIST categories left `unknown` for Compact LWE, Guess Again, HK17, RVB, SRTPI, pqRSA-Enc, Mersenne-756839, Ramstake, QC-MDPC KEM (specs give raw bit claims or sub-category sets); categories for EMBLEM, KCL, KINDI, LIMA come from the estimate-all-the-LWE-schemes table (medium).
7. Web-search budget ran out for most sub-researchers mid-task; later-literature coverage of the round-1-only lattice schemes (Lizard, LOTUS, Titanium, KCL, KINDI, Ding) relies on ePrint keyword search and may miss papers.
