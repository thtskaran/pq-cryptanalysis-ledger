#!/usr/bin/env python3
"""Attempt 10: do candidates designed by people with a prior attack record get broken less?
(pre-registered: notes/breakthrough-search/PREREG_10_attack_record.md)

Exposure: `attack_record = yes` in data/ledger/attack_record/final.csv, built here from two independent coding
passes (coder_a_*.csv, coder_b_*.csv) and the third reading of their disagreements (adjudication*.csv).
Reliability bar: Cohen's kappa at least 0.6 on yes against no. Primary: Cox model for the first severe event
over the 131 candidates of NIST 2017, the 2023 signatures and KpqC, stratified by process, with the exposure,
type, log of the number of designers and family in five groups; attacker-cluster bootstrap at 99.5%.
Output: analysis/out/attack_record.md, .json; data/ledger/attack_record/final.csv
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
DIR = os.environ.get("ATTACK_RECORD_DIR") or os.path.join(LED, "attack_record")
OUT = os.environ.get("ATTACK_RECORD_OUT") or OUT   # both overridable only for the mechanical dry run on synthetic codes
BOOT, SEED = int(os.environ.get("ATTACK_RECORD_BOOT") or 2000), 20270110
LEVEL = 1 - 0.05 / 10
PROCESSES = ["NIST-PQC", "NIST-ADDSIG", "KpqC"]
FAM = ["lattice-structured", "lattice-unstructured", "code", "multivariate"]   # everything else is the fifth group
FAMCOLS = ["f_lattice_unstructured", "f_code", "f_multivariate", "f_else"]      # reference: structured lattice


def read(prefix):
    fs = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not fs:
        return None
    return pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True).drop_duplicates("scheme_id").set_index("scheme_id")


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in sorted(set(x) | set(y)))
    return round(po, 10), (round((po - pe) / (1 - pe), 10) if pe < 1 else float("nan"))


def build_final(A, B, units):
    adj = [pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob(os.path.join(DIR, "adjudication*.csv")))]
    J = pd.concat(adj, ignore_index=True).set_index("scheme_id") if adj else pd.DataFrame()
    rows, pending = [], []
    for sid in units:
        a = A.loc[sid] if sid in A.index else None
        b = B.loc[sid] if sid in B.index else None
        ra = a["attack_record"] if a is not None else "unobtainable"
        rb = b["attack_record"] if b is not None else "unobtainable"
        nd = (a["n_designers"] if a is not None and a["n_designers"] not in ("", "0") else (b["n_designers"] if b is not None else ""))
        pa = "yes" if "yes" in ((a["problem_attack"] if a is not None else ""), (b["problem_attack"] if b is not None else "")) else "no"
        base = {"scheme_id": sid, "n_designers": nd, "problem_attack": pa}
        if sid in J.index:
            r = J.loc[sid]
            rows.append({**base, "attack_record": r["attack_record"], "evidence_id": r.get("evidence_id", ""), "decided_by": "third reading"})
        elif ra == "unobtainable" and rb == "unobtainable":
            rows.append({**base, "attack_record": "unobtainable", "evidence_id": "", "decided_by": "neither pass identified the designers"})
        elif "unobtainable" in (ra, rb):
            k = b if ra == "unobtainable" else a
            rows.append({**base, "attack_record": k["attack_record"], "evidence_id": k["evidence_id"], "decided_by": "one pass only"})
        elif ra == rb:
            rows.append({**base, "attack_record": ra, "evidence_id": a["evidence_id"], "decided_by": "both passes agree"})
        else:
            pending.append(sid)
    return pd.DataFrame(rows), pending


def table(S, a, X, which="all"):
    rows = []
    for sid, s in S.iterrows():
        if sid not in X.index:
            continue
        d = a[a["scheme_id"] == sid]
        if which == "core":
            d = d[d["level"] == "core"]
        elif which == "strong":
            d = d[d["strong"]]
        t = d["day"].min() if len(d) else None
        g = s["group"]
        rows.append({"id": sid, "competition": s["competition"], "group": g if g in FAM else "else", "type_SIG": int(s["type"] == "SIG"),
                     "x": int(X.loc[sid, "x"]), "logn": float(X.loc[sid, "logn"]),
                     "f_lattice_unstructured": int(g == "lattice-unstructured"), "f_code": int(g == "code"),
                     "f_multivariate": int(g == "multivariate"), "f_else": int(g not in FAM),
                     "prior_designer": int(PRIOR.get(sid, "") == "yes"),
                     "start": 0.0, "stop": t if t is not None else s["end_days"], "event": int(t is not None)})
    df = pd.DataFrame(rows)
    df["cg"] = df["competition"] + "|" + df["group"]
    return df


PRIMARY = ("x", "type_SIG", "logn") + tuple(FAMCOLS)
PRIOR = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")["has_prior_pq_designer"].to_dict()


def fit(df, covs=PRIMARY, strata="competition"):
    covs = [c for c in covs if df[c].nunique() > 1]
    m = CoxTimeVaryingFitter()
    m.fit(df[["id", "start", "stop", "event"] + covs + [strata]], id_col="id", event_col="event", start_col="start", stop_col="stop", strata=[strata])
    return m


def wald(df, covs=PRIMARY, strata="competition"):
    out = {"n": int(len(df)), "exposed": int(df["x"].sum()), "events_exposed": int(df.loc[df["x"] == 1, "event"].sum()),
           "events_other": int(df.loc[df["x"] == 0, "event"].sum())}
    try:
        r = fit(df, covs, strata).summary.loc["x"]
        out.update({"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))], "p": float(r["p"])})
    except Exception as ex:  # noqa: BLE001
        out.update({"hr": None, "error": str(ex)[:80]})
    return out


def boot(df, clusters):
    rng = np.random.default_rng(SEED)
    cl = sorted(clusters.unique())
    members = {c: [s for s in clusters.index[clusters == c] if s in set(df["id"])] for c in cl}
    by = {i: g for i, g in df.groupby("id")}
    hrs, fail = [], 0
    for _ in range(BOOT):
        pick = rng.choice(cl, len(cl), replace=True)
        parts, n = [], 0
        for c in pick:
            for sid in members[c]:
                g = by[sid].copy()
                g["id"] = n
                n += 1
                parts.append(g)
        try:
            h = float(np.exp(fit(pd.concat(parts, ignore_index=True)).params_["x"]))
            if not np.isfinite(h) or h > 1e6 or h < 1e-6:
                raise ValueError
            hrs.append(h)
        except Exception:  # noqa: BLE001
            fail += 1
    v, al = np.array(hrs), (1 - LEVEL) / 2
    return {"failed_share": fail / BOOT, "boot_ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
            "boot_ci_adj": [float(np.percentile(v, 100 * al)), float(np.percentile(v, 100 * (1 - al)))]}


def f(r):
    if r.get("hr") is None:
        return "not estimable"
    return f"{r['hr']:.2f} [{r['ci95'][0]:.2f}, {r['ci95'][1]:.2f}], p = {r['p']:.4f}"


def main():
    U = pd.read_csv(os.path.join(DIR, "units.csv"), dtype=str)
    units = U["scheme_id"].tolist()
    A, B = read("coder_a"), read("coder_b")
    md = ["# Attempt 10: a design team's prior attack record and the hazard of a first severe result", "",
          "Pre-registered in `notes/breakthrough-search/PREREG_10_attack_record.md`. Generated by `analysis/attack_record.py`.", ""]
    if A is None or B is None:
        md += ["Coding not present yet: nothing computed."]
        open(os.path.join(OUT, "attack_record.md"), "w").write("\n".join(md) + "\n")
        print("coding not present")
        return
    both = [s for s in units if s in A.index and s in B.index and A.loc[s, "attack_record"] in ("yes", "no") and B.loc[s, "attack_record"] in ("yes", "no")]
    po, k = kappa([A.loc[s, "attack_record"] for s in both], [B.loc[s, "attack_record"] for s in both])
    res = {"units": len(units), "both_coded": len(both), "agreement": po, "kappa": k}
    md += ["## Reliability", "",
           f"Units {len(units)}; coded yes or no by both passes {len(both)}; agreement {int(round(po * len(both)))} of {len(both)} ({po:.2f}); "
           f"Cohen's kappa **{k:.2f}** (bar 0.6).", ""]
    if not (k >= 0.6):
        md += ["**MEASUREMENT FAILED: kappa below the pre-registered bar. No model is fitted.**"]
        res["verdict"] = "MEASUREMENT FAILED"
        open(os.path.join(OUT, "attack_record.md"), "w").write("\n".join(md) + "\n")
        json.dump(res, open(os.path.join(OUT, "attack_record.json"), "w"), indent=1)
        print("kappa", k)
        return
    F, pending = build_final(A, B, units)
    if pending:
        md += [f"Awaiting the third reading of {len(pending)} disagreements: " + ", ".join(pending), ""]
        open(os.path.join(OUT, "attack_record.md"), "w").write("\n".join(md) + "\n")
        pd.DataFrame({"scheme_id": pending}).to_csv(os.path.join(DIR, "pending.csv"), index=False)
        print("pending", len(pending))
        return
    F.to_csv(os.path.join(DIR, "final.csv"), index=False)
    F = F.set_index("scheme_id")
    S, a = load()
    S = S[S["competition"].isin(PROCESSES)]
    a = a[a["scheme_id"].isin(S.index)]
    ok = F[F["attack_record"].isin(["yes", "no"])].copy()
    nd = pd.to_numeric(ok["n_designers"], errors="coerce")
    ok["logn"] = np.log(nd.fillna(nd.median()).clip(lower=1))

    def X(col_yes):
        x = ok.copy()
        x["x"] = col_yes.astype(int)
        return x

    Xp = X(ok["attack_record"] == "yes")
    clusters = cluster_of(S, a)
    T = table(S, a, Xp)
    prim = wald(T)
    prim.update(boot(T, clusters))
    lo, hi = prim["boot_ci_adj"]
    verdict = "YES, PROTECTIVE" if hi < 1 else ("YES, HARMFUL" if lo > 1 else "INCONCLUSIVE")
    res.update({"left_out_unobtainable": int((F["attack_record"] == "unobtainable").sum()), "primary": prim, "verdict": verdict,
                "decided_by": F["decided_by"].value_counts().to_dict()})
    md += [f"Decided by: {res['decided_by']}. Left out as unobtainable: {res['left_out_unobtainable']}.", "",
           "## Primary test", "",
           f"Candidates {prim['n']}; with an attack record {prim['exposed']}; first severe events {prim['events_exposed']} among them and "
           f"{prim['events_other']} among the others.", "",
           f"Hazard ratio for an attack record (Cox, stratified by process; type, log designers and family as covariates): **{prim['hr']:.2f}**; "
           f"model 95% [{prim['ci95'][0]:.2f}, {prim['ci95'][1]:.2f}], p = {prim['p']:.4f}; attacker-cluster bootstrap 95% "
           f"[{prim['boot_ci95'][0]:.2f}, {prim['boot_ci95'][1]:.2f}], **99.5% [{lo:.2f}, {hi:.2f}]** "
           f"({100 * prim['failed_share']:.1f}% of {BOOT} replicates did not converge and were dropped).", "",
           f"**Verdict: {verdict}.**", "",
           "## Secondary (not used for the verdict)", "", "| analysis | n | exposed | events exposed / other | hazard ratio [95%], p |", "|---|---|---|---|---|"]
    sec = {}

    def add(name, df, covs=PRIMARY, strata="competition"):
        r = wald(df, covs, strata)
        sec[name] = r
        md.append(f"| {name} | {r['n']} | {r['exposed']} | {r['events_exposed']} / {r['events_other']} | {f(r)} |")

    add("first core event", table(S, a, Xp, "core"))
    add("first strong event", table(S, a, Xp, "strong"))
    add("without the team-size term", T, ("x", "type_SIG") + tuple(FAMCOLS))
    add("without the family terms", T, ("x", "type_SIG", "logn"))
    add("exposure and type only", T, ("x", "type_SIG"))
    add("strata of process by family", T, ("x", "type_SIG", "logn"), "cg")
    add("NIST 2017 alone", T[T["competition"] == "NIST-PQC"])
    # added 2026-12-27 after the novelty search and before any coded exposure was joined to an outcome
    add("with prior design experience (`has_prior_pq_designer`) as a covariate", T, PRIMARY + ("prior_designer",))
    add("attack on a problem also counted as a yes", table(S, a, X((ok["attack_record"] == "yes") | (ok["problem_attack"] == "yes"))))
    for nm, C in (("pass A alone", A), ("pass B alone", B)):
        c = C.reindex(ok.index)["attack_record"]
        add(nm, table(S, a, X((c == "yes")[c.isin(["yes", "no"])].reindex(ok.index).fillna(False))))
    md += ["", "## Shares by family", "", "| family | candidates | with an attack record | first severe event: with / without |", "|---|---|---|---|"]
    for g, d in T.groupby("group", sort=True):
        e1, n1 = int(d.loc[d["x"] == 1, "event"].sum()), int((d["x"] == 1).sum())
        e0, n0 = int(d.loc[d["x"] == 0, "event"].sum()), int((d["x"] == 0).sum())
        md.append(f"| {g} | {len(d)} | {n1} | {e1} of {n1} / {e0} of {n0} |")
    res["secondary"] = sec
    open(os.path.join(OUT, "attack_record.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "attack_record.json"), "w"), indent=1)
    print(verdict, prim["hr"], prim["boot_ci_adj"])


if __name__ == "__main__":
    main()
