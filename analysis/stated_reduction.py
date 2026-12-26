#!/usr/bin/env python3
"""Does a stated security reduction predict fewer core breaks? Re-measurement of attempt 5's exposure.
(pre-registered: notes/breakthrough-search/PREREG_07_stated_reduction.md)

Exposure: `theorem = full` in data/ledger/proof_statement/final.csv, built here from two blind coding passes
(coder_a_*.csv, coder_b_*.csv) and the third reading of their disagreements (adjudication*.csv).
Reliability bar: Cohen's kappa at least 0.6 on full against not. Primary: Cox model for the first core severe
event (coding S), stratified by process, with the exposure and type; attacker-cluster bootstrap at 99.29%.
Output: analysis/out/stated_reduction.md, .json; data/ledger/proof_statement/final.csv
"""
import glob
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxTimeVaryingFitter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, cluster_of, OUT, LED  # noqa: E402

warnings.filterwarnings("ignore")
DIR = os.environ.get("PROOF_STATEMENT_DIR") or os.path.join(LED, "proof_statement")
OUT = os.environ.get("PROOF_STATEMENT_OUT") or OUT  # both overridable only for the mechanical dry run on synthetic codes
BOOT, SEED = int(os.environ.get("PROOF_STATEMENT_BOOT") or 2000), 20270107
LEVEL = 1 - 0.05 / 7
GROUPS = ["lattice-structured", "lattice-unstructured", "code", "multivariate", "symmetric", "isogeny", "hash"]


def read(prefix):
    fs = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not fs:
        return None
    return pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True).drop_duplicates("scheme_id").set_index("scheme_id")


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in sorted(set(x) | set(y)))   # sorted: the sum must not depend on set order
    return round(po, 10), (round((po - pe) / (1 - pe), 10) if pe < 1 else float("nan"))


def build_final(A, B):
    """Agreement on full-against-not keeps pass A's row; a disagreement takes the adjudicated row."""
    adj = [pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob(os.path.join(DIR, "adjudication*.csv")))]
    J = pd.concat(adj, ignore_index=True).set_index("scheme_id") if adj else pd.DataFrame()
    rows, pending = [], []
    for sid in A.index:
        a = A.loc[sid]
        b = B.loc[sid] if sid in B.index else None
        ta, tb = a["theorem"], (b["theorem"] if b is not None else "unobtainable")
        if sid in J.index:
            r = J.loc[sid]
            rows.append({"scheme_id": sid, "theorem": r["theorem"], "assumption": r["assumption"], "decided_by": "third reading"})
        elif ta == "unobtainable" and tb == "unobtainable":
            rows.append({"scheme_id": sid, "theorem": "unobtainable", "assumption": "na", "decided_by": "neither coder obtained the specification"})
        elif "unobtainable" in (ta, tb):
            k = b if ta == "unobtainable" else a
            rows.append({"scheme_id": sid, "theorem": k["theorem"], "assumption": k["assumption"], "decided_by": "one coder only"})
        elif (ta == "full") == (tb == "full"):
            same = a["assumption"] == b["assumption"]
            rows.append({"scheme_id": sid, "theorem": ta if ta == tb else "component", "assumption": a["assumption"] if same else "disputed",
                         "decided_by": "both passes agree" if ta == tb else "passes agree it is not full (component against none, not adjudicated)"})
        else:
            pending.append(sid)
    return pd.DataFrame(rows), pending


def table(S, a, X, level=None, col="x"):
    rows = []
    for sid, s in S.iterrows():
        if sid not in X.index:
            continue
        d = a[a["scheme_id"] == sid]
        if level:
            d = d[d["level"] == level]
        t = d["day"].min() if len(d) else None
        rows.append({"id": sid, "competition": s["competition"], "group": s["group"], "type_SIG": int(s["type"] == "SIG"), "x": int(X.loc[sid, col]),
                     "start": 0.0, "stop": t if t is not None else s["end_days"], "event": int(t is not None)})
    return pd.DataFrame(rows)


def fit(df, covs=("x", "type_SIG"), strata="competition"):
    m = CoxTimeVaryingFitter()
    m.fit(df[["id", "start", "stop", "event"] + list(covs) + ([strata] if strata else [])], id_col="id", event_col="event",
          start_col="start", stop_col="stop", strata=[strata] if strata else None)
    return m


def wald(df, covs=("x", "type_SIG"), strata="competition", var="x"):
    out = {"n": int(len(df)), "exposed": int(df[var].sum()), "events_exposed": int(df.loc[df[var] == 1, "event"].sum()),
           "events_other": int(df.loc[df[var] == 0, "event"].sum())}
    try:
        r = fit(df, covs, strata).summary.loc[var]
        out.update({"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))], "p": float(r["p"])})
    except Exception as ex:  # noqa: BLE001
        out.update({"hr": None, "error": str(ex)[:80]})
    return out


def boot(tabs, clusters):
    rng = np.random.default_rng(SEED)
    cl = sorted(clusters.unique())
    members = {c: clusters.index[clusters == c].tolist() for c in cl}
    by = {k: {i: g for i, g in t.groupby("id")} for k, t in tabs.items()}
    hrs = {k: [] for k in tabs}
    fail = 0
    for _ in range(BOOT):
        pick = rng.choice(cl, len(cl), replace=True)
        cur, bad = {}, False
        for k in tabs:
            parts, n = [], 0
            for c in pick:
                for sid in members[c]:
                    if sid in by[k]:
                        g = by[k][sid].copy()
                        g["id"] = n
                        n += 1
                        parts.append(g)
            try:
                h = float(np.exp(fit(pd.concat(parts, ignore_index=True)).params_["x"]))
                if not np.isfinite(h) or h > 1e6 or h < 1e-6:
                    raise ValueError
                cur[k] = h
            except Exception:  # noqa: BLE001
                bad = True
                break
        if bad:
            fail += 1
            continue
        for k in tabs:
            hrs[k].append(cur[k])
    a = (1 - LEVEL) / 2
    out = {"failed_share": fail / BOOT}
    for k in tabs:
        v = np.array(hrs[k])
        out[k] = {"boot_ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
                  "boot_ci_adj": [float(np.percentile(v, 100 * a)), float(np.percentile(v, 100 * (1 - a)))],
                  "boot_p_two_sided": float(2 * min((v <= 1).mean(), (v >= 1).mean()))}
    r = np.array(hrs["core"]) / np.array(hrs["glue"])
    out["core_over_glue"] = {"boot_ci95": [float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))],
                             "boot_ci_adj": [float(np.percentile(r, 100 * a)), float(np.percentile(r, 100 * (1 - a)))]}
    return out


def f2(x):
    return "n/a" if x is None else f"[{x[0]:.2f}, {x[1]:.2f}]" if isinstance(x, list) else f"{x:.2f}"


def main():
    S, a = load()
    A, B = read("coder_a"), read("coder_b")
    md = ["# A stated security reduction and core breaks (pre-registration 07)", ""]
    res = {}
    if A is None or B is None:
        md.append("Both coding passes are not yet present; nothing computed.")
        open(os.path.join(OUT, "stated_reduction.md"), "w").write("\n".join(md) + "\n")
        print("\n".join(md))
        return
    both = [i for i in A.index if i in B.index and A.loc[i, "theorem"] != "unobtainable" and B.loc[i, "theorem"] != "unobtainable"]
    po, k = kappa((A.loc[both, "theorem"] == "full").astype(int), (B.loc[both, "theorem"] == "full").astype(int))
    po3, k3 = kappa(A.loc[both, "theorem"], B.loc[both, "theorem"])
    ag = A.loc[both, "assumption"].replace("na", "none")
    bg = B.loc[both, "assumption"].replace("na", "none")
    poa, ka = kappa(ag, bg)
    res["reliability"] = {"coded_by_both": len(both), "agreement_full": po, "kappa_full": k, "agreement3": po3, "kappa3": k3,
                          "agreement_assumption": poa, "kappa_assumption": ka}
    md += [f"Two blind coding passes; {len(both)} of {len(S)} candidates coded by both. Agreement on full against not: **{po:.2f}**, Cohen's kappa "
           f"**{k:.2f}** (bar: 0.60). On the three theorem codes: {po3:.2f}, kappa {k3:.2f}. On the assumption code: {poa:.2f}, kappa {ka:.2f}.", "",
           pd.crosstab(A.loc[both, "theorem"].rename("pass A"), B.loc[both, "theorem"].rename("pass B")).to_markdown(), "",
           "By process (agree on full against not / coded by both): " + ", ".join(
               f"{c} {int(((A.loc[i, 'theorem'] == 'full') == (B.loc[i, 'theorem'] == 'full')).sum())}/{len(i)}"
               for c, i in ((c, [x for x in both if S.loc[x, 'competition'] == c]) for c in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"])) + ".", ""]
    F, pending = build_final(A, B)
    if pending:
        md += [f"{len(pending)} disagreements on full against not await a third reading: " + ", ".join(pending) + ".", "",
               "The pre-registered test is not run until they are adjudicated."]
        res["pending"] = pending
        open(os.path.join(OUT, "stated_reduction.md"), "w").write("\n".join(md) + "\n")
        json.dump(res, open(os.path.join(OUT, "stated_reduction.json"), "w"), indent=1)
        print("\n".join(md))
        return
    F.to_csv(os.path.join(DIR, "final.csv"), index=False)
    F = F.set_index("scheme_id")
    left_out = int((F["theorem"] == "unobtainable").sum()) + (len(S) - len(F))
    X = F[F["theorem"] != "unobtainable"].copy()
    X["x"] = (X["theorem"] == "full").astype(int)
    X["x_std"] = ((X["theorem"] == "full") & (X["assumption"] == "standard")).astype(int)
    X["x_own"] = ((X["theorem"] == "full") & (X["assumption"] != "standard")).astype(int)
    cl = cluster_of(S, a)
    tabs = {"core": table(S, a, X, "core"), "glue": table(S, a, X, "glue"), "any": table(S, a, X)}
    out = {q: wald(t) for q, t in tabs.items()}
    b = boot(tabs, cl)
    for q in tabs:
        out[q].update(b[q])
    c = out["core"]
    measurable = k >= 0.6 and left_out <= 0.10 * len(S)
    if not measurable:
        verdict = "NOT MEASURABLE (kappa below 0.6 or too many specifications missing)"
    elif b["failed_share"] > 0.10:
        verdict = "INCONCLUSIVE (more than 10% of replicates failed)"
    elif c["boot_ci_adj"][1] < 1:
        verdict = "YES"
    elif c["boot_ci_adj"][0] > 1:
        verdict = "REVERSE"
    elif c["boot_ci95"][0] > 0.5 and c["boot_ci95"][1] < 2.0:
        verdict = "NO ASSOCIATION OF PRACTICAL SIZE"
    else:
        verdict = "INCONCLUSIVE"
    res.update({"primary": out, "core_over_glue": {"ratio": out["core"]["hr"] / out["glue"]["hr"], **b["core_over_glue"]},
                "failed_share": b["failed_share"], "left_out": left_out, "verdict": verdict})
    md += [f"Adjudicated coding: full {int(X.x.sum())}, component {int((X.theorem == 'component').sum())}, none {int((X.theorem == 'none').sum())}; "
           f"left out (no specification) {left_out}. Decided by: " + ", ".join(f"{u} {v}" for u, v in F["decided_by"].value_counts().items()) + ".", "",
           f"| outcome | events, full theorem | events, not | hazard ratio of a full theorem | Wald 95% | cluster bootstrap 95% | cluster bootstrap {100 * LEVEL:.2f}% | bootstrap p |",
           "|---|---:|---:|---:|---|---|---|---:|"]
    for q, name in (("core", "first core event (primary)"), ("glue", "first glue event"), ("any", "first severe event of either level")):
        r = out[q]
        md.append(f"| {name} | {r['events_exposed']} | {r['events_other']} | {f2(r['hr'])} | {f2(r['ci95'])} | {f2(r['boot_ci95'])} | {f2(r['boot_ci_adj'])} | {r['boot_p_two_sided']:.4f} |")
    md += ["", f"Ratio of the hazard ratios (core / glue): {res['core_over_glue']['ratio']:.2f}, bootstrap 95% {f2(b['core_over_glue']['boot_ci95'])}. "
           f"Failed replicates: {b['failed_share']:.3f}.", "",
           f"**Pre-registered verdict: {verdict}** (yes needs kappa at least 0.6 and the {100 * LEVEL:.2f}% interval for the core hazard ratio below 1).", "",
           "## Secondary (Wald intervals, model-based)", "",
           "| model | n | full theorem | events, full | events, not | hazard ratio | Wald 95% | p |", "|---|---:|---:|---:|---:|---:|---|---:|"]
    t = tabs["core"].copy()
    for g in GROUPS:
        t["g_" + g] = (t["group"] == g).astype(int)
    sec = {"family group added as a covariate": wald(t, covs=("x", "type_SIG") + tuple("g_" + g for g in GROUPS)),
           "stratified by family group instead of process": wald(t, strata="group"),
           "earlier processes alone": wald(t[t["competition"] != "NGCC"]),
           "NGCC alone": wald(t[t["competition"] == "NGCC"], strata=None),
           "lattices left out": wald(t[~t["group"].str.startswith("lattice")])}
    for nm, D in (("pass A's coding alone", A), ("pass B's coding alone", B)):
        Xc = D[D["theorem"] != "unobtainable"].copy()
        Xc["x"] = (Xc["theorem"] == "full").astype(int)
        sec[nm] = wald(table(S, a, Xc, "core"))
    for nm, r in sec.items():
        md.append(f"| {nm} | {r['n']} | {r['exposed']} | {r['events_exposed']} | {r['events_other']} | {f2(r.get('hr'))} | {f2(r.get('ci95'))} | "
                  + (f"{r['p']:.4f} |" if r.get("hr") is not None else "n/a |"))
    res["secondary"] = sec
    # three levels
    t3 = table(S, a, X, "core")
    t3["x_std"] = t3["id"].map(X["x_std"])
    t3["x_own"] = t3["id"].map(X["x_own"])
    try:
        m3 = fit(t3, covs=("x_std", "x_own", "type_SIG")).summary
        g3 = {q: {"hr": float(np.exp(m3.loc[q, "coef"])), "ci95": [float(np.exp(m3.loc[q, "coef lower 95%"])), float(np.exp(m3.loc[q, "coef upper 95%"]))],
                  "n": int(t3[q].sum()), "events": int(t3.loc[t3[q] == 1, "event"].sum())} for q in ("x_std", "x_own")}
        res["three_levels"] = g3
        md += ["", f"Three levels, against candidates with no full theorem ({int((t3.x_std + t3.x_own == 0).sum())} candidates, "
               f"{int(t3.loc[(t3.x_std + t3.x_own) == 0, 'event'].sum())} core events): full theorem under a standard assumption ({g3['x_std']['n']} candidates, "
               f"{g3['x_std']['events']} events) {g3['x_std']['hr']:.2f} {f2(g3['x_std']['ci95'])}; full theorem under an assumption of the submission's own "
               f"({g3['x_own']['n']}, {g3['x_own']['events']}) {g3['x_own']['hr']:.2f} {f2(g3['x_own']['ci95'])}.", ""]
    except Exception as ex:  # noqa: BLE001
        md += ["", f"Three-level model could not be fitted: {str(ex)[:80]}", ""]
    old = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")["has_security_proof"]
    cm = [i for i in X.index if i in old.index and old[i] in ("yes", "partial", "no")]
    poo, ko = kappa((old[cm] == "yes").astype(int), X.loc[cm, "x"])
    res["agreement_with_old_feature"] = {"n": len(cm), "agreement": poo, "kappa": ko}
    md += [f"Agreement of the new coding with the old feature file (`has_security_proof = yes` against `theorem = full`), {len(cm)} candidates: "
           f"{poo:.2f}, kappa {ko:.2f}.", "",
           "Full theorem by process: " + ", ".join(f"{cn} {int(X.loc[[i for i in X.index if S.loc[i, 'competition'] == cn], 'x'].sum())}/"
                                                   f"{sum(1 for i in X.index if S.loc[i, 'competition'] == cn)}" for cn in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]) + ".", ""]
    # ---- added after the adversarial review (notes/breakthrough-search/ADVERSARY_07_report.md); not pre-registered
    from scipy.stats import norm
    from level_of_excess import CODINGS
    zq = norm.ppf(1 - (1 - LEVEL) / 2)

    def both_levels(df, covs=("x", "type_SIG"), strata="competition", var="x"):
        r = fit(df, covs, strata).summary.loc[var]
        b_, se = float(r["coef"]), float(r["se(coef)"])
        return {"hr": float(np.exp(b_)), "ci95": [float(np.exp(b_ - 1.959964 * se)), float(np.exp(b_ + 1.959964 * se))],
                "ci_adj": [float(np.exp(b_ - zq * se)), float(np.exp(b_ + zq * se))]}

    tt = tabs["core"].copy()
    for g in GROUPS:
        tt["g_" + g] = (tt["group"] == g).astype(int)
    tt["pf"] = tt["competition"] + "|" + tt["group"]
    tt["comp"] = tt["id"].map((X["theorem"] == "component").astype(int))
    tt["none"] = tt["id"].map((X["theorem"] == "none").astype(int))
    a1 = a.copy()
    a1["level"] = np.where(a1["technique"].isin(CODINGS["C1"]), "core", "glue")
    post = {"process strata (the pre-registered model)": both_levels(tt),
            "family group added as a covariate": both_levels(tt, covs=("x", "type_SIG") + tuple("g_" + g for g in GROUPS)),
            "stratified by family group": both_levels(tt, strata="group"),
            "stratified by process and family group": both_levels(tt, strata="pf"),
            "NIST 2017 alone": both_levels(tt[tt["competition"] == "NIST-PQC"], strata=None),
            "within family strata: component statement against full": both_levels(tt, covs=("comp", "none", "type_SIG"), strata="group", var="comp"),
            "within family strata: no statement against full": both_levels(tt, covs=("comp", "none", "type_SIG"), strata="group", var="none"),
            "design-level events, coding S (as registered)": both_levels(tabs["glue"]),
            "design-level events, coding C1": both_levels(table(S, a1, X, "glue")),
            "core events, coding C1": both_levels(table(S, a1, X, "core"))}
    res["after_review"] = post
    md += ["## Added after the adversarial review (not pre-registered)", "",
           f"Wald intervals at 95% and at the level the test was held to ({100 * LEVEL:.2f}%). Hazard ratios are for a full statement "
           "unless the row says otherwise.", "",
           f"| model | hazard ratio | 95% | {100 * LEVEL:.2f}% |", "|---|---:|---|---|"]
    md += [f"| {k} | {v['hr']:.2f} | {f2(v['ci95'])} | {f2(v['ci_adj'])} |" for k, v in post.items()]
    flag = (X["theorem"] != "full")
    broken = pd.Series({i: int(tabs["core"].set_index("id").loc[i, "event"]) for i in X.index})
    tp, fp = int((flag & (broken == 1)).sum()), int((flag & (broken == 0)).sum())
    fn, tn = int((~flag & (broken == 1)).sum()), int((~flag & (broken == 0)).sum())
    gl = pd.Series({i: int(tabs["glue"].set_index("id").loc[i, "event"]) for i in X.index})
    res["flag"] = {"flagged": tp + fp, "core_broken_flagged": tp, "core_broken_all": tp + fn, "sensitivity": tp / (tp + fn),
                   "specificity": tn / (tn + fp), "ppv": tp / (tp + fp), "base_rate": (tp + fn) / len(X),
                   "glue_full": [int(gl[~flag].sum()), int((~flag).sum())], "glue_not_full": [int(gl[flag].sum()), int(flag.sum())],
                   "disputed_assumption_codes": int((F["assumption"] == "disputed").sum())}
    fam = pd.Series({i: S.loc[i, "group"] in ("multivariate", "other", "braid") for i in X.index})
    ftp, ffp = int((fam & (broken == 1)).sum()), int((fam & (broken == 0)).sum())
    res["family_rule"] = {"flagged": ftp + ffp, "caught": ftp, "sensitivity": ftp / (tp + fn), "specificity": 1 - ffp / (tn + fp),
                          "inside_not_full": [int((fam & flag & (broken == 1)).sum()), int((fam & flag).sum())],
                          "inside_full": [int((fam & ~flag & (broken == 1)).sum()), int((fam & ~flag).sum())]}
    md += ["", f"For comparison, a rule that reads no specification (family group is multivariate, braid or other) marks {ftp + ffp} candidates and "
           f"catches {ftp} of the {tp + fn} core-broken ones (sensitivity {ftp / (tp + fn):.2f}, specificity {1 - ffp / (tn + fp):.2f}). Inside those "
           f"families {int((fam & flag & (broken == 1)).sum())} of {int((fam & flag).sum())} candidates without a full statement were core-broken and "
           f"{int((fam & ~flag & (broken == 1)).sum())} of {int((fam & ~flag).sum())} with one."]
    md += ["", f"As a flag at submission, \"no full statement\" marks {tp + fp} of {len(X)} candidates and catches {tp} of the {tp + fn} that had a "
           f"core break (sensitivity {tp / (tp + fn):.2f}, specificity {tn / (tn + fp):.2f}; {tp} of {tp + fp} flagged candidates were core-broken, "
           f"against a base rate of {(tp + fn) / len(X):.2f}). A design-level severe finding was recorded for {int(gl[~flag].sum())} of "
           f"{int((~flag).sum())} candidates with a full statement and {int(gl[flag].sum())} of {int(flag.sum())} without. "
           f"Assumption codes on which the two readers differ, counted as the submission's own in the three-level model: "
           f"{int((F['assumption'] == 'disputed').sum())}.", ""]
    # ---- added in v2.6 for Section 4.3: candidates with a severe finding of each level, by process (coding S)
    md += ["", "## Candidates with a severe finding of each level, by process (coding S; added in v2.6)", "",
           "| process | candidates | design-level within 78 days | design-level while under observation | core within 78 days | core while under observation |",
           "|---|---:|---:|---:|---:|---:|"]
    res["levels_by_process"] = {}
    for cn in ["NIST-PQC", "NIST-ADDSIG", "KpqC", "NGCC"]:
        ii = [i for i in S.index if S.loc[i, "competition"] == cn]
        row = {}
        for lv in ("glue", "core"):
            d0 = a[a["level"] == lv].groupby("scheme_id")["day"].min()
            row[lv + "_78"] = int(sum(1 for i in ii if i in d0.index and d0[i] <= 78))
            row[lv + "_ever"] = int(sum(1 for i in ii if i in d0.index))
        res["levels_by_process"][cn] = {"n": len(ii), **row}
        md.append(f"| {cn} | {len(ii)} | {row['glue_78']} | {row['glue_ever']} | {row['core_78']} | {row['core_ever']} |")
    md.append("")
    open(os.path.join(OUT, "stated_reduction.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "stated_reduction.json"), "w"), indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
