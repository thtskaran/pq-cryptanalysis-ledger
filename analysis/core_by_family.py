#!/usr/bin/env python3
"""Breaks of the core mathematics by design family (exploratory, added in v2.6).

Not pre-registered: the contrast was first seen in a cross-tabulation made while checking the adversarial review
of pre-registration 07 (notes/breakthrough-search/LOG.md, "After attempt 7"). The paper's family hazard ratios
(Section 4.2) are for a first severe event of any kind; this script repeats them for the first severe event that
attacks the core mathematics (coding S of level_of_excess.py) and, for contrast, for design-level events.
Cox model on time since public release, stratified by process, with type; reference family: structured lattice.
Intervals: Wald 95% and attacker-cluster bootstrap 95% (1,000 replicates, seed 20270109).
Output: analysis/out/core_by_family.md, .json
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxTimeVaryingFitter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, cluster_of, OUT  # noqa: E402

warnings.filterwarnings("ignore")
BOOT, SEED = int(os.environ.get("CORE_BY_FAMILY_BOOT") or 1000), 20270109
REF = "lattice-structured"
FAMS = ["lattice-unstructured", "code", "multivariate", "isogeny", "symmetric", "hash", "other"]


def table(S, a, level):
    rows = []
    for sid, s in S.iterrows():
        d = a[a["scheme_id"] == sid]
        if level:
            d = d[d["level"] == level]
        t = d["day"].min() if len(d) else None
        g = s["group"] if s["group"] in FAMS + [REF] else "other"
        r = {"id": sid, "competition": s["competition"], "group": g, "type_SIG": int(s["type"] == "SIG"),
             "start": 0.0, "stop": t if t is not None else s["end_days"], "event": int(t is not None)}
        for f in FAMS:
            r["f_" + f] = int(g == f)
        rows.append(r)
    return pd.DataFrame(rows)


def fit(df):
    covs = ["f_" + f for f in FAMS if df["f_" + f].sum() > 0 and df.loc[df["f_" + f] == 1, "event"].sum() > 0] + ["type_SIG"]
    m = CoxTimeVaryingFitter(penalizer=0.01)
    m.fit(df[["id", "start", "stop", "event", "competition"] + covs], id_col="id", event_col="event", start_col="start", stop_col="stop", strata=["competition"])
    return m


def main():
    S, a = load()
    cl = cluster_of(S, a)
    members = {c: cl.index[cl == c].tolist() for c in sorted(cl.unique())}
    md = ["# Breaks of the core mathematics by design family (exploratory, added in v2.6)", "",
          "Not pre-registered; first seen in a cross-tabulation. Candidates: the 215 key-encapsulation and signature candidates. "
          "\"Core\": a severe event that attacks the underlying mathematics (coding S); \"design-level\": every other severe event.", "",
          "| family group | candidates | with a core break | share | with a design-level severe finding | share | with any severe event |", "|---|---:|---:|---:|---:|---:|---:|"]
    res = {"counts": {}}
    T = {lv: table(S, a, lv) for lv in ("core", "glue", None)}
    for g in [REF] + FAMS:
        n = int((T["core"]["group"] == g).sum())
        if not n:
            continue
        c = int(T["core"].loc[T["core"]["group"] == g, "event"].sum())
        gl = int(T["glue"].loc[T["glue"]["group"] == g, "event"].sum())
        an = int(T[None].loc[T[None]["group"] == g, "event"].sum())
        res["counts"][g] = {"n": n, "core": c, "design": gl, "any": an}
        md.append(f"| {g} | {n} | {c} | {c / n:.2f} | {gl} | {gl / n:.2f} | {an} |")
    md += ["", "\"other\" includes the single braid-group candidate. Shares are over the whole observation of each candidate, which differs by process.", "",
           "## Hazard ratio against structured lattices (Cox, stratified by process, with type)", "",
           "| outcome | family | hazard ratio | Wald 95% | attacker-cluster bootstrap 95% |", "|---|---|---:|---|---|"]
    rng = np.random.default_rng(SEED)
    picks = [rng.choice(sorted(members), len(members), replace=True) for _ in range(BOOT)]
    for lv, name in (("core", "first core break"), ("glue", "first design-level severe finding"), (None, "first severe event of any kind")):
        df = T[lv]
        m = fit(df)
        by = {i: g for i, g in df.groupby("id")}
        draws = {f: [] for f in ("code", "multivariate")}
        for pick in picks:
            parts, k = [], 0
            for c in pick:
                for sid in members[c]:
                    g = by[sid].copy()
                    g["id"] = k
                    k += 1
                    parts.append(g)
            try:
                mb = fit(pd.concat(parts, ignore_index=True))
                for f in draws:
                    v = float(np.exp(mb.params_.get("f_" + f, np.nan)))
                    if np.isfinite(v) and 1e-4 < v < 1e4:
                        draws[f].append(v)
            except Exception:  # noqa: BLE001
                pass
        res[name] = {}
        for f in ("code", "multivariate"):
            r = m.summary.loc["f_" + f]
            lo, hi = np.percentile(draws[f], [2.5, 97.5]) if len(draws[f]) > 0.5 * BOOT else (np.nan, np.nan)
            res[name][f] = {"hr": float(np.exp(r["coef"])), "wald95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))],
                            "boot95": [float(lo), float(hi)], "replicates": len(draws[f])}
            md.append(f"| {name} | {f} | {np.exp(r['coef']):.2f} | [{np.exp(r['coef lower 95%']):.2f}, {np.exp(r['coef upper 95%']):.2f}] | [{lo:.2f}, {hi:.2f}] |")
    md += ["", "The model has a small ridge penalty (0.01) so that families with few events do not stop it converging; "
           "Section 4.2's model uses 0.05 and process indicators, so its figures for any severe event differ slightly from the last two rows.", ""]
    open(os.path.join(OUT, "core_by_family.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "core_by_family.json"), "w"), indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
