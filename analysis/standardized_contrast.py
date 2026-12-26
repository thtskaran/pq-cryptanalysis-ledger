#!/usr/bin/env python3
"""Does the family contrast survive a submission-maturity adjustment? (added in v2.2)

Section 4.2 reports that code-based and multivariate candidates fail faster than structured lattices. A reviewer's
objection is that this compares unlike things: families differ in how new their assumptions were at submission.
This script standardises the one-year risk of a first event over `assumption_novel` (scheme_features.csv), so that
each family is evaluated at the same mix of novel and established assumptions, and reports where that adjustment
is and is not supported by the data.

Population: pre-NGCC KEM/signature candidates in the code, multivariate and structured-lattice groups with a coded
`assumption_novel` (NGCC is excluded: 78 days of follow-up cannot identify a one-year risk).

For each endpoint (all severe, strong, practical) and each focal family it reports
  * the unstandardised one-year contrast (focal minus structured lattice);
  * the contrast standardised to the observed novelty mix, by Kaplan-Meier and by Aalen-Johansen (non-security
    elimination as a competing event);
  * percentile intervals from a cluster bootstrap, resampling whole attacker groups and, separately, whole sources
    of each scheme's first event under that endpoint (a scheme without an event is its own cluster); 95% and
    Bonferroni-adjusted for the six endpoint-by-family contrasts;
  * how much of the contrast the novel stratum supplies, the contrast at an all-established and an all-novel
    target, and the contrast with each process left out;
  * the family-by-proof table that shows why the same adjustment for security proofs is not identified.

Idea and first implementation: an Argus Lab re-analysis of the v2.1 artifact (12-13 December 2026). This is an
independent re-implementation on the artifact's own survival.build_table.

Output: analysis/out/standardized_contrast.md and .json
"""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survival as sv  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "analysis", "out")
FAMILIES = ["code", "multivariate"]
REF = "lattice-structured"
ENDPOINTS = [("severe", {}), ("strong", {"strong": True}), ("practical", {"practical": True})]
HORIZON = 1.0   # years
B = 5000
SEED = 11
N_PRIMARY = len(ENDPOINTS) * len(FAMILIES)


# ------------------------------------------------------------------ estimators
def km_risk(t, e, horizon=HORIZON):
    """1 - Kaplan-Meier at `horizon`. NaN if nobody is at risk."""
    if len(t) == 0:
        return np.nan
    order = np.lexsort((~e, t))            # at a tied time, events before censorings
    t, e = t[order], e[order]
    n = len(t)
    surv = 1.0
    for i in range(n):
        if t[i] > horizon:
            break
        if e[i]:
            surv *= 1.0 - 1.0 / (n - i)
    return 1.0 - surv


def aj_risk(t, code, horizon=HORIZON):
    """Aalen-Johansen cumulative incidence of cause 1 at `horizon`; cause 2 (non-security elimination) competes."""
    if len(t) == 0:
        return np.nan
    order = np.lexsort((code == 0, t))     # at a tied time, events (either cause) before censorings
    t, code = t[order], code[order]
    n = len(t)
    surv, cif = 1.0, 0.0                   # surv: all-cause survival just before each time
    i = 0
    while i < n and t[i] <= horizon:
        j = i
        while j < n and t[j] == t[i]:
            j += 1
        at_risk = n - i
        d1 = int((code[i:j] == 1).sum())
        d2 = int((code[i:j] == 2).sum())
        cif += surv * d1 / at_risk
        surv *= 1.0 - (d1 + d2) / at_risk
        i = j
    return cif


def cell_risks(D, estimator):
    """One-year risk in every family-by-novelty cell."""
    out = {}
    for g in FAMILIES + [REF]:
        for nv in ("no", "yes"):
            d = D[(D["group"].values == g) & (D["assumption_novel"].values == nv)]
            if estimator == "km":
                out[g, nv] = km_risk(d["T_years"].to_numpy(float), d["event"].to_numpy(bool))
            else:
                out[g, nv] = aj_risk(d["T_years"].to_numpy(float), d["cause"].to_numpy(int))
    return out


def standardised(risks, weights):
    """Focal-minus-reference contrast at the novelty mix `weights` (NaN if a needed cell is empty)."""
    out = {}
    for g in FAMILIES:
        out[g] = sum(w * (risks[g, nv] - risks[REF, nv]) for nv, w in weights.items() if w > 0)
    return out


def crude(D, estimator):
    out = {}
    for g in FAMILIES + [REF]:
        d = D[D["group"].values == g]
        out[g] = (km_risk(d["T_years"].to_numpy(float), d["event"].to_numpy(bool)) if estimator == "km"
                  else aj_risk(d["T_years"].to_numpy(float), d["cause"].to_numpy(int)))
    return {g: out[g] - out[REF] for g in FAMILIES}


# ------------------------------------------------------------------ data
def load():
    S = pd.read_csv(os.path.join(ROOT, "data", "ledger", "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"), dtype=str, keep_default_na=False)
    F = pd.read_csv(os.path.join(ROOT, "data", "ledger", "scheme_features.csv"), dtype=str, keep_default_na=False)
    T = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attack_techniques.csv"), dtype=str, keep_default_na=False)
    return S, A, F, T


def population(S, A, F, **kw):
    D = sv.build_table(S, A, **kw).merge(
        F[["scheme_id", "assumption_novel", "has_security_proof"]], on="scheme_id", how="left")
    D = D[(D["competition"] != "NGCC") & D["type"].isin(["KEM", "SIG"]) & D["group"].isin(FAMILIES + [REF])].copy()
    n_before = len(D)
    D = D[D["assumption_novel"].isin(["yes", "no"])].copy()
    stop = D["final_status"].isin(["eliminated", "withdrawn", "merged"])
    D["cause"] = np.where(D["event"], 1, np.where(stop, 2, 0))
    return D.reset_index(drop=True), n_before


def add_clusters(D, A, T):
    """Attacker group and source of each scheme's first event under this endpoint; event-free schemes stand alone."""
    T = T.copy()
    T["d"] = pd.to_datetime(T["event_date"], errors="coerce")
    A = A.copy()
    A["d"] = pd.to_datetime(A["event_date"], errors="coerce")
    first_any = T.sort_values("d", kind="stable").groupby("scheme_id")["attacker_group"].first()
    att, src = [], []
    for sid, ev, when in zip(D["scheme_id"], D["event"], D["sev"]):
        if not ev:
            att.append("scheme:" + sid); src.append("scheme:" + sid); continue
        t = T[(T["scheme_id"] == sid) & (T["d"] == when)]
        att.append(sorted(t["attacker_group"])[0] if len(t) else first_any.get(sid, "scheme:" + sid))
        a = A[(A["scheme_id"] == sid) & (A["d"] == when) & A["event_class"].isin(sv.SEVERE)]
        src.append(sorted(a["source"])[0] if len(a) and sorted(a["source"])[0] else "scheme:" + sid)
    D["attacker_cluster"], D["source_cluster"] = att, src
    return D


def bootstrap(D, cluster_col, weights, rng):
    """Resample whole clusters. Returns draws[estimator][family] (NaN where a cell was empty in the draw)."""
    groups = [g.index.to_numpy() for _, g in D.groupby(cluster_col, sort=True)]
    cols = {c: D[c].to_numpy() for c in ("group", "assumption_novel", "T_years", "event", "cause")}
    draws = {est: {g: np.empty(B) for g in FAMILIES} for est in ("km", "aj")}
    for b in range(B):
        idx = np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])
        d = pd.DataFrame({c: v[idx] for c, v in cols.items()})
        for est in ("km", "aj"):
            c = standardised(cell_risks(d, est), weights)
            for g in FAMILIES:
                draws[est][g][b] = c[g]
    return draws


def interval(x, alpha):
    ok = x[~np.isnan(x)]
    lo, hi = np.percentile(ok, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(lo), float(hi), int(np.isnan(x).sum())


def fmt(v):
    return "n/a" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:+.3f}"


def ci(lo, hi):
    return f"[{lo:+.3f}, {hi:+.3f}]"


# ------------------------------------------------------------------ main
def main():
    S, A, F, T = load()
    md, res = [], {"horizon_years": HORIZON, "bootstrap_replicates": B, "endpoints": {}}
    md += ["# Family contrast standardised for assumption novelty (v2.2)", "",
           "One-year risk of a first event, focal family minus structured lattice, in pre-NGCC KEM/signature "
           "candidates. *Standardised* evaluates every family at the same mix of novel and established assumptions "
           "(the observed mix). Intervals are percentile intervals from a cluster bootstrap "
           f"({B:,} replicates; whole attacker groups, or whole sources, of each scheme's first event). "
           f"*Bonferroni* adjusts for the {N_PRIMARY} endpoint-by-family contrasts.", ""]

    rng = np.random.default_rng(SEED)
    headline_rows, detail = [], []
    for name, kw in ENDPOINTS:
        D, n_before = population(S, A, F, **kw)
        D = add_clusters(D, A, T)
        weights = D["assumption_novel"].value_counts(normalize=True).to_dict()
        counts = D.groupby(["group", "assumption_novel"]).size().unstack(fill_value=0)
        events = D[D["event"] & (D["T_years"] <= HORIZON)].groupby(["group", "assumption_novel"]).size().unstack(fill_value=0)
        ep = {"n": int(len(D)), "n_before_novelty_filter": int(n_before),
              "weights": {k: round(v, 6) for k, v in weights.items()},
              "cells": {g: {nv: int(counts.loc[g, nv]) for nv in ("no", "yes")} for g in FAMILIES + [REF]},
              "events_within_horizon": {g: {nv: int(events.loc[g, nv]) if (g in events.index and nv in events.columns) else 0
                                            for nv in ("no", "yes")} for g in FAMILIES + [REF]},
              "attacker_clusters": int(D["attacker_cluster"].nunique()), "source_clusters": int(D["source_cluster"].nunique()),
              "families": {}}
        risks = {est: cell_risks(D, est) for est in ("km", "aj")}
        point = {est: standardised(risks[est], weights) for est in ("km", "aj")}
        unadj = {est: crude(D, est) for est in ("km", "aj")}
        boots = {col: bootstrap(D, col, weights, rng) for col in ("attacker_cluster", "source_cluster")}
        for g in FAMILIES:
            fam = {"unstandardised_km": round(unadj["km"][g], 6), "unstandardised_aj": round(unadj["aj"][g], 6)}
            for est in ("km", "aj"):
                fam[f"standardised_{est}"] = round(point[est][g], 6)
                for col in ("attacker_cluster", "source_cluster"):
                    lo, hi, und = interval(boots[col][est][g], 0.05)
                    blo, bhi, _ = interval(boots[col][est][g], 0.05 / N_PRIMARY)
                    fam[f"{est}_{col}"] = {"ci95": [round(lo, 6), round(hi, 6)], "bonferroni": [round(blo, 6), round(bhi, 6)],
                                           "undefined_draws": und}
            # where the standardised KM contrast comes from, and what it is at other target mixes
            parts = {nv: weights[nv] * (risks["km"][g, nv] - risks["km"][REF, nv]) for nv in ("no", "yes")}
            fam["novel_stratum_share_km"] = round(parts["yes"] / point["km"][g], 4) if point["km"][g] else None
            for label, nv in (("all_established", "no"), ("all_novel", "yes")):
                tgt = {nv: 1.0}
                v = standardised(risks["km"], tgt)[g]
                sub = {}
                for col in ("attacker_cluster", "source_cluster"):
                    d = D[D["assumption_novel"] == nv]
                    x = np.empty(2000)
                    groups = [q.index.to_numpy() for _, q in d.groupby(col, sort=True)]
                    arr = {c: d[c] for c in ("group", "assumption_novel", "T_years", "event", "cause")}
                    for b in range(2000):
                        idx = np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])
                        x[b] = standardised(cell_risks(pd.DataFrame({c: s.loc[idx].to_numpy() for c, s in arr.items()}), "km"), tgt)[g]
                    lo, hi, und = interval(x, 0.05)
                    sub[col] = {"ci95": [round(lo, 6), round(hi, 6)], "undefined_draws": und}
                fam[f"target_{label}_km"] = {"contrast": round(v, 6), **sub}
            # leave one process out (weights stay at the full-population mix)
            fam["leave_one_process_out_km"] = {}
            for proc in sorted(D["competition"].unique()):
                fam["leave_one_process_out_km"][proc] = round(
                    standardised(cell_risks(D[D["competition"] != proc], "km"), weights)[g], 6)
            ep["families"][g] = fam
            a, s = fam["km_attacker_cluster"], fam["km_source_cluster"]
            aj_a, aj_s = fam["aj_attacker_cluster"], fam["aj_source_cluster"]
            robust = min(a["bonferroni"][0], s["bonferroni"][0], aj_a["bonferroni"][0], aj_s["bonferroni"][0]) > 0
            fam["positive_under_all_four_bonferroni"] = bool(robust)
            headline_rows.append(
                f"| {name} | {g} | {fmt(fam['unstandardised_km'])} | {fmt(fam['standardised_km'])} | "
                f"{ci(*a['ci95'])} | {ci(*s['ci95'])} | {fmt(fam['standardised_aj'])} | {ci(*aj_a['ci95'])} | "
                f"{ci(*aj_s['ci95'])} | {'yes' if robust else 'no'} |")
            detail.append(
                f"| {name} | {g} | {ci(*a['bonferroni'])} | {ci(*s['bonferroni'])} | {ci(*aj_a['bonferroni'])} | "
                f"{ci(*aj_s['bonferroni'])} | {100 * fam['novel_stratum_share_km']:.0f}% | "
                f"{fmt(fam['target_all_established_km']['contrast'])} {ci(*fam['target_all_established_km']['attacker_cluster']['ci95'])} | "
                f"{fmt(fam['target_all_novel_km']['contrast'])} {ci(*fam['target_all_novel_km']['attacker_cluster']['ci95'])} | "
                + ", ".join(f"{p} {fmt(v)}" for p, v in fam["leave_one_process_out_km"].items()) + " |")
        res["endpoints"][name] = ep

    ep0 = res["endpoints"]["severe"]
    md += [f"Population: {ep0['n']} candidates ({ep0['n_before_novelty_filter']} before dropping those with no coded "
           f"novelty); observed mix {ep0['weights']['no']:.3f} established, {ep0['weights']['yes']:.3f} novel.", "",
           "Schemes per cell (established / novel): " + "; ".join(
               f"{g} {ep0['cells'][g]['no']} / {ep0['cells'][g]['yes']}" for g in FAMILIES + [REF]) + ".", "",
           "## Table S1. One-year contrasts against structured lattices", "",
           "| endpoint | family | unstandardised (KM) | standardised (KM) | 95% CI, attacker clusters | 95% CI, source clusters | "
           "standardised (AJ) | 95% CI, attacker | 95% CI, source | positive in all four Bonferroni intervals |",
           "|---|---|---:|---:|---|---|---:|---|---|---|"] + headline_rows + [""]
    md += ["## Table S2. Bonferroni intervals, where the contrast comes from, and other targets", "",
           "| endpoint | family | KM, attacker | KM, source | AJ, attacker | AJ, source | share from novel stratum | "
           "all-established target [95% CI] | all-novel target [95% CI] | standardised KM with one process left out |",
           "|---|---|---|---|---|---|---:|---|---|---|"] + detail + [""]
    md += ["Events within one year per cell (established / novel): " + "; ".join(
        f"**{name}** " + ", ".join(f"{g} {res['endpoints'][name]['events_within_horizon'][g]['no']} / "
                                    f"{res['endpoints'][name]['events_within_horizon'][g]['yes']}" for g in FAMILIES + [REF])
        for name, _ in ENDPOINTS) + ".", ""]

    # ---- why the same adjustment for security proofs is not identified
    D, _ = population(S, A, F)
    proof = D["has_security_proof"].where(D["has_security_proof"].isin(["yes", "partial", "no"]), "unknown")
    tab = pd.crosstab(D["group"], proof).reindex(index=FAMILIES + [REF], columns=["yes", "partial", "no", "unknown"], fill_value=0)
    res["proof_support"] = {g: {c: int(tab.loc[g, c]) for c in tab.columns} for g in tab.index}
    md += ["## Table S3. Security proofs: the adjustment that cannot be made", "",
           "Candidates by family and `has_security_proof`:", "", tab.to_markdown(), "",
           f"Structured lattices without a proof: {int(tab.loc[REF, 'no'])}. A contrast standardised over proof status "
           "needs every family in every proof stratum, so it is not identified in this ledger: whether a security "
           "proof lowers the risk of a break cannot be separated from family here.", ""]

    with open(os.path.join(OUT, "standardized_contrast.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "standardized_contrast.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
