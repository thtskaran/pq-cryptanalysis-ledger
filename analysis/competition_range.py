#!/usr/bin/env python3
"""With competitions as the unit, is NGCC's 78-day risk out of the human-era range?
(pre-registered: notes/breakthrough-search/PREREG_08_competition_range.md)

New data: data/ledger/competitions2/ (AES 1998, eSTREAM 2005, PHC 2014; two coding passes and a third reading of
their disagreements), merged here into final.csv. The six earlier human-era cohorts come from attempt 6
(data/ledger/competitions/final.csv) and from the ledger.
Output: analysis/out/competition_range.md, .json; data/ledger/competitions2/final.csv
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outside_baseline as ob  # noqa: E402

DIR2 = os.environ.get("COMPETITIONS2_DIR") or os.path.join(ob.LED, "competitions2")
OUT = os.environ.get("COMPETITIONS2_OUT") or ob.OUT   # both overridable only for the dry run on synthetic codes
W, B, SEED = 78, 20000, 20270108
ALPHA = 0.05 / 8
NEW = ["AES 1998", "eSTREAM 2005", "PHC 2014"]
DEADLINE = {"SHA-3 2008": "2008-10-31", "eSTREAM 2005": "2005-04-29", "PHC 2014": "2014-03-31"}
KEY = ["competition", "candidate"]


def read2(pattern):
    fs = sorted(glob.glob(os.path.join(DIR2, pattern)))
    if not fs:
        return None
    D = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True)
    D["candidate"] = D["candidate"].str.strip()
    return D


def merge(A, Bc):
    """Agreement on 'severe within 78 days' keeps pass A's row (the earlier severe date if the passes differ by a
    week or less); a disagreement takes the row of adjudication*.csv; t0 per competition is t0.csv if present."""
    J = read2("adjudication*.csv")
    J = J.set_index(KEY) if J is not None else pd.DataFrame()
    tpath = os.path.join(DIR2, "t0.csv")
    T0 = pd.read_csv(tpath, dtype=str).set_index("competition")["t0"].to_dict() if os.path.exists(tpath) else {}
    a, b = ob.prepare(A).set_index(KEY), ob.prepare(Bc).set_index(KEY)
    cols = [c for c in A.columns if c not in KEY]
    rows, pending, other = [], [], []
    for k in a.index:
        if k in J.index:
            r = {c: J.loc[k, c] for c in cols if c in J.columns}
            r["decided_by"] = "third reading"
        elif k not in b.index:
            r = {c: a.loc[k, c] for c in cols}
            r["decided_by"] = "pass A only"
        elif bool(a.loc[k, "ew"]) != bool(b.loc[k, "ew"]):
            pending.append(k)
            continue
        else:
            r = {c: a.loc[k, c] for c in cols}
            r["decided_by"] = "both passes agree"
            da, db = pd.to_datetime(a.loc[k, "first_severe_date"], errors="coerce"), pd.to_datetime(b.loc[k, "first_severe_date"], errors="coerce")
            if pd.notna(da) != pd.notna(db) or (pd.notna(da) and abs((da - db).days) > 7):
                other.append(k)
                r["decided_by"] = "both passes agree on 78 days; they differ on the later record"
            elif pd.notna(da) and db < da:
                for c in ("first_severe_date", "first_severe_class", "first_severe_authors", "attacker_group", "first_severe_source", "basis"):
                    r[c] = b.loc[k, c]
                r["decided_by"] = "both passes agree (earlier date, pass B)"
        if k[0] in T0:
            r["t0"] = T0[k[0]]
        rows.append({"competition": k[0], "candidate": k[1], **r})
    return pd.DataFrame(rows), pending, other


def logit(e, n):
    p = (e + 0.5) / (n + 1.0)
    return float(np.log(p / (1 - p)))


def cp(e, n, level=0.95):
    a = (1 - level) / 2
    lo = 0.0 if e == 0 else stats.beta.ppf(a, e, n - e + 1)
    hi = 1.0 if e == n else stats.beta.ppf(1 - a, e + 1, n - e)
    return [float(lo), float(hi)]


def var_boot(N, scale):
    rng = np.random.default_rng(SEED)
    cl = N["cl"].values
    u = sorted(set(cl))
    M = np.array([[N.loc[cl == c, "ew"].sum(), (cl == c).sum()] for c in u], dtype=float)
    Sx = M[rng.integers(0, len(M), size=(B, len(M)))].sum(1)
    if scale == "logit":
        x = np.log((Sx[:, 0] + 0.5) / (Sx[:, 1] - Sx[:, 0] + 0.5))
    else:
        x = Sx[:, 0] / Sx[:, 1]
    return float(np.var(x, ddof=1))


def tstat(cohorts, N, scale="logit"):
    """cohorts: {name: (events, n)}; N: NGCC frame with ew and cl."""
    e, n = int(N["ew"].sum()), len(N)
    if scale == "logit":
        x = np.array([logit(*v) for v in cohorts.values()])
        xn = logit(e, n)
    else:
        x = np.array([v[0] / v[1] for v in cohorts.values()])
        xn = e / n
    k = len(x)
    s = float(np.std(x, ddof=1))
    vn = var_boot(N, scale)
    T = (xn - x.mean()) / np.sqrt(s * s * (1 + 1 / k) + vn)
    p = float(2 * stats.t.sf(abs(T), k - 1))
    return {"k": k, "ngcc": f"{e}/{n}", "x_ngcc": float(xn), "mean": float(x.mean()), "sd": s, "v_ngcc": vn, "T": float(T), "df": k - 1, "p": p}


def main():
    A, Bc = read2("coder_a_*.csv"), read2("coder_b_*.csv")
    md = ["# NGCC against nine human-era competitions, with the competition as the unit (pre-registration 08)", ""]
    res = {}

    def done():
        open(os.path.join(OUT, "competition_range.md"), "w").write("\n".join(md) + "\n")
        json.dump(res, open(os.path.join(OUT, "competition_range.json"), "w"), indent=1)
        print("\n".join(md))

    if A is None or Bc is None:
        md.append("Both coding passes are not yet present; nothing computed.")
        return done()
    a, b = ob.prepare(A).set_index(KEY), ob.prepare(Bc).set_index(KEY)
    common = [i for i in a.index if i in b.index]
    po, kap = ob.kappa(a.loc[common, "ew"].astype(int), b.loc[common, "ew"].astype(int))
    res["agreement"] = {"units": len(common), "raw": po, "kappa": kap}
    md += [f"Two coding passes, {len(common)} candidates in both. Agreement on 'severe within {W} days': {po:.2f}, Cohen's kappa {kap:.2f} (bar 0.60).", "",
           "By competition (agree / coded): " + ", ".join(
               f"{c} {int((a.loc[[i for i in common if i[0] == c], 'ew'] == b.loc[[i for i in common if i[0] == c], 'ew']).sum())}/{sum(1 for i in common if i[0] == c)}"
               for c in NEW) + ".", ""]
    F, pending, other = merge(A, Bc)
    if pending:
        md += [f"{len(pending)} disagreements on 'severe within {W} days' await a third reading: " + "; ".join(f"{c} / {x}" for c, x in pending) + ".", "",
               "The pre-registered test is not run until they are settled."]
        res["pending"] = [list(k) for k in pending]
        return done()
    F.to_csv(os.path.join(DIR2, "final.csv"), index=False)
    D2 = ob.prepare(F)
    undated = D2[D2["first_severe_date"].isin(["unknown", ""])]
    dropped = [c for c in NEW if (undated["competition"] == c).sum() > 0.10 * (D2["competition"] == c).sum()]
    md += [f"Merged codes: {len(F)} candidates; decided by: " + ", ".join(f"{u} {v}" for u, v in F["decided_by"].value_counts().items()) + ". "
           f"Candidates on whose later record the passes differ (no effect on the 78-day code): {len(other)}. "
           f"Severe results that could not be dated to the day: {len(undated)}"
           + (f"; left out of the primary test for that reason: {', '.join(dropped)}" if dropped else "") + ".", ""]
    D1 = ob.prepare(pd.read_csv(os.path.join(ob.DIR, "final.csv"), dtype=str, keep_default_na=False))
    L = ob.ledger_cohorts()
    T = L["all"]
    ks = T[T["type"].isin(["KEM", "SIG"])]
    ngcc_ks = ks[ks["competition"] == "NGCC"]
    ngcc_hash = T[(T["competition"] == "NGCC") & (T["type"] == "HASH")]
    ngcc_all = pd.concat([ngcc_ks, ngcc_hash], ignore_index=True)
    human = {}
    frames = {}
    for c in ob.COMPS:
        frames[c] = D1[D1["competition"] == c]
    for label, comp in (("NIST PQC 2017", "NIST-PQC"), ("KpqC 2022", "KpqC"), ("NIST additional signatures 2023", "NIST-ADDSIG")):
        frames[label] = ks[ks["competition"] == comp]
    for c in NEW:
        if c not in dropped:
            frames[c] = D2[D2["competition"] == c]
    for c, d in frames.items():
        human[c] = (int(d["ew"].sum()), len(d))
    order = sorted(human, key=lambda c: human[c][0] / human[c][1])
    md += ["## 78-day risk of a first severe result, by competition", "",
           "| competition | candidates | severe within 78 days | risk | exact 95% | run breaks |", "|---|---:|---:|---:|---|---:|"]
    P = L["practical"]
    for c in order:
        e, n = human[c]
        d = frames[c]
        pr = int(d["ew_practical"].sum()) if "ew_practical" in d.columns else int(P[P["scheme_id"].isin(d["scheme_id"])]["ew"].sum())
        ci = cp(e, n)
        md.append(f"| {c} | {n} | {e} | {e / n:.2f} | [{ci[0]:.2f}, {ci[1]:.2f}] | {pr} |")
    e, n = int(ngcc_all["ew"].sum()), len(ngcc_all)
    md += [f"| **NGCC 2026, all first-round candidates** | {n} | {e} | {e / n:.2f} | | |",
           f"| NGCC 2026, key encapsulation, key exchange and signature | {len(ngcc_ks)} | {int(ngcc_ks['ew'].sum())} | {ngcc_ks['ew'].mean():.2f} | | |",
           f"| NGCC 2026, hash functions | {len(ngcc_hash)} | {int(ngcc_hash['ew'].sum())} | {ngcc_hash['ew'].mean():.2f} | | |", ""]
    risks = np.array([human[c][0] / human[c][1] for c in order])
    res["human"] = {c: {"events": human[c][0], "n": human[c][1], "risk": human[c][0] / human[c][1]} for c in order}
    res["human_summary"] = {"k": len(risks), "mean": float(risks.mean()), "sd": float(risks.std(ddof=1)), "min": float(risks.min()), "max": float(risks.max()),
                            "rank_of_NIST_2017_from_lowest": order.index("NIST PQC 2017") + 1}
    md += [f"Human-era competitions: {len(risks)}; mean risk {risks.mean():.2f}, standard deviation {risks.std(ddof=1):.2f}, range {risks.min():.2f} to "
           f"{risks.max():.2f}. NIST PQC 2017 is number {order.index('NIST PQC 2017') + 1} from the lowest.", ""]
    prim = tstat(human, ngcc_all)
    top = max(risks)
    if prim["p"] < ALPHA and prim["T"] > 0:
        verdict = "OUT OF RANGE"
    elif prim["p"] > 0.20 or e / n <= top:
        verdict = "INSIDE THE RANGE"
    else:
        verdict = "INCONCLUSIVE"
    res["primary"] = {**prim, "verdict": verdict, "alpha": ALPHA}
    md += ["## Primary: NGCC (all 119) against the human-era competitions, logit scale", "",
           f"logit of NGCC's risk {prim['x_ngcc']:.2f}; human-era mean {prim['mean']:.2f}, standard deviation {prim['sd']:.2f} (k = {prim['k']}); "
           f"attacker-cluster variance of NGCC's logit {prim['v_ngcc']:.3f}. **T = {prim['T']:.2f} on {prim['df']} degrees of freedom, two-sided "
           f"p = {prim['p']:.4f}** (needed: below {ALPHA:.5f}).", "", f"**Pre-registered verdict: {verdict}.**", "",
           "## Secondary (descriptive)", "", "| variant | k | NGCC | T | df | p |", "|---|---:|---|---:|---:|---:|"]
    sec = {"raw scale": tstat(human, ngcc_all, "raw"),
           "NGCC key encapsulation, key exchange and signature only (84)": tstat(human, ngcc_ks),
           "the same, raw scale": tstat(human, ngcc_ks, "raw")}
    alt = dict(human)
    for c, dl in DEADLINE.items():
        if c in frames:
            d = frames[c]
            dd = (pd.to_datetime(d["first_severe_date"], errors="coerce") - pd.Timestamp(dl)).dt.days
            alt[c] = (int((dd.notna() & (dd <= W)).sum()), len(d))
    sec["clock of SHA-3, eSTREAM and PHC started at the submission deadline"] = tstat(alt, ngcc_all)
    res["deadline_clock"] = {c: {"events": alt[c][0], "n": alt[c][1]} for c in DEADLINE if c in alt}
    for c in order:
        sec[f"without {c}"] = tstat({x: v for x, v in human.items() if x != c}, ngcc_all)
    sym = {c: human[c] for c in human if c in ob.COMPS + NEW}
    sec["symmetric competitions only, against NGCC's hash track"] = tstat(sym, ngcc_hash)
    for nm, r in sec.items():
        md.append(f"| {nm} | {r['k']} | {r['ngcc']} | {r['T']:.2f} | {r['df']} | {r['p']:.4f} |")
    res["secondary"] = sec
    md += ["", "With the clock started at the submission deadline: " + ", ".join(f"{c} {alt[c][0]}/{alt[c][1]}" for c in DEADLINE if c in alt) + ".", ""]
    pooled = pd.concat([d.assign(cl=d["cl"].astype(str)) for d in frames.values()], ignore_index=True)
    r = ob.compare(ngcc_all, pooled)
    r2 = ob.compare(ngcc_ks, pooled)
    res["pooled"] = {"ngcc_all": r, "ngcc_ks": r2}
    md += ["## Pooled over candidates (as in attempt 6)", "",
           "| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |", "|---|---|---|---:|---|---|---|---|",
           "| NGCC, all 119 / all human-era candidates " + ob.fmt(r), "| NGCC, 84 / all human-era candidates " + ob.fmt(r2), ""]
    done()


if __name__ == "__main__":
    main()
