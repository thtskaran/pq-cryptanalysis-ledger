#!/usr/bin/env bash
# Rebuild every ledger-dependent output of the paper, in order (v2.2). From the repository root:
#     bash analysis/run_all.sh
# Takes about 45 minutes (42 on four laptop efficiency cores, 27 Dec 2026). The India scan, the quantum-frontier fit and the migration fit do not depend on the
# ledger and are not re-run here (analysis/india_ci.py, quantum_fit.py, migration_fit.py).
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-.venv/bin/python}
step() { echo "== $*"; "$@" > /dev/null; }

step $PY analysis/ngcc_tracker_update.py          # NGCC tracker findings after TR2's cut-off (from the saved snapshot)
step $PY analysis/ngcc_costs_apply.py             # coded post-attack costs of NGCC severe findings
step $PY analysis/recall_audit_apply.py            # four confirmed misses of the recall audit
step $PY analysis/census_apply.py                  # recall census and practical-break re-read (v2.3)
step $PY analysis/review_apply.py                  # GCKSign's first severe event re-dated (v2.7, from the adversarial reviews)
step $PY analysis/ledger_merge.py
for v in "" --strict --human-only --strong --origin-submission --harmonised "--strong --harmonised" --practical; do
  step $PY analysis/survival.py $v
done
step $PY analysis/late_life.py
step $PY analysis/rate_ratios_78d.py
step $PY analysis/ledger_descriptives.py
for z in strong_point strong_upper95 pooled_all_families; do echo "== mosca_mc $z"; ZC_SCENARIO=$z $PY analysis/mosca_mc.py > /dev/null; done
for r in 0.2 0.5 0.7; do echo "== mosca_mc rho $r"; ZC_SCENARIO=strong_point RHO_COMMON_MODE=$r $PY analysis/mosca_mc.py > /dev/null; done
step $PY analysis/robustness.py
step $PY analysis/diversity.py --no-refinement
step $PY analysis/diversity_robust.py
step $PY analysis/predict_breaks.py
step $PY analysis/provenance_extras.py
step $PY analysis/standardized_contrast.py        # Table B1 (about 10 minutes)
step $PY analysis/strong_definition_sensitivity.py
step $PY analysis/extended_window.py
step $PY analysis/maturity_standardised_cohorts.py
# pre-registered analyses of the search after v2.3 (notes/breakthrough-search/LOG.md); about 30 minutes of bootstrap
step $PY analysis/level_of_excess.py              # attempt 1: level of the AI-era excess
step $PY analysis/second_strike.py                # attempts 2 and 3: recurrence of severe results
step $PY analysis/proof_by_level.py               # attempt 5: what a claimed security proof predicts
step $PY analysis/proof_recode_check.py           # blind re-coding of the proof feature
step $PY analysis/top_set.py                      # attempt 4: fate of the largest parameter set
step $PY analysis/competitions_final.py           # attempt 6: merge the two coding passes of three earlier competitions
step $PY analysis/outside_baseline.py             # attempt 6: NGCC against SHA-3 2008, CAESAR 2014 and NIST lightweight 2019
step $PY analysis/stated_reduction.py             # attempt 7: stated full-scheme reduction against core breaks (2,000 bootstrap fits, about 15 min)
step $PY analysis/competition_range.py          # attempt 8: NGCC against nine human-era competitions, competition as the unit
step $PY analysis/core_by_family.py             # exploratory (v2.6): core breaks by design family (1,000 bootstrap fits)
# analysis/known_technique_units.py wrote data/ledger/known_technique/units.csv once, at registration (commit 449f977);
# it is not re-run, because the coding of attempt 9 is tied to the first events of the ledger as it stood then.
step $PY analysis/known_technique.py            # attempt 9: were most first severe results obtained with known techniques?
step $PY analysis/attack_record.py              # attempt 10: does a design team with a prior attack record get broken less?
step $PY analysis/replay_score.py               # attempt 11: does the risk score rank the candidates an independent AI replay beat?
step $PY analysis/figures.py
echo "done; build the PDF with: python3 paper/build_pdf.py"
