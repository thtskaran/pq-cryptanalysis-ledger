#!/usr/bin/env python3
"""How much of the strong-definition cohort comparison depends on cost recording? (added in v2.2)

v2.1 found no detectable NGCC excess under the strong definition, and said that definition under-registers NGCC
because the tracker's report recorded almost no costs. v2.2 codes the costs the tracker now states (two independent
passes, data/ledger/ngcc_costs/). This script reports the 78-day comparison under:

  A  v2.1 coding: NGCC tracker costs unknown (reproduces the v2.1 row);
  B  coded costs, strong = practical, or a theoretical break / category drop with a stated cost below 2^128;
  C  as B with a margin: the stated cost must be below 2^120 (at least 8 bits under 2^128), every cohort;
  D  as B, but an NGCC finding does not count if its cost is conditional (it needs a stated number of signatures or
     sessions, holds only in a stated model, or touches only a verifier written from the specification);
  E  C and D together.

C applies to all cohorts. D and E tighten NGCC only (the conditional flag was coded for NGCC alone), so they are
deliberately conservative about the NGCC excess.

Output: analysis/out/strong_definition_sensitivity.md and .json
"""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rate_ratios_78d as rr  # noqa: E402
import survival as sv         # noqa: E402

ROOT = os.path.dirname(HERE)
LED = os.path.join(ROOT, "data", "ledger")
OUT = os.path.join(ROOT, "analysis", "out")
W = 78


def table(S, A):
    T = sv.build_table(S, A, strong=True)
    T = T[T["type"].isin(["KEM", "SIG"])].copy()
    T["Tw"] = np.minimum(T["T_days"], W)
    T["ew"] = T["event"] & (T["T_days"] <= W)
    return T


def main():
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    F = pd.read_csv(os.path.join(LED, "ngcc_costs", "final.csv"), dtype=str, keep_default_na=False).set_index("finding_id")
    fid = A["notes"].str.extract(r"^\[([a-z]+-\d+-\d+)\]")[0]
    coded = fid.isin(F.index)
    bits = pd.to_numeric(A["sec_after_bits"], errors="coerce")
    cond = fid.map(F["conditional"]).fillna("no")

    def variant(blank):
        B = A.copy()
        B.loc[blank, "sec_after_bits"] = "unknown"
        return B

    variants = [
        ("A", "v2.1 coding (NGCC tracker costs unknown)", variant(coded)),
        ("B", "coded costs, below 2^128", A),
        ("C", "coded costs, below 2^120 (all cohorts)", variant(bits >= 120)),
        ("D", "below 2^128, NGCC conditional findings excluded", variant(coded & (cond != "no"))),
        ("E", "below 2^120 and NGCC conditional findings excluded", variant((bits >= 120) | (coded & (cond != "no")))),
    ]
    md = ["# Strong definition: sensitivity of the 78-day cohort comparison to cost recording", "",
          f"Costs coded for {len(F)} NGCC severe tracker findings ({int((F['sec_after_bits'] != 'unknown').sum())} state a cost; "
          f"{int((pd.to_numeric(F['sec_after_bits'], errors='coerce') < 128).sum())} below 2^128). "
          "Risk of a first strong event within 78 days; Katz and attacker-cluster bootstrap (5,000 replicates) 95% intervals.", "",
          "| | definition | NGCC | 2023 signatures | NIST 2017 | NGCC / 2023 [Katz] [cluster] | NGCC / 2017 [Katz] [cluster] |",
          "|---|---|---:|---:|---:|---|---|"]
    res = {}
    for key, label, B in variants:
        T = table(S, B)
        g = T.groupby("competition").agg(n=("scheme_id", "size"), e=("ew", "sum"))
        R = rr.risk_and_cluster(T).set_index("comparison")
        cell = lambda c: f"{R.loc[c, 'risk ratio']:.2f} {R.loc[c, 'Katz 95% CI']} {R.loc[c, 'attacker-cluster 95% CI']}"
        md.append(f"| {key} | {label} | {int(g.loc['NGCC', 'e'])}/{int(g.loc['NGCC', 'n'])} | {int(g.loc['NIST-ADDSIG', 'e'])}/{int(g.loc['NIST-ADDSIG', 'n'])} | "
                  f"{int(g.loc['NIST-PQC', 'e'])}/{int(g.loc['NIST-PQC', 'n'])} | {cell('NGCC / NIST-ADDSIG')} | {cell('NGCC / NIST-PQC')} |")
        res[key] = {"label": label, "ngcc": int(g.loc["NGCC", "e"]), "addsig": int(g.loc["NIST-ADDSIG", "e"]), "nist": int(g.loc["NIST-PQC", "e"]),
                    "rr_nist": float(R.loc["NGCC / NIST-PQC", "risk ratio"]), "rr_nist_katz": R.loc["NGCC / NIST-PQC", "Katz 95% CI"],
                    "rr_nist_cluster": R.loc["NGCC / NIST-PQC", "attacker-cluster 95% CI"],
                    "rr_addsig": float(R.loc["NGCC / NIST-ADDSIG", "risk ratio"]), "rr_addsig_katz": R.loc["NGCC / NIST-ADDSIG", "Katz 95% CI"],
                    "rr_addsig_cluster": R.loc["NGCC / NIST-ADDSIG", "attacker-cluster 95% CI"]}
    # share of severe rows with a recorded cost, by process (the asymmetry v2.1 named)
    sev = A[A["event_class"].isin(sv.SEVERE) & (A["scope"] != "variant") & A["type"].isin(["KEM", "SIG"])]
    share = sev.assign(k=pd.to_numeric(sev["sec_after_bits"], errors="coerce").notna()).groupby("competition")["k"].mean().round(2).to_dict()
    md += ["", "Share of severe rows (KEM/SIG) with a recorded post-attack cost: " + ", ".join(f"{k} {v:.2f}" for k, v in share.items()) + ".", ""]
    res["cost_share"] = share
    with open(os.path.join(OUT, "strong_definition_sensitivity.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "strong_definition_sensitivity.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
