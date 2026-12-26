#!/usr/bin/env python3
"""Is the AI-era early break rate out of range for a human-era open competition?
(pre-registered: notes/breakthrough-search/PREREG_06_outside_baseline.md)

Reads the first-severe-result coding of three earlier competitions (data/ledger/competitions/: coder_a_*.csv,
coder_b_*.csv and the adjudicated final.csv) and compares the 78-day risk of a first severe result with NGCC's.
Output: analysis/out/outside_baseline.md, .json
"""
import glob
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rate_ratios_78d as rr  # noqa: E402
import survival as sv         # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
DIR = os.path.join(LED, "competitions")
OUT = os.path.join(ROOT, "analysis", "out")
W, B, SEED = 78, 20000, 20261231
Z = {0.95: 1.959964, 0.9917: 2.638257}   # two-sided normal quantiles (0.05 and 0.05/6)
COMPS = ["SHA-3 2008", "CAESAR 2014", "NIST LWC 2019"]


def read(prefix):
    files = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not files:
        return None
    D = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in files], ignore_index=True)
    D["candidate"] = D["candidate"].str.strip()
    return D


def days(D, col):
    d = pd.to_datetime(D[col], errors="coerce")
    return (d - pd.to_datetime(D["t0"], errors="coerce")).dt.days


def prepare(D):
    D = D.copy()
    D["sev_day"] = days(D, "first_severe_date")
    D["weak_day"] = days(D, "first_weak_date")
    D["ew"] = D["sev_day"].notna() & (D["sev_day"] <= W)
    D["ew_practical"] = D["ew"] & (D["first_severe_class"] == "break-practical")
    any_day = D[["sev_day", "weak_day"]].min(axis=1)
    D["ew_weak"] = any_day.notna() & (any_day <= W)
    D["e365"] = D["sev_day"].notna() & (D["sev_day"] <= 365)
    D["cl"] = np.where(D["ew"], D["attacker_group"].str.replace(r"\d{4}$", "", regex=True).str.strip().replace("", np.nan), np.nan)
    D["cl"] = D["cl"].fillna(D["competition"] + ":" + D["candidate"])
    return D


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in set(x) | set(y))
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))


def katz(e1, n1, e2, n2, level):
    if e1 == 0 or e2 == 0:
        return None
    r = (e1 / n1) / (e2 / n2)
    se = np.sqrt(1 / e1 - 1 / n1 + 1 / e2 - 1 / n2)
    return [float(r * np.exp(-Z[level] * se)), float(r * np.exp(Z[level] * se))]


def boot(M, level, seed=SEED):
    """M: rows = clusters, columns = events A, n A, events B, n B. Percentile interval of (eA/nA)/(eB/nB)."""
    rng = np.random.default_rng(seed)
    S = M[rng.integers(0, len(M), size=(B, len(M)))].sum(1)
    ok = (S[:, 0] > 0) & (S[:, 1] > 0) & (S[:, 2] > 0) & (S[:, 3] > 0)
    x = (S[ok, 0] / S[ok, 1]) / (S[ok, 2] / S[ok, 3])
    a = (1 - level) / 2
    return [float(np.percentile(x, 100 * a)), float(np.percentile(x, 100 * (1 - a)))], float(1 - ok.mean())


def compare(A, B_, col="ew"):
    """Risk ratio A / B with Katz and cluster-bootstrap intervals. A and B_ have columns `col` and `cl`."""
    e1, n1, e2, n2 = int(A[col].sum()), len(A), int(B_[col].sum()), len(B_)
    out = {"a": f"{e1}/{n1}", "b": f"{e2}/{n2}", "risk_a": e1 / n1, "risk_b": e2 / n2}
    if e1 == 0 or e2 == 0:
        out["rr"] = None
        return out
    cl = sorted(set(A["cl"]) | set(B_["cl"]))
    pos = {c: i for i, c in enumerate(cl)}
    M = np.zeros((len(cl), 4))
    for c, v in zip(A["cl"], A[col]):
        M[pos[c], 0] += v
        M[pos[c], 1] += 1
    for c, v in zip(B_["cl"], B_[col]):
        M[pos[c], 2] += v
        M[pos[c], 3] += 1
    out["rr"] = (e1 / n1) / (e2 / n2)
    for lv, tag in ((0.95, "95"), (0.9917, "9917")):
        out["katz" + tag] = katz(e1, n1, e2, n2, lv)
        out["boot" + tag], out["dropped"] = boot(M, lv)
    return out


def fmt(r):
    if r.get("rr") is None:
        return f"| {r['a']} | {r['b']} | n/a | | | | |"
    f = lambda x: f"[{x[0]:.2f}, {x[1]:.2f}]"  # noqa: E731
    return (f"| {r['a']} ({r['risk_a']:.2f}) | {r['b']} ({r['risk_b']:.2f}) | {r['rr']:.2f} | {f(r['katz95'])} | {f(r['boot95'])} | "
            f"{f(r['katz9917'])} | {f(r['boot9917'])} |")


def ledger_cohorts():
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    cm = rr.cluster_map()
    out = {}
    for name, kw in (("all", {}), ("practical", {"practical": True})):
        T = sv.build_table(S, A, **kw)
        T["ew"] = T["event"] & (T["T_days"] <= W)
        T["e365"] = T["event"] & (T["T_days"] <= 365)
        T["cl"] = np.where(T["ew"], T["scheme_id"].map(cm).fillna(T["scheme_id"]), T["scheme_id"])
        out[name] = T
    return out


def main():
    A_, B_ = read("coder_a"), read("coder_b")
    fpath = os.path.join(DIR, "final.csv")
    final = pd.read_csv(fpath, dtype=str, keep_default_na=False) if os.path.exists(fpath) else None
    md = ["# The AI-era early break rate against three human-era competitions (pre-registration 06)", ""]
    res = {}
    kap = None
    if A_ is not None and B_ is not None:
        a, b = prepare(A_).set_index(["competition", "candidate"]), prepare(B_).set_index(["competition", "candidate"])
        common = [i for i in a.index if i in b.index]
        po, kap = kappa(a.loc[common, "ew"].astype(int), b.loc[common, "ew"].astype(int))
        res["agreement"] = {"units": len(common), "raw": po, "kappa": kap}
        md += [f"Two coding passes, {len(common)} candidates in both. Agreement on 'severe within {W} days': {po:.2f}, Cohen's kappa {kap:.2f}.", "",
               "By competition (agree / coded): " + ", ".join(
                   f"{c} {int((a.loc[[i for i in common if i[0] == c], 'ew'] == b.loc[[i for i in common if i[0] == c], 'ew']).sum())}/{sum(1 for i in common if i[0] == c)}"
                   for c in COMPS) + ".", ""]
    D = final if final is not None else A_
    source = "adjudicated codes (final.csv)" if final is not None else "pass A only (no second pass or adjudication yet)"
    D = prepare(D)
    L = ledger_cohorts()
    T = L["all"]
    ks = T[T["type"].isin(["KEM", "SIG"])]
    ngcc, nist = ks[ks["competition"] == "NGCC"], ks[ks["competition"] == "NIST-PQC"]
    ngcc_hash = T[(T["competition"] == "NGCC") & (T["type"] == "HASH")]
    md += [f"Codes used: {source}. Candidates: " + ", ".join(f"{c} {int((D.competition == c).sum())}" for c in COMPS) + ".", "",
           "## Risk of a first severe result within 78 days of public release", "",
           "| cohort | era | candidates | with a severe result within 78 days | risk | of which run breaks |", "|---|---|---:|---:|---:|---:|"]
    cohorts = {}
    for c in COMPS:
        d = D[D["competition"] == c]
        cohorts[c] = d
        md.append(f"| {c} | human | {len(d)} | {int(d.ew.sum())} | {d.ew.mean():.2f} | {int(d.ew_practical.sum())} |")
    P = L["practical"]
    for label, comp in (("NIST PQC 2017", "NIST-PQC"), ("KpqC 2022", "KpqC"), ("NIST additional signatures 2023", "NIST-ADDSIG"), ("NGCC 2026 (KEM and signature)", "NGCC")):
        d = ks[ks["competition"] == comp]
        p = P[(P["competition"] == comp) & P["type"].isin(["KEM", "SIG"])]
        md.append(f"| {label} | {'AI' if comp == 'NGCC' else 'human'} | {len(d)} | {int(d.ew.sum())} | {d.ew.mean():.2f} | {int(p.ew.sum())} |")
    ph = P[(P["competition"] == "NGCC") & (P["type"] == "HASH")]
    md += [f"| NGCC 2026 (hash functions) | AI | {len(ngcc_hash)} | {int(ngcc_hash.ew.sum())} | {ngcc_hash.ew.mean():.2f} | {int(ph.ew.sum())} |", ""]
    pooled = D[D["competition"].isin(COMPS)]
    prim = compare(ngcc, pooled)
    each = {c: compare(ngcc, cohorts[c]) for c in COMPS}
    above_each = all(ngcc.ew.mean() > cohorts[c].ew.mean() for c in COMPS)
    some_at_or_above = any(cohorts[c].ew.mean() >= ngcc.ew.mean() for c in COMPS)
    if final is None:
        verdict = "NOT YET (one pass only; the pre-registered procedure needs two passes and adjudication)"
    elif kap is not None and kap < 0.6:
        verdict = "INCONCLUSIVE (coding agreement below kappa 0.6)"
    elif some_at_or_above:
        verdict = "NOT OUT OF RANGE (a human-era competition has a 78-day risk at or above NGCC's)"
    elif prim.get("rr") and prim["katz9917"][0] > 1 and prim["boot9917"][0] > 1 and above_each:
        verdict = "YES, OUT OF RANGE"
    elif prim.get("rr") and prim["katz9917"][1] < 1 and prim["boot9917"][1] < 1:
        verdict = "REVERSE"
    else:
        verdict = "INCONCLUSIVE"
    res["primary"] = {**prim, "verdict": verdict, "above_each": above_each}
    head = ["| comparison | A | B | risk ratio A/B | Katz 95% | cluster 95% | Katz 99.17% | cluster 99.17% |", "|---|---|---|---:|---|---|---|---|"]
    md += ["## Primary: NGCC (KEM and signature candidates) against the three competitions pooled", ""] + head
    md += ["| NGCC / pooled three " + fmt(prim), "",
           f"**Pre-registered verdict: {verdict}** (yes needs both 99.17% intervals above 1 and NGCC above each competition singly).", "",
           "## Secondary 1: each competition", ""] + head
    for c in COMPS:
        md.append(f"| NGCC / {c} " + fmt(each[c]))
    res["each_vs_ngcc"] = each
    res["each_vs_nist2017"] = {}
    for c in COMPS:
        r = compare(cohorts[c], nist)
        res["each_vs_nist2017"][c] = r
        md.append(f"| {c} / NIST PQC 2017 " + fmt(r))
    r = compare(pooled, nist)
    res["pooled_vs_nist2017"] = r
    md += ["| pooled three / NIST PQC 2017 " + fmt(r), "", "## Secondary 2: like for like, hash functions", ""] + head
    r = compare(ngcc_hash, cohorts["SHA-3 2008"])
    res["hash_like_for_like"] = r
    md += ["| NGCC hash track / SHA-3 2008 " + fmt(r), ""]
    # one year
    md += ["## Secondary 3: risk within one year (cohorts whose first round lasted a year)", ""]
    c = cohorts["CAESAR 2014"]
    md += [f"CAESAR 2014: {int(c.e365.sum())}/{len(c)} = {c.e365.mean():.2f}; NIST PQC 2017: {int(nist.e365.sum())}/{len(nist)} = {nist.e365.mean():.2f}. "
           "SHA-3's first round ended after about seven months and the lightweight round after four, so they have no one-year figure.", ""]
    # spread
    risks = {c: float(cohorts[c].ew.mean()) for c in COMPS}
    for label, comp in (("NIST PQC 2017", "NIST-PQC"), ("KpqC 2022", "KpqC"), ("NIST additional signatures 2023", "NIST-ADDSIG")):
        risks[label] = float(ks[ks["competition"] == comp].ew.mean())
    v = np.array(list(risks.values()))
    res["human_era_risks"] = risks
    res["ngcc_risk"] = float(ngcc.ew.mean())
    md += ["## Secondary 4: spread over the six human-era cohorts", "",
           "78-day risk: " + ", ".join(f"{k} {x:.2f}" for k, x in sorted(risks.items(), key=lambda kv: kv[1])) + f". Mean {v.mean():.2f}, standard deviation "
           f"{v.std(ddof=1):.2f}, highest {v.max():.2f}. NGCC (KEM and signature): {ngcc.ew.mean():.2f}, which is {(ngcc.ew.mean() - v.mean()) / v.std(ddof=1):.1f} "
           "standard deviations above the human-era mean and " + f"{ngcc.ew.mean() / v.max():.2f} times the highest human-era cohort.", ""]
    # sensitivity
    md += ["## Secondary 5 and 6: weaker results counted as events; run breaks only", ""] + head
    wk = pooled.assign(ew=pooled["ew_weak"])
    wk["cl"] = np.where(wk["ew"], wk["cl"], wk["competition"] + ":" + wk["candidate"])
    r5 = compare(ngcc, wk)
    pn = P[(P["competition"] == "NGCC") & P["type"].isin(["KEM", "SIG"])]
    pp = pooled.assign(ew=pooled["ew_practical"])
    r6 = compare(pn, pp)
    res["weak_counted"], res["practical_only"] = r5, r6
    md += ["| NGCC / pooled three, weaker results counted for the three " + fmt(r5),
           "| NGCC / pooled three, run breaks only " + fmt(r6), ""]
    und = D[D["first_severe_date"].isin(["unknown", ""])]
    md += [f"Candidates with a severe result whose date could not be fixed to the day (counted as no event within 78 days): {len(und)}"
           + (": " + ", ".join(und["candidate"]) if len(und) else "") + ".", ""]
    # ---- added after the result was seen (v2.6): descriptions only, no test and no change to the verdict above
    md += ["## Added after the result was seen: who set the first events, and the SHA-3 time origin", "",
           "Nothing in this section was pre-registered; it describes the data behind the tables above.", ""]
    gn = ngcc[ngcc.ew]["cl"].value_counts()
    gp = pooled[pooled.ew]["cl"].value_counts()
    res["attacker_groups"] = {"ngcc_events": int(gn.sum()), "ngcc_groups": int(len(gn)), "ngcc_top3": [int(x) for x in gn.head(3)],
                              "pooled_events": int(gp.sum()), "pooled_groups": int(len(gp)), "pooled_top3": [int(x) for x in gp.head(3)]}
    md += [f"Attacker groups, as the cluster bootstrap counts them: NGCC's {int(gn.sum())} first events within {W} days come from {len(gn)} groups, "
           f"the three largest setting {', '.join(str(int(x)) for x in gn.head(3))} ({int(gn.head(3).sum())} together); the three earlier competitions' "
           f"{int(gp.sum())} come from {len(gp)} groups, the three largest setting {', '.join(str(int(x)) for x in gp.head(3))}.", ""]
    s = D[(D["competition"] == "SHA-3 2008") & D.ew].copy()
    s["d"] = (pd.to_datetime(s["first_severe_date"], format="%Y-%m-%d", errors="coerce") - pd.to_datetime(s["t0"], format="%Y-%m-%d")).dt.days
    n3 = int((D["competition"] == "SHA-3 2008").sum())
    pre = int((s["d"] < 0).sum())
    lead = (pd.Timestamp(s["t0"].iloc[0]) - pd.Timestamp("2008-10-31")).days
    s3all = D[D["competition"] == "SHA-3 2008"].copy()
    d_all = (pd.to_datetime(s3all["first_severe_date"], format="%Y-%m-%d", errors="coerce") - pd.Timestamp("2008-10-31")).dt.days
    from_deadline = int((d_all <= W).sum())
    post = len(s) - pre
    nr = float(ngcc.ew.mean())
    hr_ = float(ngcc_hash.ew.mean())
    res["sha3_time_origin"] = {"events_78d": int(len(s)), "dated_before_t0": pre, "days_deadline_to_t0": int(lead),
                               "within_78d_of_submission_deadline": from_deadline, "after_t0_only": post, "not_hit_at_t0": n3 - pre}
    md += [f"SHA-3 time origin. The pre-registered origin is NIST's posting of the accepted candidates ({s['t0'].iloc[0]}), {lead} days after the "
           f"submission deadline of 2008-10-31, and many submitters published their designs themselves in between. **{pre} of SHA-3's {len(s)} "
           f"results within {W} days are dated before the origin** and count as day 0 under the codebook's rule. No CAESAR or lightweight result "
           "is dated before its origin.", "",
           "| reading of SHA-3 | hit | of | risk | NGCC KEM and signature / SHA-3 | NGCC hash track / SHA-3 |", "|---|---:|---:|---:|---:|---:|",
           f"| pre-registered: within {W} days of NIST's posting, earlier results at day 0 | {len(s)} | {n3} | {len(s) / n3:.2f} | {nr / (len(s) / n3):.2f} | {hr_ / (len(s) / n3):.2f} |",
           f"| clock started at the submission deadline for every candidate | {from_deadline} | {n3} | {from_deadline / n3:.2f} | {nr / (from_deadline / n3):.2f} | {hr_ / (from_deadline / n3):.2f} |",
           f"| results after NIST's posting only, all candidates | {post} | {n3} | {post / n3:.2f} | {nr / (post / n3):.2f} | {hr_ / (post / n3):.2f} |",
           f"| results after NIST's posting only, candidates not already hit | {post} | {n3 - pre} | {post / (n3 - pre):.2f} | {nr / (post / (n3 - pre)):.2f} | {hr_ / (post / (n3 - pre)):.2f} |",
           "", "The second row gives every candidate at most 78 days of public exposure (less for those not published before NIST's posting), so it "
           "cannot overstate SHA-3's rate; the last two rows discard the results of the first 40 days and so understate it.", ""]
    with open(os.path.join(OUT, "outside_baseline.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "outside_baseline.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
