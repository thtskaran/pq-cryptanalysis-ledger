#!/usr/bin/env python3
"""Blind re-coding check of the proof feature (data/ledger/proof_recode/PROTOCOL.md).

Compares has_security_proof in scheme_features.csv with a blind second coding of 64 sampled candidates
(data/ledger/proof_recode/coder2.csv): agreement and kappa for yes against partial-or-no, whether disagreement is
related to having a core event, and the attempt-5 hazard ratio with the re-coded values substituted.
Output: analysis/out/proof_recode_check.md, .json
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, LED, OUT  # noqa: E402
from proof_by_level import table, wald  # noqa: E402

warnings.filterwarnings("ignore")


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in set(x) | set(y))
    return po, (po - pe) / (1 - pe)


def main():
    S, a = load()
    F = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False).set_index("scheme_id")
    path = os.path.join(LED, "proof_recode", "coder2.csv")
    md = ["# Blind re-coding of the proof feature", ""]
    if not os.path.exists(path):
        md.append("coder2.csv is not present; nothing to compare.")
        open(os.path.join(OUT, "proof_recode_check.md"), "w").write("\n".join(md) + "\n")
        return
    C = pd.read_csv(path, dtype=str, keep_default_na=False).set_index("scheme_id")
    got = C[C["code"].isin(["yes", "partial", "no"])]
    d = pd.DataFrame({"c1": F.reindex(got.index)["has_security_proof"], "c2": got["code"], "competition": S["competition"].reindex(got.index),
                      "confidence": got["confidence"]})
    d["b1"], d["b2"] = (d["c1"] == "yes").astype(int), (d["c2"] == "yes").astype(int)
    core_ev = set(a.loc[a["level"] == "core", "scheme_id"])
    d["core_event"] = [i in core_ev for i in d.index]
    po3, k3 = kappa(d["c1"], d["c2"])
    po2, k2 = kappa(d["b1"], d["b2"])
    dis = d[d["b1"] != d["b2"]]
    tab = [[int(((d["b1"] != d["b2"]) & d["core_event"]).sum()), int(((d["b1"] == d["b2"]) & d["core_event"]).sum())],
           [int(((d["b1"] != d["b2"]) & ~d["core_event"]).sum()), int(((d["b1"] == d["b2"]) & ~d["core_event"]).sum())]]
    pf = float(fisher_exact(tab)[1])
    # direction of disagreements among candidates with a core event: did coder 1 code them "not yes" more often than coder 2?
    ev = d[d["core_event"]]
    dir_ev = {"coder1_yes_coder2_not": int(((ev.b1 == 1) & (ev.b2 == 0)).sum()), "coder1_not_coder2_yes": int(((ev.b1 == 0) & (ev.b2 == 1)).sum())}
    ne = d[~d["core_event"]]
    dir_ne = {"coder1_yes_coder2_not": int(((ne.b1 == 1) & (ne.b2 == 0)).sum()), "coder1_not_coder2_yes": int(((ne.b1 == 0) & (ne.b2 == 1)).sum())}
    base = wald(table(S, a, F, "core"))
    Fs = F.copy()
    for i in d.index:
        Fs.loc[i, "has_security_proof"] = d.loc[i, "c2"]
    sub = wald(table(S, a, Fs, "core"))
    only1 = wald(table(S.loc[d.index], a, F, "core"))
    only2 = wald(table(S.loc[d.index], a, Fs, "core"))
    res = {"sampled": int(len(C)), "coded": int(len(d)), "unobtainable": int((C["code"] == "unobtainable").sum()),
           "agreement3": po3, "kappa3": k3, "agreement_yes_vs_not": po2, "kappa_yes_vs_not": k2, "disagreements": int(len(dis)),
           "fisher_p_disagreement_vs_core_event": pf, "direction_core_event": dir_ev, "direction_no_core_event": dir_ne,
           "hr_original": base, "hr_substituted": sub, "hr_sample_original": only1, "hr_sample_recoded": only2}
    f = lambda r: "n/a" if r.get("hr") is None else f"{r['hr']:.2f} [{r['ci95'][0]:.2f}, {r['ci95'][1]:.2f}]"  # noqa: E731
    md += [f"Sampled: {len(C)}; specifications obtained and coded by the second coder: {len(d)}; unobtainable: {res['unobtainable']}.", "",
           f"Agreement on yes against partial-or-no: **{po2:.2f}**, Cohen's kappa **{k2:.2f}**. On the three codes: {po3:.2f}, kappa {k3:.2f}.", "",
           pd.crosstab(d["c1"].rename("feature file"), d["c2"].rename("blind second coder")).to_markdown(), "",
           "By process (agree / coded): " + ", ".join(f"{c} {int((g.b1 == g.b2).sum())}/{len(g)}" for c, g in d.groupby("competition")) + ".", "",
           f"Disagreements on yes against not: {len(dis)}. Among candidates with a core event: feature file yes and second coder not, "
           f"{dir_ev['coder1_yes_coder2_not']}; feature file not and second coder yes, {dir_ev['coder1_not_coder2_yes']}. Among candidates without: "
           f"{dir_ne['coder1_yes_coder2_not']} and {dir_ne['coder1_not_coder2_yes']}. Disagreement against having a core event, Fisher exact p = {pf:.3f}.", "",
           "Hazard ratio of a claimed proof for the first core event (Wald 95%):", "",
           f"- all 200 candidates, feature file as it is: {f(base)};",
           f"- all 200, with the second coder's value substituted for the {len(d)} re-coded candidates: {f(sub)};",
           f"- the re-coded candidates alone, feature file: {f(only1)}; second coder: {f(only2)}.", "",
           "Disagreements:", "", "| candidate | feature file | second coder | core event | second coder's confidence |", "|---|---|---|---|---|"]
    for i, r in dis.iterrows():
        md.append(f"| {i} | {r['c1']} | {r['c2']} | {'yes' if r['core_event'] else 'no'} | {r['confidence']} |")
    md.append("")
    open(os.path.join(OUT, "proof_recode_check.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "proof_recode_check.json"), "w"), indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
