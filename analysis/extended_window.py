#!/usr/bin/env python3
"""NGCC at 95 days: a sensitivity analysis beyond the 2026-12-07 cut-off (added in v2.2).

The main analysis stops at 2026-12-07, when NGCC had 78 days of follow-up. The NGCC tracker has since published
findings to 2026-12-24 (data/ledger/ngcc_tracker_after_cutoff.csv, classified but not merged). This script asks
whether the cohort comparison changes when NGCC is followed for 95 days instead of 78.

Only NGCC needs data beyond the cut-off for this: every candidate of the three earlier processes passed its 95th
day years ago, so their first-95-day outcomes are already complete in the ledger. Nothing here extends the
follow-up of the earlier cohorts, and no result outside this file uses the held-back rows.

Limits: the 17 extra days of NGCC come from one tracker only (no search of ePrint or the ICCS forum for that
period), and the attacker groups of the new first events are single-coder labels.

Output: analysis/out/extended_window.md and .json
"""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ngcc_tracker_update as upd  # noqa: E402
import rate_ratios_78d as rr       # noqa: E402
import survival as sv              # noqa: E402

ROOT = os.path.dirname(HERE)
LED = os.path.join(ROOT, "data", "ledger")
OUT = os.path.join(ROOT, "analysis", "out")
NEW_CUTOFF = pd.Timestamp("2026-12-24")
VARIANTS = [("all severe", {}), ("harmonised", {"harmonised": True}), ("strong", {"strong": True}),
            ("practical breaks only", {"practical": True})]


def table(S, A, window, today, **kw):
    old = sv.TODAY
    sv.TODAY = today
    try:
        T = sv.build_table(S, A, **kw)
    finally:
        sv.TODAY = old
    T = T[T["type"].isin(["KEM", "SIG"])].copy()
    T["Tw"] = np.minimum(T["T_days"], window)
    T["ew"] = T["event"] & (T["T_days"] <= window)
    return T


def main():
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    H = pd.read_csv(os.path.join(LED, "ngcc_tracker_after_cutoff.csv"), dtype=str, keep_default_na=False)
    A95 = pd.concat([A, H.reindex(columns=A.columns, fill_value="")], ignore_index=True)

    # attacker group of each scheme's first severe event, with the held-back rows' single-coder labels added
    tech = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)[["scheme_id", "event_date", "attacker_group"]]
    H["fid"] = H["notes"].str.extract(r"^\[([a-z]+-\d+-\d+)\]")[0]
    extra = []
    for r in H[H["event_class"].isin(upd.SEVERE)].to_dict("records"):
        grp = upd.DECISIONS[r["fid"]][2] if r["fid"] in upd.DECISIONS else upd.LEAD_TECHNIQUES[r["fid"]][1]
        extra.append({"scheme_id": r["scheme_id"], "event_date": r["event_date"], "attacker_group": grp})
    tech = pd.concat([tech, pd.DataFrame(extra)], ignore_index=True)
    tech["d"] = pd.to_datetime(tech["event_date"], errors="coerce")
    cmap = tech.sort_values("d", kind="stable").groupby("scheme_id")["attacker_group"].first()
    rr.cluster_map = lambda: cmap

    md = ["# NGCC at 95 days (sensitivity beyond the 2026-12-07 cut-off)", "",
          "Risk of a first event within the window, NGCC against the two NIST cohorts. The 78-day rows repeat the main "
          "analysis; the 95-day rows follow NGCC to 2026-12-24 using the tracker findings published after the cut-off "
          f"({len(H)} rows, {int(H['event_class'].isin(upd.SEVERE).sum())} severe). Earlier cohorts' first 95 days are "
          "complete in the ledger. Intervals: Katz, and attacker-cluster bootstrap (5,000 replicates).", "",
          "| definition | window | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [Katz] [cluster] | NGCC / 2017 [Katz] [cluster] |",
          "|---|---|---:|---:|---:|---|---|"]
    res = {}
    for name, kw in VARIANTS:
        for window, attacks, today in ((78, A, sv.TODAY), (95, A95, NEW_CUTOFF)):
            T = table(S, attacks, window, today, **kw)
            g = T.groupby("competition").agg(n=("scheme_id", "size"), e=("ew", "sum"))
            R = rr.risk_and_cluster(T).set_index("comparison")
            cell = lambda c: f"{R.loc[c, 'risk ratio']:.2f} {R.loc[c, 'Katz 95% CI']} {R.loc[c, 'attacker-cluster 95% CI']}"
            md.append(f"| {name} | {window} d | {int(g.loc['NGCC', 'e'])}/{int(g.loc['NGCC', 'n'])} | "
                      f"{int(g.loc['NIST-ADDSIG', 'e'])}/{int(g.loc['NIST-ADDSIG', 'n'])} | "
                      f"{int(g.loc['NIST-PQC', 'e'])}/{int(g.loc['NIST-PQC', 'n'])} | {cell('NGCC / NIST-ADDSIG')} | {cell('NGCC / NIST-PQC')} |")
            res[f"{name}|{window}"] = {"ngcc": [int(g.loc["NGCC", "e"]), int(g.loc["NGCC", "n"])],
                                       "addsig": [int(g.loc["NIST-ADDSIG", "e"]), int(g.loc["NIST-ADDSIG", "n"])],
                                       "nist": [int(g.loc["NIST-PQC", "e"]), int(g.loc["NIST-PQC", "n"])],
                                       "rr_addsig": float(R.loc["NGCC / NIST-ADDSIG", "risk ratio"]),
                                       "rr_addsig_cluster": R.loc["NGCC / NIST-ADDSIG", "attacker-cluster 95% CI"],
                                       "rr_nist": float(R.loc["NGCC / NIST-PQC", "risk ratio"]),
                                       "rr_nist_cluster": R.loc["NGCC / NIST-PQC", "attacker-cluster 95% CI"]}
    # which NGCC candidates gain a first event in days 79-95
    t78 = table(S, A, 78, sv.TODAY); t95 = table(S, A95, 95, NEW_CUTOFF)
    a = set(t78[(t78["competition"] == "NGCC") & t78["ew"]]["scheme_id"]); b = set(t95[(t95["competition"] == "NGCC") & t95["ew"]]["scheme_id"])
    gained = sorted(b - a)
    md += ["", f"NGCC candidates with a first severe event in days 79 to 95 (all severe): {len(gained)}"
           + (": " + ", ".join(gained) if gained else "") + ".", ""]
    res["gained_all_severe"] = gained
    with open(os.path.join(OUT, "extended_window.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "extended_window.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
