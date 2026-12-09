# Sources for `resource_estimates.csv` and `hardware_milestones.csv`

Compiled 2026-12-07. Rule applied: a number is `high` confidence only if it was read from the primary source (arXiv/ePrint abstract page, the paper's own full text or PDF, or the journal page). `medium` = primary source read but figure is derived, rounded, or from a version I could not fully verify. `low` = seen only in secondary coverage or in another paper's recomputation.

Index used: Baradziej, S. (2026), "Mosca's inequality revisited: a systematic review of quantum risk-timing models after the 2025–2026 reductions in quantum resource estimates", Frontiers in Computer Science 8, doi:10.3389/fcomp.2026.1914634, published 2026-10-27. https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1914634/full — its Tables 5–6 and reference list were used to find papers; no number in the CSV was taken from it unless marked `low`.

Downloaded primary PDFs (converted with `pdftotext -layout`) are in the session scratchpad: `.../scratchpad/dl/quantum/` (haner2020, fowler2012, webber2022, gidney_ekera2019, gheorghiu_mosca2019). The IACR ePrint PDF endpoints returned a Cloudflare challenge page to curl/WebFetch; ePrint HTML abstract pages worked.

## resource_estimates.csv — one line per row

| row | primary URL | confidence | note |
|---|---|---|---|
| RE01 Beauregard 2003 | https://arxiv.org/abs/quant-ph/0205095 | high | 2n+3 from abstract. The 6e14 Toffoli+T/2 figure at n=2048 is Gidney–Ekerå 2019 Table 1's recomputation. |
| RE02 Proos–Zalka 2003 | https://arxiv.org/abs/quant-ph/0301141 | high | "~1000 qubits" for a 160-bit curve is in the abstract; no 256-bit number. |
| RE03 Van Meter 2009 | not fetched; figures from Gidney–Ekerå 2019 Table 2 (https://arxiv.org/pdf/1905.09749) | low | Included only to give the pre-2012 physical-qubit baseline. |
| RE04 Jones 2010/2012 | not fetched; Gidney–Ekerå 2019 Table 2 | low | Same. |
| RE05 Fowler et al. 2012 | https://arxiv.org/abs/1208.0928 (PDF Sec. I) | high | "about a billion physical qubits, operating for about one day"; 4,000 logical; 2.2e12 A-states; 14,500 phys/logical. |
| RE06 Häner–Roetteler–Svore 2016 | https://arxiv.org/abs/1611.07995 | high | 2n+2 from abstract; 5.2e12 Toffoli at 2048 is GE2019's recomputation. |
| RE07 O'Gorman–Campbell 2017 | not fetched; Gidney–Ekerå 2019 Table 2 | low | |
| RE08 Gidney 2017 | https://arxiv.org/abs/1706.07884 | high | n+2 clean + n-1 dirty. |
| RE09 Roetteler et al. 2017 | https://arxiv.org/abs/1706.06752 | high (qubits) / medium (Toffoli) | 2330 = 9n+2⌈log2 n⌉+10 at n=256; Toffoli bound formula gives 1.29e11. The brief's 1.26e11 is probably the paper's simulated Table value — not verified from the PDF. Häner 2020 Table 1 lists RNSL at 2338 qubits (adds 8 ancillas) and T-count 1.60·2^39. |
| RE10/RE11 Gheorghiu–Mosca 2019 | https://arxiv.org/abs/1902.02332 (PDF Fig. 45, 61, 62 captions) | high | RSA-2048: 4098 logical, 2.41e12 T, 1.72e8 physical for 1 day at p=1e-3. P-256: 2330 logical, 8.82e11 T, 6.77e7 physical (4.64e6 at p=1e-5). |
| RE12 Gidney 2019 windowed | https://arxiv.org/abs/1905.07682 | high | Technique paper; no 2048 figure. |
| RE13 Gidney–Ekerå 2019 | https://arxiv.org/abs/1905.09749 (PDF Tables 1–3) | high | 20 megaqubits, 0.31 days expected (parallel row), 2.7e9 Toffoli+T/2, 3n+0.002n lg n logical, p=1e-3, 1 µs / 10 µs. Journal: Quantum 5, 433 (2021). |
| RE14–16 Häner et al. 2020 | https://arxiv.org/abs/2001.09580 (PDF Table 1) | high | Low-W 2124 / Low-T 2619 / Low-D 2871 qubits for 256-bit; T-counts 1.72·2^32, 1.08·2^31, 1.34·2^32. |
| RE17 Gouzien–Sangouard 2021 | https://arxiv.org/abs/2103.06159 | high | 13,436 processor qubits; 28e6 spatial × 45 temporal memory modes; 177 days; 3D gauge color code; 1 µs. |
| RE18 Webber et al. 2022 | https://arxiv.org/abs/2108.12371 (PDF Sec. 3.2) | high | 317M (1 h), 13M (1 day), 1.9B (10 min) at 1 µs cycle; logical input 2871 / 5.76e9 T from Häner 2020 Low-D. Journal AVS Quantum Sci. 4, 013801. |
| RE19 Gouzien et al. 2023 | https://arxiv.org/abs/2302.06639 | high | 126,133 cat qubits, 9 h, κ1/κ2=1e-5, 500 ns. PRL 131, 040602. |
| RE20 Litinski 2023 | https://arxiv.org/abs/2306.08585 and https://arxiv.org/html/2306.08585 | high (Toffoli, runtime) / medium (physical) | 109M Toffoli single-instance, 44M amortised; 6000 modules × 1152 = 6.9M physical is a product I computed from stated module parameters (paper does not state the total). Babbush et al. 2026 re-derive ~9M. |
| RE21 Chevignard et al. 2024 | https://eprint.iacr.org/2024/222 | high | 1730 logical, 2^36 Toffoli/run, ~40 runs. CRYPTO 2025. |
| RE22 Ekerå–Gärtner 2024 | https://arxiv.org/abs/2405.14381 | high | Comparative paper; no absolute 2048 numbers in abstract. IACR CiC 2(1):33 (2025). |
| RE23 Gidney 2025 | https://arxiv.org/abs/2505.15917 and https://arxiv.org/html/2505.15917 | high | 897,864 physical; 1409 peak logical; 6.5e9 Toffoli; 4.96 days expected; d=25 + yoked codes + cultivation. |
| RE24 Webster et al. 2026 (Pinnacle v2) | https://arxiv.org/abs/2602.11457 and https://arxiv.org/html/2602.11457 | high (v2) / low (v1) | v2 Table 6: 94k / 135k / 381k (p=1e-3, 1 µs, 1 month / week / day); 53k / 64k / 141k at p=1e-4. Body text says 139k and 400k where the table says 135k/381k. |
| RE25 Webster–Peham–Cohen 2026 | https://arxiv.org/abs/2609.21249 | high | ~120,000, 1 month, degree-8 fixed connectivity. |
| RE26–28 Cain et al. 2026 | https://arxiv.org/abs/2603.28627 and https://arxiv.org/html/2603.28627 | high (qubits) / low (RSA runtimes) | 11,033 / 13,255 / ~67k / ~102k (RSA-2048); 9,739 / 11,961 / ~19k / ~26k (ECC-256). 97 days (RSA, 102k) and 10 days (ECC, 26k), ~264 days (ECC balanced) from body text; RSA space-efficient runtime is only in Fig. 3b (not read). |
| RE29 Babbush et al. 2026 | https://arxiv.org/abs/2603.28846 and https://arxiv.org/html/2603.28846v2 ; also https://eprint.iacr.org/2026/625 | high (logical) / medium (physical) | ≤1200/≤90M and ≤1450/≤70M; "fewer than half a million"; 18/23 min, ~9/12 min primed. Exact table values 1175 / 1425 are as cited by Luo et al. 2026 — not read from Babbush directly. |
| RE30 Chevignard et al. 2026 | https://eprint.iacr.org/2026/280 ; https://artifacts.iacr.org/eurocrypt/2026/a2/ | medium | See disagreement note below. |
| RE31 Schrottenloher 2026 | https://arxiv.org/abs/2606.02235 | low | Only relative figures in abstract; 1192 is from Luo et al. 2026's Table 2. |
| RE32 Luo et al. 2026 | https://arxiv.org/abs/2607.13816 and https://arxiv.org/html/2607.13816v3 | high | 835 logical, 2^30.88 Toffoli. |
| RE33 Xue–Covey 2026 | https://arxiv.org/abs/2605.03951 | medium | Abstract gives only ~500k qubits and relative runtime. |
| RE34–35 Pappalardo et al. 2026 (Alice & Bob) | https://arxiv.org/abs/2610.37839 | high | 22,593 (title) / ~23,000 (abstract), 3.14 days; 611k for 1.25 h; ≤30,000 for secp256k1 in 1 h; p_Z=5e-4, no bit-flips. |
| RE36 Sharma–Lau 2026 | https://arxiv.org/abs/2611.08907 | high | 1,450 / 2.99e9; 2,050 / 1.35e9; 2,998 / 0.828e9. |
| RE37 Li et al. 2026 | https://arxiv.org/abs/2611.31158 | medium | "<1 billion" and percentages only in abstract. |

Not included as rows (no concrete RSA-2048 / 256-bit ECC estimate, or out of scope): Shor 1997; Vedral 1996 and Zalka 1998 (pre-2003; GE2019 Table 1 tabulates them); Ekerå–Håstad 2017 (algorithm, costed by GE2019); Regev 2023 and Ragavan–Vaikuntanathan 2023 (asymptotic); Kahanamoku-Meyer et al. "Jacobi factoring circuit" (arXiv:2412.12558, STOC 2025 — explicitly excludes RSA integers) and "Parallel spooky pebbling" (arXiv:2510.08432 — 4096-bit depth only); Gidney et al. "Yoked surface codes" (arXiv:2312.04522, a QEC technique). No 2026 resource-estimate paper from PsiQuantum, Quantinuum, IBM or Microsoft was found by search; Litinski 2023 (PsiQuantum-affiliated) and Paetznick 2024 (Microsoft/Quantinuum, hardware) are the closest.

## hardware_milestones.csv — sources

| id | URL | confidence |
|---|---|---|
| HM01 Evered 2023 | https://arxiv.org/abs/2304.05420 | high |
| HM02 Atom Computing 1,180 | https://thequantuminsider.com/2023/10/24/quantum-startup-atom-computing-first-to-exceed-1000-qubits/ (press) | medium |
| HM03 IBM Condor/Heron | https://www.ibm.com/roadmaps/quantum/ (announcement not fetched) | low |
| HM04 Bluvstein 2023 | https://arxiv.org/abs/2312.03982 | high |
| HM05 Paetznick 2024 | https://arxiv.org/abs/2404.02280 | high |
| HM06 DeCross 2024 (H2, 56 q) | https://arxiv.org/abs/2406.02501 | high |
| HM07 Google Willow | https://arxiv.org/abs/2408.13687 ; https://blog.google/technology/research/google-willow-quantum-chip/ | high (2Q error figure: low) |
| HM08 Reichardt 2024 | https://arxiv.org/abs/2411.11822 | high |
| HM09 Manetsch 6,100 atoms | https://arxiv.org/abs/2403.12021 | high |
| HM10 Chiu 3,000-atom continuous | https://arxiv.org/abs/2506.20660 | high |
| HM11 Bluvstein 2025 | https://arxiv.org/abs/2506.20661 | high ("96 logical": low) |
| HM12 Helios | https://arxiv.org/abs/2511.05465 (abstract numbers via search snippet) | high |
| HM13 IBM Nighthawk/Loon + roadmap | https://www.ibm.com/roadmaps/quantum/ | medium |
| HM14 Quantinuum iceberg codes | https://arxiv.org/abs/2602.22211 (abstract via search) | medium |
| HM15 IBM/UChicago 70 logical | IBM newsroom 2026-07-30; arXiv:2607.25941 | medium |
| HM16 Google cultivation | https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing/ | medium |
| HM17 Infleqtion 30 logical | secondary only | low |

## Disagreements between sources

1. **P-256 logical qubits in Chevignard–Fouque–Schrottenloher (EUROCRYPT 2026): 1,193 vs 1,098.**
   - The ePrint 2026/280 abstract (current revision 2026-06-04) says n=256 needs **1193** qubits, 22 runs, 2^38.98 Toffoli/run, and the revision note says a typo swapping the P-224 and P-256 numbers was corrected.
   - The published Springer/IACR-artifact abstract says n=256 needs **1098** qubits, 22 runs, 2^38.10 Toffoli/run.
   - Secondary coverage (postquantum.com) reproduces the body table as P-224 = 1,098 qubits / 20 runs / 2^42.4 total and P-256 = 1,193 / 22 runs / 2^43.4 total. Arithmetic check: 2^38.10 × 20 = 2^42.42 and 2^38.98 × 22 = 2^43.44, i.e. the "1098 + 2^38.10" pair belongs with 20 runs (P-224), and the published abstract's "1098 with 22 runs and 2^38.10" mixes the two curves.
   - Conclusion recorded in RE30: **1,193 for P-256; 1,098 is P-224.** Downstream papers that cite 1,098 for 256-bit (Luo et al. 2026, Babbush et al. "~1,100") propagate the typo'd abstract. Confidence medium because I could not open the ePrint PDF itself (Cloudflare challenge).

2. **Pinnacle physical-qubit figures.** Frontiers review: 98k / 151k / 471k (p=1e-3) and 53k / 65k / 149k (p=1e-4). arXiv v2 (2026-05-05) Table 6: 94k / 135k / 381k and 53k / 64k / 141k; v2 body text says 139k and 400k in two places. The review's numbers are presumably v1 (2026-02-12). CSV records v2.

3. **Gidney 2025 logical-qubit count.** Frontiers review says 1,409 (peak); the paper's own accounting is 1,280 cold + 131 hot + 126 compute, 1,409 peak during loop4, 1,537 total including idle hot patches, budgeted under 1,600. Sharma–Lau 2026 call Gidney's s=8 configuration "1,450 logical qubits". CSV records 1,409 peak with the breakdown.

4. **Litinski 2023 physical qubits.** Paper states 6,000 modules of 1,152 qubits (= 6.9M, not stated as a total); Babbush et al. 2026 and the Frontiers review quote ~9M. The brief's "~9M?" matches Babbush's re-derivation, not Litinski's module arithmetic.

5. **Gidney–Ekerå 2019 runtime.** Title says 8 hours; Table 2 "parallel" row gives 0.31 days expected (7.4 h); Table 3 gives 5.1 h per run with 31% retry risk; body text says "approximately 7 hours". All are the same estimate at different levels of rounding.

6. **Roetteler et al. 2017 P-256 Toffoli count.** Abstract formula gives 1.29e11; the brief's 1.26e11 was not verified (likely the paper's simulated Table figure). Qubits: 2,330 (paper formula; Gheorghiu–Mosca 2019) vs 2,338 (Häner 2020 Table 1, which adds 8 ancillas for T-depth-1 Toffolis).

7. **Cain et al. 2026 P-256 runtime.** Abstract: "a few days" at 26,000 qubits; body: 10 days (P=130). Secondary trackers report "~27 years" for the 11,033-qubit RSA configuration; that number is not in the text I read (only Fig. 3b) and is omitted.

8. **Babbush et al. 2026 physical qubits.** Only "fewer than half a million" appears in the text read; the Frontiers review's "<500,000" is the same statement. No exact figure recorded.

9. **Alice & Bob 2026.** Title 22,593 vs abstract "~23,000"; same number rounded. Press dates vary (Oct 23–29); arXiv v1 is 2026-10-27.

10. **Webber et al. 2022 target.** Paper targets Bitcoin (secp256k1) but uses Häner 2020's generic 256-bit (NIST P-256 simulated) logical resources; recorded as secp256k1 with a note.
