# Two Clocks: an empirical hazard model for post-quantum migration

Research artifact for the paper and article by Karan Prasad (Obvix Labs Private Limited), built with AI assistance (Claude), December 2026.

## What is here
| path | contents |
|---|---|
| `data/ledger/human_validation/` | 60-row sample and protocol for an independent human cryptanalyst check of the ledger. |
| `data/ledger/` | **PQ Cryptanalysis Ledger**: `schemes.csv` (250 candidates: NIST PQC 2017, NIST additional signatures 2023, KpqC 2022, China NGCC 2026) and `attacks.csv` (1,299 dated, sourced security events; the NGCC slice was completed to the 2026-12-07 cut-off in v2.2, see `NGCC_UPDATE.md`). Schema in `SCHEMA.md`; per-slice sources in `*_SOURCES.md`; independent second-coder check in `VERIFICATION.md`; applied corrections in `CORRECTIONS.md`. Attack-technique coding of the 340 severe rows in `attack_techniques.csv` (codebook `TECHNIQUES.md`, second coder `VERIFICATION_TECHNIQUES.md`); submission-time scheme features in `scheme_features.csv` (codebook `FEATURES.md`). |
| `data/quantum/` | Quantum resource estimates for RSA-2048 / ECC-256 (37 rows, 2003–2026) and hardware milestones; `rsa2048_frontier.csv` is the curated comparable series. |
| `data/estimator/` | Estimator-history experiment: historical versions of `lwe-estimator` / `lattice-estimator` run on frozen ML-KEM/ML-DSA parameters (runner in `analysis/estimator_history/`). |
| `data/adoption/` | Published PQ adoption time series used for migration-curve fits. |
| `data/targets/` | India measurement target lists (RBI/NPCI/Sahamati/government entities + Certificate Transparency enumeration). Raw per-host scan output (`data/scans/`) is **not** released; sector aggregates are in `analysis/out/india_summary.md` and `india_ci.md`. See `SCAN-POLICY.md`. |
| `scanner/pqscan.py` | TLS/HTTP3/SMTP post-quantum probe (OpenSSL 3.5 + curl/ngtcp2). |
| `analysis/` | `ledger_merge.py` → `survival.py` (Kaplan–Meier, Cox, cohort windows, sensitivity variants) → `late_life.py` → `migration_fit.py`, `quantum_fit.py` → `mosca_mc.py` (hazard-aware Mosca Monte Carlo) → `diversity.py`, `diversity_robust.py` (common-mode ρ, Section 5) → `predict_breaks.py` (break prediction, Section 4.4) → `figures.py`. Outputs in `analysis/out/`, figures in `paper/figures/`. |
| `data/ledger/ngcc_costs/` | v2.2: attack costs of the 119 severe NGCC tracker findings, coded twice (codebook, both coders' sheets, agreed values). |
| `notes/recall-audit-2026-12-25/` | v2.2: recall audit of the ledger (protocol written before searching, seeded sample of 39 candidates, searcher reports, adjudication with the passages read). v2.3: census of the other 49 no-event candidates (`CENSUS_PROTOCOL.md`, `CENSUS_RESULTS.md`), applied by `analysis/census_apply.py`. |
| `data/ledger/competitions/` | v2.5: first severe result against every first-round candidate of SHA-3 2008, CAESAR 2014 and NIST lightweight 2019, coded twice and adjudicated (an outside baseline for the 78-day comparison). |
| `data/ledger/proof_statement/` | v2.6: what each of the 215 specifications states about its security (full-scheme statement or not; assumption studied before or the submission's own), coded by two blind readers (kappa 0.92 and 0.88), with the third reading of their six disagreements. |
| `data/ledger/competitions2/` | v2.6: the same first-severe-result coding for AES 1998, eSTREAM 2005 and the Password Hashing Competition 2014 (two passes that agree on every 78-day code), giving nine human-era baselines in all. |
| `data/ledger/known_technique/` | v2.7: for each of the 132 candidates with a severe result, whether the first one used a technique or pitfall already published when the candidate was released, coded by two independent readers (kappa 0.93) with a third reading of four disagreements. The coding is by one model family and has no independent or human check; the claim built on it did not survive adversarial review (Appendix J, attempt 9). |
| `data/ledger/attack_record/` | v2.8: for each of the 131 candidates of NIST 2017, the 2023 signatures and KpqC, whether any designer had published a mathematical attack on somebody else's scheme before the candidate's release, coded by two independent passes (kappa 0.96) with one bibliographic record per yes. Designer names are not stored. |
| `data/ledger/replay_benchmark/` | v2.8: the NIST 2017 candidates that CryptanalysisBench classes as having no published practical attack (from its public file tree), with the ten it reports as beaten; used once, to test the paper's risk score on an outside outcome. |
| `notes/breakthrough-search/` | Pre-registrations and the log of every further analysis attempted after v2.3, failures included. |
| `notes/` | Running notes: landscape, study design, key results (`03-key-results-running.md`), adversarial review (`04-review-critique.md`), source summaries. |
| `experiments/PREREGISTRATION.md` | Pre-registration of the common-mode (Section 5) and prediction (Section 4.4) experiments, with change log. |
| `paper/` | `paper.md`: the preprint *How Fast Do New Cryptosystems Break? Base Rates from Ten Open Competitions, 1998–2026* (source), `preprint.pdf` (built by `build_pdf.py`, two-column), figures, `NUMBERS.md`. `CHANGELOG.md` is the version history of the drafts. `archive/` holds the earlier drafts, the last being *Two Clocks* v2.8, from which the preprint was restructured; `companion/migration-and-diversity.md` holds the sections of v2.8 that are not in the preprint (common mode between families, the India scan, the migration model). |
| `article/` | `article.md`, a companion long-form article (working repository only; not in the public copy). |

## Reproduce
```bash
uv venv .venv && uv pip install --python .venv/bin/python lifelines statsmodels numpy scipy pandas matplotlib tabulate scikit-learn
bash analysis/run_all.sh        # every ledger-dependent output, in order; about 45 minutes (42 on four laptop efficiency cores, 27 Dec 2026)
.venv/bin/python analysis/migration_fit.py && .venv/bin/python analysis/quantum_fit.py   # do not depend on the ledger
.venv/bin/python analysis/india_ci.py                                                    # needs the unreleased per-host scan data
python3 paper/build_pdf.py   # system python with reportlab + Pillow
```

`analysis/run_all.sh` lists each step with a one-line description: tracker update, cost coding and audit corrections; ledger merge; eight survival variants; late life; 78-day ratios; the Monte Carlo scenarios; robustness; common mode; prediction; the four v2.2 analyses (`standardized_contrast.py`, `strong_definition_sensitivity.py`, `extended_window.py`, `maturity_standardised_cohorts.py`); and the pre-registered analyses of Appendix J with their follow-ups (`level_of_excess.py`, `second_strike.py`, `top_set.py`, `proof_by_level.py`, `proof_recode_check.py`, `outside_baseline.py`, `stated_reduction.py`, `competition_range.py`, `core_by_family.py`, `known_technique.py`, `attack_record.py`, `replay_score.py`).

`paper/NUMBERS.md` maps every number in the paper to its output file. `notes/review-2026-12-07/TRIAGE.md` lists every objection from the simulated review of v1 and what was done about it; `data/ledger/CORRECTIONS.md` records data changes. Earlier drafts of the paper (*Two Clocks*, v1 to v2.8) are kept in `paper/archive/`, and what changed between them is in `paper/CHANGELOG.md`; the eleven pre-registered follow-up questions, none of which is established, are in Appendix D of the preprint.

## Not part of the release
`data/scans/`, `analysis/out/india_hosts.csv`, `analysis/out/india_mx.csv`, `.venv/` and any local working folder under `experiments/` other than `PREREGISTRATION.md` are excluded from the published artifact.

The public repository is a filtered copy of the working repository: the same commits with the same dates (so the order of pre-registrations and results can be checked), without `data/scans/`, the two per-host files named above, `experiments/ai_replay/` (an experiment that was designed and not run), two third-party paper texts under `notes/sources/`, and `article/`. Commit author addresses are replaced by a GitHub no-reply address.

## Licence
Data: CC BY 4.0. Code: MIT. The ledger records public attacks; it contains no vulnerability details beyond what the cited sources publish.
