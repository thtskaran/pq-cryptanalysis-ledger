#!/usr/bin/env python3
"""select_commits.py <git_repo_dir> <start_date YYYY-MM-DD> <out.tsv>
Picks: first first-parent commit (by committer date) on/after each quarter start, plus commits whose message
matches the keyword regex (at most one per calendar month: the latest). Output: TSV  commit<TAB>date<TAB>kind<TAB>subject."""
import subprocess, sys, re, datetime, collections
repo, start, out = sys.argv[1], sys.argv[2], sys.argv[3]
KEYS = re.compile(r"kyber|dual|matzov|siev|cost.?model|g6k|list.?decod|guo|johansson", re.I)
def log(extra):
    txt = subprocess.run(["git", "-C", repo, "log", "--format=%H%x09%cd%x09%s", "--date=short"] + extra,
                         capture_output=True, text=True, check=True).stdout
    rows = [l.split("\t", 2) for l in txt.splitlines() if l.strip()]
    return sorted(rows, key=lambda r: r[1])
main = [r for r in log(["--first-parent"]) if r[1] >= start]
allc = [r for r in log([]) if r[1] >= start]
chosen = collections.OrderedDict()
y0 = int(start[:4]); today = datetime.date.today()
for y in range(y0, today.year + 1):
    for mth in (1, 4, 7, 10):
        qs = "%d-%02d-01" % (y, mth)
        if qs > today.isoformat():
            break
        cand = [r for r in main if r[1] >= qs]
        if cand:
            h, d, s = cand[0]
            if h not in chosen:
                chosen[h] = (d, "quarter:%dQ%d" % (y, (mth - 1) // 3 + 1), s)
bymonth = {}
for h, d, s in allc:
    if KEYS.search(s) and not s.lower().startswith("merge branch"):
        bymonth[d[:7]] = (h, d, s)       # sorted ascending -> keeps the latest in month
for h, d, s in bymonth.values():
    if h in chosen:
        chosen[h] = (d, chosen[h][1] + "+keyword", s)
    else:
        chosen[h] = (d, "keyword", s)
# HEAD always
h, d, s = main[-1]
if h not in chosen:
    chosen[h] = (d, "head", s)
rows = sorted(chosen.items(), key=lambda kv: kv[1][0])
with open(out, "w") as f:
    for h, (d, kind, s) in rows:
        f.write("%s\t%s\t%s\t%s\n" % (h, d, kind, s.replace("\t", " ")))
print(len(rows), "commits ->", out)
