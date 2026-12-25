#!/usr/bin/env python3
"""What does a claimed security proof predict? (pre-registered: notes/breakthrough-search/PREREG_05_*.md)

Cox model for a candidate's first core severe event (coding S), stratified by process, with the submission-time
feature has_security_proof (yes against partial / no) and type; attacker-cluster bootstrap of the hazard ratio.
Secondary: the same for the first glue event and for the first severe event of either level.
Output: analysis/out/proof_by_level.md, .json
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxTimeVaryingFitter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, cluster_of, BOOT, OUT, LED  # noqa: E402
from level_of_excess import CODINGS  # noqa: E402

warnings.filterwarnings("ignore")


def table(S, a, F, level=None):
    rows = []
    for sid, s in S.iterrows():
        if sid not in F.index or F.loc[sid, "has_security_proof"] not in ("yes", "partial", "no"):
            continue
        d = a[a["scheme_id"] == sid]
        if level:
            d = d[d["level"] == level]
        t = d["day"].min() if len(d) else None
        rows.append({"id": sid, "competition": s["competition"], "type_SIG": int(s["type"] == "SIG"),
                     "proof": int(F.loc[sid, "has_security_proof"] == "yes"),
                     "novel": int(F.loc[sid, "assumption_novel"] == "yes"), "low_conf": F.loc[sid, "feature_confidence"] == "low",
                     "start": 0.0, "stop": t if t is not None else s["end_days"], "event": int(t is not None)})
    return pd.DataFrame(rows)


def fit(df, covs=("proof", "type_SIG"), strata=True):
    m = CoxTimeVaryingFitter()
    m.fit(df[["id", "start", "stop", "event"] + list(covs) + (["competition"] if strata else [])], id_col="id", event_col="event",
          start_col="start", stop_col="stop", strata=["competition"] if strata else None)
    return m


def wald(df, covs=("proof", "type_SIG"), strata=True):
    out = {"n": int(len(df)), "proof_yes": int(df["proof"].sum()), "events_yes": int(df.loc[df["proof"] == 1, "event"].sum()),
           "events_other": int(df.loc[df["proof"] == 0, "event"].sum())}
    try:
        r = fit(df, covs, strata).summary.loc["proof"]
        out.update({"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))], "p": float(r["p"])})
    except Exception as ex:  # noqa: BLE001
        out.update({"hr": None, "error": str(ex)[:80]})
    return out


def boot(tabs, clusters, seed):
    """Joint attacker-cluster bootstrap of the proof hazard ratio in each table of `tabs` (same resamples for all)."""
    rng = np.random.default_rng(seed)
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
            d = pd.concat(parts, ignore_index=True)
            try:
                h = float(np.exp(fit(d).params_["proof"]))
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
    out = {}
    for k in tabs:
        v = np.array(hrs[k])
        out[k] = {"boot_ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
                  "boot_ci99": [float(np.percentile(v, 0.5)), float(np.percentile(v, 99.5))],
                  "boot_p_two_sided": float(2 * min((v <= 1).mean(), (v >= 1).mean()))}
    ratio = np.array(hrs["core"]) / np.array(hrs["glue"])
    out["core_over_glue"] = {"boot_ci95": [float(np.percentile(ratio, 2.5)), float(np.percentile(ratio, 97.5))],
                             "boot_ci99": [float(np.percentile(ratio, 0.5)), float(np.percentile(ratio, 99.5))]}
    out["failed_share"] = fail / BOOT
    return out


def f2(x):
    return "n/a" if x is None else f"[{x[0]:.2f}, {x[1]:.2f}]" if isinstance(x, list) else f"{x:.2f}"


def main():
    S, a = load()
    F = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")
    cl = cluster_of(S, a)
    tabs = {"core": table(S, a, F, "core"), "glue": table(S, a, F, "glue"), "any": table(S, a, F)}
    res = {k: wald(t) for k, t in tabs.items()}
    b = boot(tabs, cl, 20261230)
    for k in tabs:
        res[k].update(b[k])
    res["core_over_glue"] = {"ratio": res["core"]["hr"] / res["glue"]["hr"], **b["core_over_glue"]}
    res["failed_share"] = b["failed_share"]
    c = res["core"]
    if b["failed_share"] > 0.10:
        verdict = "INCONCLUSIVE (more than 10% of replicates failed)"
    elif c["boot_ci99"][1] < 1:
        verdict = "YES"
    elif c["boot_ci99"][0] > 1:
        verdict = "REVERSE"
    elif c["boot_ci95"][0] > 0.5 and c["boot_ci95"][1] < 2.0:
        verdict = "NO ASSOCIATION OF PRACTICAL SIZE"
    else:
        verdict = "INCONCLUSIVE"
    res["verdict"] = verdict
    n_left_out = len(S) - len(tabs["core"])
    md = ["# What a claimed security proof predicts (pre-registration 05)", "",
          f"Candidates with a coded proof feature: {len(tabs['core'])} of {len(S)} ({n_left_out} left out); full proof claimed: {c['proof_yes']}.", "",
          "| outcome | events, proof claimed | events, partial or none | hazard ratio of a claimed proof | Wald 95% | cluster bootstrap 95% | cluster bootstrap 99% | bootstrap p |",
          "|---|---:|---:|---:|---|---|---|---:|"]
    for k, name in (("core", "first core event (primary)"), ("glue", "first glue event"), ("any", "first severe event of either level")):
        r = res[k]
        md.append(f"| {name} | {r['events_yes']} | {r['events_other']} | {f2(r['hr'])} | {f2(r['ci95'])} | {f2(r['boot_ci95'])} | {f2(r['boot_ci99'])} | {r['boot_p_two_sided']:.4f} |")
    md += ["", f"Ratio of the two hazard ratios (core / glue): {res['core_over_glue']['ratio']:.2f}, bootstrap 95% {f2(res['core_over_glue']['boot_ci95'])}, "
           f"99% {f2(res['core_over_glue']['boot_ci99'])}. Failed replicates: {b['failed_share']:.3f}.", "",
           f"**Pre-registered verdict: {verdict}** (yes needs the 99% interval for the core hazard ratio below 1).", "",
           "## Secondary (Wald intervals, model-based)", "",
           "| model | outcome | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% |", "|---|---|---:|---:|---:|---:|---:|---|"]
    sec = {}
    for k in ("core", "glue", "any"):
        t = tabs[k]
        sec[f"NGCC alone / {k}"] = wald(t[t["competition"] == "NGCC"], strata=False)
        sec[f"earlier processes / {k}"] = wald(t[t["competition"] != "NGCC"])
        sec[f"without low-confidence features / {k}"] = wald(t[~t["low_conf"]])
        sec[f"novelty added / {k}"] = wald(t, covs=("proof", "type_SIG", "novel"))
    for name, r in sec.items():
        m, o = name.split(" / ")
        md.append(f"| {m} | {o} | {r['n']} | {r['proof_yes']} | {r['events_yes']} | {r['events_other']} | {f2(r.get('hr'))} | {f2(r.get('ci95'))} |")
    res["secondary"] = sec
    md.append("")

    # ---- post hoc robustness: NOT pre-registered, run after the primary result was seen
    md += ["## Post hoc robustness of the core result (not pre-registered; run after the primary result was seen)", "",
           "| check | n | proof claimed | events, proof | events, other | hazard ratio | Wald 95% | p |", "|---|---:|---:|---:|---:|---:|---|---:|"]
    t = tabs["core"].copy()
    t["group"] = t["id"].map(S["group"])
    G = ["lattice-structured", "lattice-unstructured", "code", "multivariate", "symmetric", "isogeny", "hash"]
    for g in G:
        t["g_" + g] = (t["group"] == g).astype(int)
    gc = tuple("g_" + g for g in G)
    post = {}
    post["family group added"] = wald(t, covs=("proof", "type_SIG") + gc)
    post["family group and novelty added"] = wald(t, covs=("proof", "type_SIG", "novel") + gc)
    post["lattices left out"] = wald(t[~t["group"].str.startswith("lattice")])
    post["code-based candidates only"] = wald(t[t["group"] == "code"])
    post["multivariate candidates only"] = wald(t[t["group"] == "multivariate"])
    a1 = a.copy()
    a1["level"] = np.where(a1["technique"].isin(CODINGS["C1"]), "core", "glue")
    post["coding C1: assumption-level events"] = wald(table(S, a1, F, "core"))
    post["coding C1: design-level events"] = wald(table(S, a1, F, "glue"))
    post["strong core events only"] = wald(table(S, a[a["strong"]], F, "core"))
    post["practical core breaks only"] = wald(table(S, a[a["event_class"] == "break-practical"], F, "core"))
    post["human-credited core events only"] = wald(table(S, a[a["discoverer"] == "human"], F, "core"))
    miss = [x for x in S.index if x not in F.index or F.loc[x, "has_security_proof"] not in ("yes", "partial", "no")]
    core_ev = set(a.loc[a["level"] == "core", "scheme_id"])
    for label, fn in (("uncoded candidates imputed against the result", lambda x: "yes" if x in core_ev else "no"),
                      ("uncoded candidates imputed for the result", lambda x: "no" if x in core_ev else "yes")):
        Fx = F.reindex(S.index).copy()
        for x in miss:
            Fx.loc[x, ["has_security_proof", "assumption_novel", "feature_confidence"]] = [fn(x), "no", "low"]
        post[label] = wald(table(S, a, Fx, "core"))
    for name, r in post.items():
        md.append(f"| {name} | {r['n']} | {r['proof_yes']} | {r['events_yes']} | {r['events_other']} | {f2(r.get('hr'))} | {f2(r.get('ci95'))} | "
                  + (f"{r['p']:.4f} |" if r.get("hr") is not None else "n/a |"))
    res["post_hoc"] = post
    lev = F.reindex(t["id"])["has_security_proof"].values
    t3 = t.assign(partial=(lev == "partial").astype(int), none=(lev == "no").astype(int))
    m3 = CoxTimeVaryingFitter()
    m3.fit(t3[["id", "start", "stop", "event", "partial", "none", "type_SIG", "competition"]], id_col="id", event_col="event",
           start_col="start", stop_col="stop", strata=["competition"])
    s3 = m3.summary
    res["post_hoc_gradient"] = {k: {"hr": float(np.exp(s3.loc[k, "coef"])), "ci95": [float(np.exp(s3.loc[k, "coef lower 95%"])), float(np.exp(s3.loc[k, "coef upper 95%"]))],
                                    "n": int(t3[k].sum())} for k in ("partial", "none")}
    g3 = res["post_hoc_gradient"]
    md += ["", f"Gradient against a full proof: partial proof ({g3['partial']['n']} candidates) {g3['partial']['hr']:.2f} {f2(g3['partial']['ci95'])}; "
           f"no proof ({g3['none']['n']}) {g3['none']['hr']:.2f} {f2(g3['none']['ci95'])}.", "",
           "Proof feature by family group (candidates):", "",
           pd.crosstab(S["group"], F.reindex(S.index)["has_security_proof"].replace({"unknown": "uncoded"}).fillna("uncoded")).to_markdown(), ""]
    with open(os.path.join(OUT, "proof_by_level.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "proof_by_level.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
