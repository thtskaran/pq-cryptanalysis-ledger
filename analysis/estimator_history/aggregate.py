#!/usr/bin/env python3
"""aggregate.py <scratch_estimator_dir> <out_csv> <out_summary_md>
Merges results/{new,old}/*.json with commits_{new,old}.tsv into one CSV and a per-year min table."""
import json, sys, os, csv, glob, collections
base, out_csv, out_md = sys.argv[1:4]
IMAGES = json.load(open(os.path.join(base, "images.json"))) if os.path.exists(os.path.join(base, "images.json")) else {}
rows = []
for repo, tsv in (("lattice-estimator", "commits_new.tsv"), ("lwe-estimator", "commits_old.tsv")):
    short = "new" if repo == "lattice-estimator" else "old"
    commits = {}
    for line in open(os.path.join(base, tsv)):
        h, d, kind, subj = line.rstrip("\n").split("\t", 3)
        commits[h] = (d, kind, subj)
    for h, (d, kind, subj) in commits.items():
        fn = os.path.join(base, "results", short, h + ".json")
        if not os.path.exists(fn):
            rows.append(dict(repo=repo, commit=h, commit_date=d, selection=kind, commit_subject=subj, param_set="", cost_model="",
                             attack="", log2_rop="", beta="", d="", sage_image="", notes="no result file (container failed/timed out before first dump)"))
            continue
        data = json.load(open(fn))
        meta = data.get("meta", {})
        img = meta.get("sage_version", "")
        recs = data.get("records", [])
        if not recs:
            rows.append(dict(repo=repo, commit=h, commit_date=d, selection=kind, commit_subject=subj, param_set="", cost_model="",
                             attack="", log2_rop="", beta="", d="", sage_image=img, notes="empty result"))
        for r in recs:
            if "failure" in r:
                rows.append(dict(repo=repo, commit=h, commit_date=d, selection=kind, commit_subject=subj,
                                 param_set=r.get("param_set", ""), cost_model=r.get("cost_model", ""), attack=r.get("attack", ""),
                                 log2_rop="", beta="", d="", sage_image=img, notes="FAILURE[%s]: %s" % (r.get("stage"), r["failure"][:300])))
            else:
                rows.append(dict(repo=repo, commit=h, commit_date=d, selection=kind, commit_subject=subj,
                                 param_set=r["param_set"], cost_model=r["cost_model"], attack=r["attack"],
                                 log2_rop="" if r["log2_rop"] is None else round(r["log2_rop"], 2), beta=r.get("beta", ""), d=r.get("d", ""),
                                 sage_image=img, notes="route=%s; seconds=%s" % (r.get("route"), r.get("seconds"))))
rows.sort(key=lambda r: (r["repo"], r["commit_date"], r["commit"], r["param_set"], r["cost_model"], r["attack"]))
cols = ["repo", "commit", "commit_date", "selection", "commit_subject", "param_set", "cost_model", "attack", "log2_rop", "beta", "d", "sage_image", "notes"]
with open(out_csv, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
# per (repo, year, param_set, cost_model): min over attacks and commits of log2_rop
best = {}
for r in rows:
    if r["log2_rop"] == "":
        continue
    key = (r["repo"], r["commit_date"][:4], r["param_set"], r["cost_model"])
    cur = best.get(key)
    if cur is None or r["log2_rop"] < cur[0]:
        best[key] = (r["log2_rop"], r["attack"], r["commit"][:9], r["commit_date"], r["beta"])
# min over commits within a year (lowest estimate that year); also per-commit min
lines = ["| repo | year | param set | cost model | min log2 rop | attack | commit | beta |", "|---|---|---|---|---|---|---|---|"]
for key in sorted(best):
    v = best[key]
    lines.append("| %s | %s | %s | %s | %.1f | %s | %s (%s) | %s |" % (key[0], key[1], key[2], key[3], v[0], v[1], v[2], v[3], v[4]))
percommit = collections.OrderedDict()
for r in rows:
    if r["log2_rop"] == "":
        continue
    key = (r["repo"], r["commit_date"], r["commit"][:9], r["param_set"], r["cost_model"])
    cur = percommit.get(key)
    if cur is None or r["log2_rop"] < cur[0]:
        percommit[key] = (r["log2_rop"], r["attack"], r["beta"])
lines2 = ["| repo | commit_date | commit | param set | cost model | min log2 rop | attack | beta |", "|---|---|---|---|---|---|---|---|"]
for key in sorted(percommit):
    v = percommit[key]
    lines2.append("| %s | %s | %s | %s | %s | %.1f | %s | %s |" % (key + (v[0], v[1], v[2])))
with open(out_md, "w") as f:
    f.write("## Min log2(rop) per repo / year / parameter set / cost model (min over attacks and over commits in that year)\n\n")
    f.write("\n".join(lines) + "\n\n## Min over attacks per commit\n\n" + "\n".join(lines2) + "\n")
nres = sum(1 for r in rows if r["log2_rop"] != ""); nfail = sum(1 for r in rows if r["notes"].startswith("FAILURE") or r["notes"].startswith("no result"))
print("rows", len(rows), "results", nres, "failures", nfail)
