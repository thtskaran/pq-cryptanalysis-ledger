# Runner scripts for the estimator-history experiment

These reproduce `data/estimator/estimator_history.csv`. See `data/estimator/README.md` for the full write-up.

Layout expected by the scripts (all inside one scratch directory `$BASE`):

```
$BASE/lattice-estimator/   git clone https://github.com/malb/lattice-estimator
$BASE/lwe-estimator/       git clone https://bitbucket.org/malb/lwe-estimator.git
$BASE/scripts/             this directory's *.py / *.sh
$BASE/commits_new.tsv      output of select_commits.py (lattice-estimator)
$BASE/commits_old.tsv      output of select_commits.py (lwe-estimator)
$BASE/wt/<repo>/<commit>   per-commit checkouts (git archive), created by run_commit.sh
$BASE/results/<repo>/<commit>.json   raw results (written incrementally by run_*.py)
$BASE/logs/                per-commit container logs, runs.log
```

Steps:

```bash
docker pull sagemath/sagemath:latest sagemath/sagemath:9.3 sagemath/sagemath:8.9 sagemath/sagemath:7.6
python3 -I scripts/select_commits.py lattice-estimator 2021-10-29 commits_new.tsv
python3 -I scripts/select_commits.py lwe-estimator     2017-01-01 commits_old.tsv
DATA_DIR=/path/to/data/estimator scripts/run_all.sh 7 18000 900     # parallel jobs, container timeout s, per-estimate timeout s
python3 -I scripts/aggregate.py "$BASE" estimator_history.csv summary_tables.md
```

`run_commit.sh <new|old> <commit> <image> <container_timeout> [per_call_timeout] [param_subset]` runs a single commit, e.g.
`scripts/run_commit.sh new $(git -C lattice-estimator rev-parse HEAD) sagemath/sagemath:latest 7200 900 Kyber512`.
Inside the container the command is `sage -python -u /work/scripts/run_new.py /work/repo /work/out/<commit>.json 900`
(`run_old.py` for the old estimator). The checkout is mounted read-only; the estimator code is only ever executed inside the container.
