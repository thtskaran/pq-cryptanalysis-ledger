#!/bin/bash
# usage: run_commit.sh <new|old> <commit> <image> <container_timeout_s> [per_call_timeout_s] [param_subset]
# Checks the commit out into wt/<repo>/<commit> and runs the matching run_*.py inside the Sage container.
set -u
repo=$1; commit=$2; image=$3; ctmo=$4; ptmo=${5:-900}; subset=${6:-}
BASE=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
case $repo in new) src=$BASE/lattice-estimator;; old) src=$BASE/lwe-estimator;; *) echo bad repo; exit 2;; esac
WT=$BASE/wt/$repo/$commit
if [ ! -e "$WT/.git" ] && [ ! -e "$WT/estimator.py" ]; then
  mkdir -p "$WT" && git -C "$src" archive "$commit" | tar -x -C "$WT" || { echo "archive failed $commit"; exit 3; }
fi
OUTD=$BASE/results/$repo; LOGD=$BASE/logs/$repo; mkdir -p "$OUTD" "$LOGD"
name=est_${repo}_${commit:0:12}_$$
docker rm -f "$name" >/dev/null 2>&1
timeout -s KILL "$ctmo" docker run --rm --name "$name" --cpus 2 --memory 3g \
  -e MODELS="${MODELS:-}" \
  -v "$WT":/work/repo:ro -v "$BASE/scripts":/work/scripts:ro -v "$OUTD":/work/out \
  --entrypoint sage "$image" -python -u /work/scripts/run_$repo.py /work/repo /work/out/$commit.json "$ptmo" $subset \
  > "$LOGD/$commit.log" 2>&1
rc=$?
docker rm -f "$name" >/dev/null 2>&1
echo "$repo $commit image=$image rc=$rc" >> "$BASE/logs/runs.log"
echo "$repo $commit rc=$rc"
