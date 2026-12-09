#!/bin/bash
# Driver: runs every selected commit of both repos in Sage containers (parallel), aggregating partial results
# into the data directory after every finished job.  Re-runnable: finished commits (DONE in log) are skipped.
#   usage: run_all.sh [parallel_jobs] [container_timeout_s] [per_call_timeout_s]
set -u
P=${1:-7}; CTMO=${2:-18000}; PTMO=${3:-900}
BASE=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
DATA=${DATA_DIR:-/home/karan/Documents/post-quantum-crypto/data/estimator}
mkdir -p "$DATA" "$BASE/results/new" "$BASE/results/old" "$BASE/logs/new" "$BASE/logs/old"; chmod 777 "$BASE"/results/* "$BASE"/logs/*
jobs=$BASE/jobs.txt; : > "$jobs"
# old estimator: before 2017-07-07 ('import fix for Sage 8.0') -> Sage 7.6; Python-2 era before the 2020-01-23 py3 port -> Sage 8.9 (py2.7); later -> Sage 9.3 (py3)
# (commits already DONE or currently running in a container are skipped, so the driver is safe to re-launch)
while IFS=$'\t' read -r h d kind subj; do
  if [[ "$d" < "2017-07-07" ]]; then img=sagemath/sagemath:7.6; elif [[ "$d" < "2020-01-23" ]]; then img=sagemath/sagemath:8.9; else img=sagemath/sagemath:9.3; fi
  grep -qs "^DONE" "$BASE/logs/old/$h.log" || [ -n "$(docker ps -q --filter name=est_old_${h:0:12})" ] || echo "old $h $img" >> "$jobs"
done < "$BASE/commits_old.tsv"
while IFS=$'\t' read -r h d kind subj; do
  grep -qs "^DONE" "$BASE/logs/new/$h.log" || [ -n "$(docker ps -q --filter name=est_new_${h:0:12})" ] || echo "new $h sagemath/sagemath:latest" >> "$jobs"
done < "$BASE/commits_new.tsv"
echo "$(wc -l < "$jobs") jobs, parallel=$P"
export BASE DATA CTMO PTMO
run_job() {
  "$BASE/scripts/run_commit.sh" $1 $2 $3 "$CTMO" "$PTMO"
  flock "$BASE/.agg.lock" python3 -I "$BASE/scripts/aggregate.py" "$BASE" "$DATA/estimator_history.csv" "$DATA/summary_tables.md" >> "$BASE/logs/aggregate.log" 2>&1
}
export -f run_job
xargs -a "$jobs" -L1 -P "$P" bash -c 'run_job $0 $1 $2'
flock "$BASE/.agg.lock" python3 -I "$BASE/scripts/aggregate.py" "$BASE" "$DATA/estimator_history.csv" "$DATA/summary_tables.md"
echo ALL-DONE
