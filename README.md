# Two Clocks: an empirical hazard model for post-quantum migration

Research artifact for the paper and article by Karan Prasad (Obvix Labs Private Limited), built with AI assistance (Claude), December 2026.

## What is here
| path | contents |
|---|---|
| `data/ledger/human_validation/` | 60-row sample and protocol for an independent human cryptanalyst check of the ledger. |
| `data/ledger/` | **PQ Cryptanalysis Ledger**: `schemes.csv` (250 candidates: NIST PQC 2017, NIST additional signatures 2023, KpqC 2022, China NGCC 2026) and `attacks.csv` (1,293 dated, sourced security events; the NGCC slice was completed to the 2026-12-07 cut-off in v2.2, see `NGCC_UPDATE.md`). Schema in `SCHEMA.md`; per-slice sources in `*_SOURCES.md`; independent second-coder check in `VERIFICATION.md`; applied corrections in `CORRECTIONS.md`. Attack-technique coding of the 332 severe rows in `attack_techniques.csv` (codebook `TECHNIQUES.md`, second coder `VERIFICATION_TECHNIQUES.md`); submission-time scheme features in `scheme_features.csv` (codebook `FEATURES.md`). |
| `data/quantum/` | Quantum resource estimates for RSA-2048 / ECC-256 (37 rows, 2003–2026) and hardware milestones; `rsa2048_frontier.csv` is the curated comparable series. |
| `data/estimator/` | Estimator-history experiment: historical versions of `lwe-estimator` / `lattice-estimator` run on frozen ML-KEM/ML-DSA parameters (runner in `analysis/estimator_history/`). |
| `data/adoption/` | Published PQ adoption time series used for migration-curve fits. |
| `data/targets/` | India measurement target lists (RBI/NPCI/Sahamati/government entities + Certificate Transparency enumeration). Raw per-host scan output (`data/scans/`) is **not** released; sector aggregates are in `analysis/out/india_summary.md` and `india_ci.md`. See `SCAN-POLICY.md`. |
| `scanner/pqscan.py` | TLS/HTTP3/SMTP post-quantum probe (OpenSSL 3.5 + curl/ngtcp2). |
| `analysis/` | `ledger_merge.py` → `survival.py` (Kaplan–Meier, Cox, cohort windows, sensitivity variants) → `late_life.py` → `migration_fit.py`, `quantum_fit.py` → `mosca_mc.py` (hazard-aware Mosca Monte Carlo) → `diversity.py` (common-mode ρ, Section 8) → `predict_breaks.py` (break prediction, Section 9) → `figures.py`. Outputs in `analysis/out/`, figures in `paper/figures/`. |
| `notes/` | Running notes: landscape, study design, key results (`03-key-results-running.md`), adversarial review (`04-review-critique.md`), source summaries. |
| `experiments/PREREGISTRATION.md` | Pre-registration of the common-mode (Section 8) and prediction (Section 9) experiments, with change log. |
| `paper/` | `paper.md` (source, v2.2), `two-clocks.pdf` (built by `build_pdf.py`, two-column), figures, `NUMBERS.md`; `archive/` holds v1 and superseded drafts. |
| `article/` | `article.md`, the companion long-form article. |

## Reproduce
```bash
uv venv .venv && uv pip install --python .venv/bin/python lifelines statsmodels numpy scipy pandas matplotlib tabulate scikit-learn
.venv/bin/python analysis/ngcc_tracker_update.py    # v2.2: NGCC tracker findings after TR2's cut-off, from the saved snapshot
.venv/bin/python analysis/ledger_merge.py
for v in "" --strict --human-only --strong --origin-submission --harmonised "--strong --harmonised" --practical; do .venv/bin/python analysis/survival.py $v; done
.venv/bin/python analysis/late_life.py            # late-life hazards, Jeffreys posteriors, fresh-replacement curve, re-estimate sensitivity
.venv/bin/python analysis/rate_ratios_78d.py      # 78-day cohort risk and rate ratios, attacker-cluster bootstrap
.venv/bin/python analysis/ledger_descriptives.py
.venv/bin/python analysis/migration_fit.py && .venv/bin/python analysis/quantum_fit.py
for z in strong_point strong_upper95 pooled_all_families; do ZC_SCENARIO=$z .venv/bin/python analysis/mosca_mc.py; done
for r in 0.2 0.5 0.7; do ZC_SCENARIO=strong_point RHO_COMMON_MODE=$r .venv/bin/python analysis/mosca_mc.py; done
.venv/bin/python analysis/robustness.py           # posterior-predictive MC, competing risks, clustered Cox, origin, quantum and migration scenarios
.venv/bin/python analysis/standardized_contrast.py # family contrast standardised for assumption novelty (Table B1); about 10 minutes
.venv/bin/python analysis/diversity.py --no-refinement   # attacker clustering (its rho values are superseded)
.venv/bin/python analysis/diversity_robust.py     # common-mode analysis used in the paper (Section 5)
.venv/bin/python analysis/predict_breaks.py
.venv/bin/python analysis/india_ci.py
.venv/bin/python analysis/provenance_extras.py      # attacker clustering, source concentration, cost coverage, frontier SE
.venv/bin/python analysis/figures.py
python3 paper/build_pdf.py   # system python with reportlab + Pillow
```

`paper/NUMBERS.md` maps every number in the paper to its output file. `notes/review-2026-12-07/TRIAGE.md` lists every objection from the simulated review of v1 and what was done about it; `data/ledger/CORRECTIONS.md` records data changes. v1 and v2.1 of the paper are kept in `paper/archive/`; what changed in v2.2 is in the paper's Appendix I.

## Not part of the release
`data/scans/`, `analysis/out/india_hosts.csv`, `analysis/out/india_mx.csv`, `.venv/` and any local working folder under `experiments/` other than `PREREGISTRATION.md` are excluded from the published artifact.

## Licence
Data: CC BY 4.0. Code: MIT. The ledger records public attacks; it contains no vulnerability details beyond what the cited sources publish.
