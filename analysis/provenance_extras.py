#!/usr/bin/env python3
"""Small provenance numbers cited in the paper that no other script writes (added 2026-12-08 after the second-round review):
attacker clustering of first severe events, the source concentration of NGCC first events, the share of severe rows with a
computed post-attack cost by process, and the standard error of the RSA-2048 frontier slope.
Output: analysis/out/provenance_extras.md"""
import os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survival as sv  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "analysis", "out")
md = ["# Provenance extras\n"]

S = pd.read_csv(os.path.join(OUT, "survival_table_all.csv"))
S = S[S["type"].isin(["KEM", "SIG"]) & S["event"]].copy()
S["sev"] = pd.to_datetime(S["sev"])
T = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attack_techniques.csv"), dtype=str, keep_default_na=False)
T["d"] = pd.to_datetime(T["event_date"], errors="coerce")
A = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"), dtype=str, keep_default_na=False)

# attacker group of each first severe event (first technique row on the first-severe date)
grp = []
for _, r in S.iterrows():
    t = T[(T["scheme_id"] == r["scheme_id"]) & (T["d"] == r["sev"])]
    grp.append(sorted(set(t["attacker_group"]))[0] if len(t) else None)
S["g"] = grp
allg = S["g"].dropna().value_counts()
p = allg / allg.sum()
ng = S[S["competition"] == "NGCC"]["g"].value_counts()
md.append(f"First severe events: {len(S)}; with an attacker group: {int(allg.sum())}; attacker groups: {len(allg)}; "
          f"effective independent attackers (1/sum p^2): {1 / (p ** 2).sum():.1f}.\n")
md.append(f"NGCC first events: {int((S['competition'] == 'NGCC').sum())}; top groups: {ng.head(5).to_dict()}; "
          f"top three groups set {int(ng.head(3).sum())}, top four {int(ng.head(4).sum())}.\n")

# NGCC first-event rows citing the TR2 compilation (ePrint 2026/3132)
tot = cnt = 0
for _, r in S[S["competition"] == "NGCC"].iterrows():
    a = A[(A["scheme_id"] == r["scheme_id"]) & (pd.to_datetime(A["event_date"], errors="coerce") == r["sev"])
          & A["event_class"].isin(sv.SEVERE)]
    tot += len(a); cnt += int(a["source"].str.contains("3132").sum())
md.append(f"Severe rows on NGCC first-event dates: {tot}; citing ePrint 2026/3132: {cnt}.\n")

# share of severe rows with a computed post-attack cost, by process
a = sv.drop_refuted(A)
a = a[a["event_class"].isin(sv.SEVERE) & (a["scope"] != "variant") & a["type"].isin(["KEM", "SIG"])]
b = pd.to_numeric(a["sec_after_bits"], errors="coerce").notna()
md.append("Share of severe rows with a numeric post-attack cost, by process: " +
          ", ".join(f"{k} {v:.2f}" for k, v in b.groupby(a["competition"]).mean().items()) + "\n")

# RSA-2048 frontier slope and its standard error (comparable rows)
R = pd.read_csv(os.path.join(ROOT, "data", "quantum", "rsa2048_frontier.csv"))
c = R[R["comparable"].astype(str).str.lower().str.startswith("yes")]
d = pd.to_datetime(c["date"])
t = d.dt.year + d.dt.dayofyear / 365.25
coef, cov = np.polyfit(t, np.log10(c["physical_qubits"].astype(float)), 1, cov=True)
md.append(f"RSA-2048 frontier: n = {len(c)} comparable estimates; slope {coef[0]:.3f} log10/yr, SE {np.sqrt(cov[0, 0]):.3f}.\n")

open(os.path.join(OUT, "provenance_extras.md"), "w").write("\n".join(md))
print("\n".join(md))
