#!/usr/bin/env python3
"""Two pre-registered recurrence questions (notes/breakthrough-search/PREREG_02_*.md and PREREG_03_*.md).

02  Does a first severe result predict an independent second one? Cox model on time since public release,
    stratified by process, with the time-varying state Z = "has had a first severe event".
03  Do design-level ("glue") severe findings predict a later break of the core mathematics? Same model for the first
    core event, with Z = "has had a glue severe finding strictly earlier". Levels under coding S of level_of_excess.py.
Primary inference: attacker-cluster bootstrap of the hazard ratio of Z.
Output: analysis/out/second_strike.md, .json
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxTimeVaryingFitter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import survival  # noqa: E402
from level_of_excess import CODINGS, severe_rows  # noqa: E402

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
OUT = os.path.join(ROOT, "analysis", "out")
BOOT = 2000
STOP = {"eliminated", "withdrawn", "merged"}
GROUPS = ["lattice-structured", "lattice-unstructured", "code", "multivariate"]


def load():
    S0 = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    T = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)
    T["row_index"] = T["row_index"].astype(int)
    T = T.drop_duplicates("row_index").set_index("row_index")
    S = survival.build_table(S0, A)
    S = S[S["type"].isin(["KEM", "SIG"])].set_index("scheme_id")
    cens = S["end"].where(S["final_status"].isin(STOP), survival.TODAY).fillna(survival.TODAY)
    S["end_days"] = np.maximum((cens - S["t0"]).dt.days.astype(float), 0.5)
    a = severe_rows(A, "all").copy()
    a = a[a["scheme_id"].isin(S.index)]
    a["date"] = pd.to_datetime(a["event_date"], errors="coerce")
    a["day"] = np.maximum((a["date"] - a["scheme_id"].map(S["t0"])).dt.days.astype(float), 0.5)
    a = a[a["day"] <= a["scheme_id"].map(S["end_days"])]
    a["technique"] = [T["technique"].get(i) for i in a.index]
    a["group"] = [T["attacker_group"].get(i) for i in a.index]
    a["tnote"] = [str(T["note"].get(i, "")) for i in a.index]
    a["dup"] = a["tnote"].str.startswith(("DUP-OF", "DERIV"))
    a["level"] = np.where(a["technique"].isin(CODINGS["S"]), "core", "glue")
    a["strong"] = (a["event_class"] == "break-practical") | (pd.to_numeric(a["sec_after_bits"], errors="coerce") < 128)
    assert a["technique"].notna().all()
    return S, a


def cluster_of(S, a):
    first = a.sort_values(["date"], kind="stable").groupby("scheme_id")["group"].first()   # stable: ties on the first day keep ledger order
    return pd.Series([first.get(s, "scheme:" + s) for s in S.index], index=S.index)


def strike_intervals(S, a, strict_level=False):
    """Counting-process rows for question 02, and a per-candidate summary."""
    rows, summ = [], []
    for sid, s in S.iterrows():
        d = a[a["scheme_id"] == sid]
        end = s["end_days"]
        base = {"id": sid, "competition": s["competition"], "type_SIG": int(s["type"] == "SIG"), "group": s["group"]}
        if d.empty:
            rows.append({**base, "start": 0.0, "stop": end, "Z": 0, "event": 0})
            continue
        d1 = d["date"].min()
        f = d[d["date"] == d1]
        t1 = f["day"].iloc[0]
        rows.append({**base, "start": 0.0, "stop": t1, "Z": 0, "event": 1})
        later = d[(d["date"] > d1) & ~d["group"].isin(set(f["group"])) & ~d["technique"].isin(set(f["technique"])) & ~d["dup"]]
        if strict_level:
            later = later[~later["level"].isin(set(f["level"]))]
        t2 = max(later["day"].min(), t1 + 0.5) if len(later) else None
        info = {"scheme_id": sid, "competition": s["competition"], "t1": t1, "end": end, "t2": t2,
                "first_class": "break" if f["event_class"].isin(["break-practical", "break-theoretical"]).any() else "category-drop",
                "patched": bool(f["outcome"].isin(["params-tweaked", "fixed"]).any())}
        summ.append(info)
        if end > t1:
            rows.append({**base, "start": t1, "stop": t2 if t2 is not None else end, "Z": 1, "event": int(t2 is not None),
                         "first_class": info["first_class"], "patched": info["patched"]})
    return pd.DataFrame(rows), pd.DataFrame(summ)


def cross_intervals(S, a, outcome="core", exposure=None, outcome_rows=None):
    """Counting-process rows for question 03: first `outcome`-level event, Z = an exposure row strictly earlier."""
    exp_rows = a[a["level"] != outcome] if exposure is None else exposure
    out_rows = a[a["level"] == outcome] if outcome_rows is None else outcome_rows
    rows = []
    for sid, s in S.iterrows():
        end = s["end_days"]
        base = {"id": sid, "competition": s["competition"], "type_SIG": int(s["type"] == "SIG"), "group": s["group"]}
        o = out_rows[out_rows["scheme_id"] == sid]
        e = exp_rows[exp_rows["scheme_id"] == sid]
        tc = o["day"].min() if len(o) else None
        dc = o["date"].min() if len(o) else None
        tg = e["day"].min() if len(e) else None
        dg = e["date"].min() if len(e) else None
        last = tc if tc is not None else end
        earlier = tg is not None and tg < last and (dc is None or dg < dc)
        if earlier:
            rows.append({**base, "start": 0.0, "stop": tg, "Z": 0, "event": 0})
            rows.append({**base, "start": tg, "stop": last, "Z": 1, "event": int(tc is not None)})
        else:
            rows.append({**base, "start": 0.0, "stop": last, "Z": 0, "event": int(tc is not None)})
    return pd.DataFrame(rows)


def fit(df, covs=("Z", "type_SIG"), strata=True, robust=False):
    cols = ["id", "start", "stop", "event"] + list(covs) + (["competition"] if strata else [])
    m = CoxTimeVaryingFitter()
    m.fit(df[cols], id_col="id", event_col="event", start_col="start", stop_col="stop",
          strata=["competition"] if strata else None, robust=robust)
    return m


def wald(df, covs=("Z", "type_SIG"), strata=True):
    """Point estimate and a Wald 95% interval for Z (model-based standard error); None if the model cannot be fitted."""
    try:
        if df.loc[df["Z"] == 1, "event"].sum() == 0 or df.loc[df["Z"] == 0, "event"].sum() == 0:
            raise ValueError("no events in one state")
        m = fit(df, covs, strata)
        r = m.summary.loc["Z"]
        return {"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))],
                "p": float(r["p"]), "events_Z1": int(df.loc[df["Z"] == 1, "event"].sum()), "events_Z0": int(df.loc[df["Z"] == 0, "event"].sum()),
                "exposed_candidates": int(df.loc[df["Z"] == 1, "id"].nunique())}
    except Exception as ex:  # noqa: BLE001
        return {"hr": None, "error": str(ex)[:80], "events_Z1": int(df.loc[df["Z"] == 1, "event"].sum()),
                "events_Z0": int(df.loc[df["Z"] == 0, "event"].sum()), "exposed_candidates": int(df.loc[df["Z"] == 1, "id"].nunique())}


def bootstrap(df, clusters, seed):
    """Attacker-cluster bootstrap of the hazard ratio of Z."""
    point = wald(df)
    rng = np.random.default_rng(seed)
    cl = sorted(clusters.unique())
    members = {c: clusters.index[clusters == c].tolist() for c in cl}
    byid = {i: g for i, g in df.groupby("id")}
    hrs, fail = [], 0
    for _ in range(BOOT):
        parts, k = [], 0
        for c in rng.choice(cl, len(cl), replace=True):
            for sid in members[c]:
                g = byid[sid].copy()
                g["id"] = k
                k += 1
                parts.append(g)
        d = pd.concat(parts, ignore_index=True)
        try:
            if d.loc[d["Z"] == 1, "event"].sum() == 0 or d.loc[d["Z"] == 0, "event"].sum() == 0:
                raise ValueError
            h = float(np.exp(fit(d).params_["Z"]))
            if not np.isfinite(h) or h > 1e6 or h < 1e-6:
                raise ValueError
            hrs.append(h)
        except Exception:  # noqa: BLE001
            fail += 1
    hrs = np.array(hrs)
    return {**point, "boot_ci95": [float(np.percentile(hrs, 2.5)), float(np.percentile(hrs, 97.5))],
            "boot_ci99": [float(np.percentile(hrs, 0.5)), float(np.percentile(hrs, 99.5))],
            "boot_p_two_sided": float(2 * min((hrs <= 1).mean(), (hrs >= 1).mean())), "failed_share": fail / BOOT, "replicates": BOOT}


def f2(x):
    return "n/a" if x is None else f"[{x[0]:.2f}, {x[1]:.2f}]" if isinstance(x, list) else f"{x:.2f}"


def line(name, r):
    return (f"| {name} | {r['events_Z0']} | {r['events_Z1']} | {r['exposed_candidates']} | {f2(r.get('hr'))} | {f2(r.get('ci95'))} |"
            + (f" {r['error']} |" if r.get("hr") is None else " |"))


def verdict(r, practical_band=False):
    if r["failed_share"] > 0.10:
        return "INCONCLUSIVE (more than 10% of replicates failed)"
    lo, hi = r["boot_ci99"]
    if lo > 1:
        return "YES"
    if hi < 1:
        return "REVERSE"
    if practical_band and r["boot_ci95"][0] > 0.5 and r["boot_ci95"][1] < 2.0:
        return "NO ASSOCIATION OF PRACTICAL SIZE"
    return "INCONCLUSIVE"


def main():
    S, a = load()
    cl = cluster_of(S, a)
    res = {}
    md = ["# Recurrence of severe results (pre-registrations 02 and 03)", "",
          f"Candidates: {len(S)}; severe rows inside observation: {len(a)}; attacker clusters: {cl.nunique()}.", ""]
    head = ["| model | events with Z = 0 | events with Z = 1 | candidates ever exposed | hazard ratio of Z | Wald 95% | note |", "|---|---:|---:|---:|---:|---|---|"]

    # ---- 02
    D, summ = strike_intervals(S, a)
    r = bootstrap(D, cl, 20261227)
    res["02_primary"] = r
    res["02_verdict"] = verdict(r)
    md += ["## 02. Does a first severe result predict an independent second one?", "",
           f"Primary: hazard ratio of Z = **{r['hr']:.2f}**; attacker-cluster bootstrap 95% {f2(r['boot_ci95'])}, 99% {f2(r['boot_ci99'])}; "
           f"bootstrap p = {r['boot_p_two_sided']:.4f}; failed replicates {r['failed_share']:.3f}. First events: {r['events_Z0']}; independent "
           f"second events: {r['events_Z1']}, among {r['exposed_candidates']} candidates observed after a first event.", "",
           f"**Pre-registered verdict: {res['02_verdict']}** (yes needs the 99% interval above 1).", "", "Secondary (Wald intervals, model-based):", ""] + head
    sec = {}
    sec["without NGCC"] = wald(D[D["competition"] != "NGCC"])
    sec["NGCC alone"] = wald(D[D["competition"] == "NGCC"], strata=False)
    for k in ("break", "category-drop"):
        sec[f"first event a {k}"] = wald(D[(D["Z"] == 0) | (D["first_class"] == k)])
    sec["first event patched"] = wald(D[(D["Z"] == 0) | (D["patched"] == True)])   # noqa: E712
    sec["first event not patched"] = wald(D[(D["Z"] == 0) | (D["patched"] == False)])   # noqa: E712
    Dg = D.copy()
    for g in GROUPS:
        Dg["g_" + g] = (Dg["group"] == g).astype(int)
    sec["family group added"] = wald(Dg, covs=("Z", "type_SIG") + tuple("g_" + g for g in GROUPS))
    sec["second event must also differ in level"] = wald(strike_intervals(S, a, strict_level=True)[0])
    for k, v in sec.items():
        md.append(line(k, v))
    res["02_secondary"] = sec
    kept = summ[summ["end"] - summ["t1"] >= 30]
    had = kept[kept["t2"].notna()]
    res["02_counts"] = {"first_events": int(len(summ)), "observed_30d_after": int(len(kept)), "with_second": int(len(had)),
                        "median_gap_days": float((had["t2"] - had["t1"]).median()) if len(had) else None}
    md += ["", f"Counts: {len(summ)} candidates with a first event; {len(kept)} stayed under observation at least 30 days afterwards; "
           f"{len(had)} of those had an independent second event (median gap {res['02_counts']['median_gap_days']:.0f} days).", "",
           "By process (candidates observed at least 30 days after a first event: with an independent second event / all):", "",
           "| process | with second / observed | patched first event: with second / observed |", "|---|---|---|"]
    for comp in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]:
        k = kept[kept["competition"] == comp]
        kp = k[k["patched"]]
        md.append(f"| {comp} | {k['t2'].notna().sum()}/{len(k)} | {kp['t2'].notna().sum()}/{len(kp)} |")
    md.append("")

    # ---- 03
    X = cross_intervals(S, a, "core")
    r3 = bootstrap(X, cl, 20261228)
    res["03_primary"] = r3
    res["03_verdict"] = verdict(r3, practical_band=True)
    md += ["## 03. Do glue findings predict a later break of the core mathematics?", "",
           f"Primary: hazard ratio of Z = **{r3['hr']:.2f}**; attacker-cluster bootstrap 95% {f2(r3['boot_ci95'])}, 99% {f2(r3['boot_ci99'])}; "
           f"bootstrap p = {r3['boot_p_two_sided']:.4f}; failed replicates {r3['failed_share']:.3f}. First core events: "
           f"{r3['events_Z0'] + r3['events_Z1']}, of which {r3['events_Z1']} followed a glue finding; {r3['exposed_candidates']} candidates were "
           f"observed after a glue finding and before any core event.", "",
           f"**Pre-registered verdict: {res['03_verdict']}** (yes needs the 99% interval above 1; no association needs the 95% interval inside 0.5 to 2.0).",
           "", "Secondary (Wald intervals, model-based):", ""] + head
    sec3 = {}
    sec3["NGCC alone"] = wald(X[X["competition"] == "NGCC"], strata=False)
    sec3["earlier processes alone"] = wald(X[X["competition"] != "NGCC"])
    sec3["mirror: core finding, then first glue event"] = wald(cross_intervals(S, a, "glue"))
    sec3["exposure: glue other than generic-bound-cap"] = wald(cross_intervals(S, a, "core", exposure=a[(a["level"] == "glue") & (a["technique"] != "generic-bound-cap")]))
    sec3["exposure: strong glue findings"] = wald(cross_intervals(S, a, "core", exposure=a[(a["level"] == "glue") & a["strong"]]))
    sec3["outcome: strong core events"] = wald(cross_intervals(S, a, "core", outcome_rows=a[(a["level"] == "core") & a["strong"]]))
    for k, v in sec3.items():
        md.append(line(k, v))
    res["03_secondary"] = sec3
    ever = pd.DataFrame({"glue": a[a["level"] == "glue"].groupby("scheme_id").size().reindex(S.index).fillna(0) > 0,
                         "core": a[a["level"] == "core"].groupby("scheme_id").size().reindex(S.index).fillna(0) > 0,
                         "competition": S["competition"]})
    md += ["", "Candidates by ever-glue and ever-core within observation:", "",
           "| process | neither | glue only | core only | both |", "|---|---:|---:|---:|---:|"]
    res["03_table"] = {}
    for comp in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]:
        e = ever[ever["competition"] == comp]
        t = [int((~e.glue & ~e.core).sum()), int((e.glue & ~e.core).sum()), int((~e.glue & e.core).sum()), int((e.glue & e.core).sum())]
        res["03_table"][comp] = t
        md.append(f"| {comp} | {t[0]} | {t[1]} | {t[2]} | {t[3]} |")
    md.append("")

    with open(os.path.join(OUT, "second_strike.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "second_strike.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
