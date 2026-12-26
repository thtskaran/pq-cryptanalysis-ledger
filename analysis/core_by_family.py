#!/usr/bin/env python3
"""Severe results aimed at the hardness problem, by design family (exploratory, added in v2.6).

Not pre-registered: the contrast was first seen in a cross-tabulation made while checking the adversarial review
of pre-registration 07, and was then reviewed adversarially itself (notes/breakthrough-search/
ADVERSARY_FAMILY_report.md, verdict "weakened"); this script carries the checks that review asked for.
The paper's family hazard ratios (Section 4.2) are for a first severe event of any kind. Here the outcome is the
first severe event whose technique targets the scheme's hardness problem or trapdoor ("core", coding S of
level_of_excess.py), and for contrast the first design-level severe event.
"Margin finding": a core event that was not run and whose stated cost is less than 10% below the claimed level.
Cox model on time since public release, stratified by process, with type; reference family: structured lattice.
A family with no event in the data being fitted is left out of that fit (not merged into the reference).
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
from second_strike import load, cluster_of, OUT, LED  # noqa: E402
from level_of_excess import CODINGS  # noqa: E402

warnings.filterwarnings("ignore")
BOOT, SEED = int(os.environ.get("CORE_BY_FAMILY_BOOT") or 1000), 20270109
REF = "lattice-structured"
FAMS = ["lattice-unstructured", "code", "multivariate", "isogeny", "symmetric", "hash", "other"]
SHOW = ("code", "multivariate")


def table(S, a, level, extra=None):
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
        if extra is not None:
            for c in extra.columns:
                r[c] = extra.loc[sid, c]
        rows.append(r)
    return pd.DataFrame(rows)


def fit(df, pen=0.0, more=(), strata="competition"):
    ev = df.groupby("group")["event"].sum()
    keep = [g for g in df["group"].unique() if ev.get(g, 0) > 0]
    d = df[df["group"].isin(keep)]
    covs = ["f_" + f for f in FAMS if f in keep] + ["type_SIG"] + list(more)
    covs = [c for c in covs if d[c].nunique() > 1]
    m = CoxTimeVaryingFitter(penalizer=pen)
    cols = ["id", "start", "stop", "event"] + covs + ([strata] if strata else [])
    m.fit(d[cols], id_col="id", event_col="event", start_col="start", stop_col="stop", strata=[strata] if strata else None)
    return m


def hr(df, pen=0.0, more=(), strata="competition"):
    out = {}
    try:
        s = fit(df, pen, more, strata).summary
    except Exception as ex:  # noqa: BLE001
        return {f: {"hr": None, "error": str(ex)[:60]} for f in SHOW}
    for f in SHOW:
        if "f_" + f in s.index:
            r = s.loc["f_" + f]
            out[f] = {"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))]}
        else:
            out[f] = {"hr": None}
        d = df[df["group"] == f]
        out[f]["events"] = f"{int(d['event'].sum())}/{len(d)}"
    d = df[df["group"] == REF]
    out["ref"] = f"{int(d['event'].sum())}/{len(d)}"
    return out


def cell(r):
    return "n/a" if r.get("hr") is None else f"{r['hr']:.2f} [{r['ci95'][0]:.2f}, {r['ci95'][1]:.2f}]"


def main():
    S, a = load()
    cl = cluster_of(S, a)
    members = {c: cl.index[cl == c].tolist() for c in sorted(cl.unique())}
    before = pd.to_numeric(a["sec_before_bits"], errors="coerce")
    after = pd.to_numeric(a["sec_after_bits"], errors="coerce")
    a = a.copy()
    a["margin"] = (a["level"] == "core") & (a["event_class"] != "break-practical") & before.notna() & after.notna() & ((before - after) < 0.10 * before)
    core = a[a["level"] == "core"]
    T = {"core": table(S, a, "core"), "glue": table(S, a, "glue"), "any": table(S, a, None)}
    a_sub = a[~a["margin"]]
    T["core_sub"] = table(S, a_sub, "core")
    a_run = a[a["event_class"] == "break-practical"]
    T["core_run"] = table(S, a_run, "core")
    a_c1 = a.copy()
    a_c1["level"] = np.where(a_c1["technique"].isin(CODINGS["C1"]), "core", "glue")
    T["core_c1"], T["glue_c1"] = table(S, a_c1, "core"), table(S, a_c1, "glue")
    a_mg = a.copy()
    a_mg.loc[a_mg["margin"], "level"] = "glue"
    T["glue_with_margin"] = table(S, a_mg, "glue")
    md = ["# Severe results aimed at the hardness problem, by design family (exploratory, added in v2.6)", "",
          "Not pre-registered; first seen in a cross-tabulation, then reviewed adversarially (verdict: weakened; this output carries the checks "
          "that review asked for). Candidates: the 215 key-encapsulation and signature candidates. \"Core\": a severe event whose technique "
          "targets the hardness problem or trapdoor (coding S); \"design-level\": every other severe event. A \"margin finding\" is a core event "
          "that was not run and whose stated cost is less than 10% below the claimed level.", "",
          "| family group | candidates | with a core event | share | only margin findings | with a core event that is not a margin finding | with a run core break | "
          "with a design-level severe finding | with any severe event |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    res = {"counts": {}}
    only_margin = {}
    for g in [REF] + FAMS:
        ids = T["core"].loc[T["core"]["group"] == g, "id"]
        n = len(ids)
        if not n:
            continue
        c = int(T["core"].loc[T["core"]["group"] == g, "event"].sum())
        sub = int(T["core_sub"].loc[T["core_sub"]["group"] == g, "event"].sum())
        run = int(T["core_run"].loc[T["core_run"]["group"] == g, "event"].sum())
        gl = int(T["glue"].loc[T["glue"]["group"] == g, "event"].sum())
        an = int(T["any"].loc[T["any"]["group"] == g, "event"].sum())
        om = [i for i in ids if (core["scheme_id"] == i).any() and core.loc[core["scheme_id"] == i, "margin"].all()]
        only_margin[g] = om
        res["counts"][g] = {"n": n, "core": c, "only_margin": len(om), "core_not_margin": sub, "core_run": run, "design": gl, "any": an}
        md.append(f"| {g} | {n} | {c} | {c / n:.2f} | {len(om)} | {sub} | {run} | {gl} | {an} |")
    name = S["name"] if "name" in S.columns else pd.Series(S.index, index=S.index)
    md += ["", "\"other\" includes the single braid-group candidate. Shares are over the whole observation of each candidate, which differs by process.", "",
           "Candidates whose only core events are margin findings: " + "; ".join(
               f"{g}: " + ", ".join(str(name.get(i, i)) for i in v) for g, v in only_margin.items() if v) + ".", ""]
    res["only_margin"] = {g: v for g, v in only_margin.items() if v}
    # main model with bootstrap
    rng = np.random.default_rng(SEED)
    picks = [rng.choice(sorted(members), len(members), replace=True) for _ in range(BOOT)]
    df = T["core"]
    by = {i: g for i, g in df.groupby("id")}
    draws = {f: [] for f in SHOW}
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
            vals = {f: float(np.exp(mb.params_.get("f_" + f, np.nan))) for f in SHOW}
            if all(np.isfinite(v) and 1e-3 < v < 1e3 for v in vals.values()):
                for f in SHOW:
                    draws[f].append(vals[f])
        except Exception:  # noqa: BLE001
            pass
    main_ = hr(df)
    for f in SHOW:
        lo, hi = np.percentile(draws[f], [2.5, 97.5])
        main_[f]["boot95"] = [float(lo), float(hi)]
        main_[f]["replicates"] = len(draws[f])
    res["core"] = main_
    md += ["## Hazard ratio against structured lattices (Cox, stratified by process, with type)", "",
           f"First core event, no penalty: code-based {cell(main_['code'])}, attacker-cluster bootstrap 95% [{main_['code']['boot95'][0]:.2f}, "
           f"{main_['code']['boot95'][1]:.2f}]; multivariate {cell(main_['multivariate'])}, bootstrap [{main_['multivariate']['boot95'][0]:.2f}, "
           f"{main_['multivariate']['boot95'][1]:.2f}] ({main_['code']['replicates']} of {BOOT} replicates converged). Wald intervals below.", "",
           "| outcome or model | structured lattice | code-based | hazard ratio | multivariate | hazard ratio |", "|---|---|---|---|---|---|"]
    F = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")
    P = pd.read_csv(os.path.join(LED, "proof_statement", "final.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")
    X = pd.DataFrame(index=S.index)
    X["novel"] = [int(F["assumption_novel"].get(i, "") == "yes") for i in S.index]
    X["prior"] = [int(F["has_prior_pq_designer"].get(i, "") == "yes") for i in S.index]
    X["own"] = [int(P["theorem"].get(i, "") == "full" and P["assumption"].get(i, "") != "standard") for i in S.index]
    X["notfull"] = [int(P["theorem"].get(i, "") != "full") for i in S.index]
    Tadj = table(S, a, "core", X)
    three = lambda d: d[d["group"].isin([REF, "code", "multivariate"])]  # noqa: E731
    rows = [("first core event (as above)", main_),
            ("the same, ridge penalty 0.01", hr(df, 0.01)),
            ("the same, ridge penalty 0.05 (the penalty of Section 4.2)", hr(df, 0.05)),
            ("core events that are not margin findings", hr(T["core_sub"])),
            ("core breaks that were run", hr(T["core_run"])),
            ("core, technique coding C1", hr(T["core_c1"])),
            ("core, adjusted for a novel assumption, an own assumption, a prior designer and no full statement", hr(Tadj, more=("novel", "own", "prior", "notfull"))),
            ("core, three earlier processes, these three families only", hr(three(df[df["competition"] != "NGCC"]))),
            ("core, NGCC alone, these three families only", hr(three(df[df["competition"] == "NGCC"]), strata=None)),
            ("core not margin, NGCC alone, these three families only", hr(three(T["core_sub"][T["core_sub"]["competition"] == "NGCC"]), strata=None)),
            ("first design-level severe finding (coding S)", hr(T["glue"])),
            ("design-level, technique coding C1", hr(T["glue_c1"])),
            ("design-level with margin findings counted as design-level", hr(T["glue_with_margin"])),
            ("first severe event of any kind", hr(T["any"]))]
    for nm, r in rows:
        res[nm] = r
        md.append(f"| {nm} | {r.get('ref', '')} | {r['code'].get('events', '')} | {cell(r['code'])} | {r['multivariate'].get('events', '')} | {cell(r['multivariate'])} |")
    md += ["", "Events are candidates with the event over candidates in the fit. Section 4.2's model for any severe event uses process indicators "
           "and a ridge penalty of 0.05, so its figures (2.0 and 2.1) differ from the last row.", ""]
    open(os.path.join(OUT, "core_by_family.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "core_by_family.json"), "w"), indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
