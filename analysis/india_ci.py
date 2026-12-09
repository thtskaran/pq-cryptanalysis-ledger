#!/usr/bin/env python3
"""Entity-clustered bootstrap CIs for the India scan shares (hosts are clustered by entity), probe agreement,
and denominators. Writes analysis/out/india_ci.md."""
import os
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
H = pd.read_csv(os.path.join(OUT, "india_hosts.csv"))
R = H[H["status"].isin(["PQ", "TLS1.3_classical", "TLS1.2_only"])].copy()
R["pq"] = (R["status"] == "PQ").astype(float)
R["entity"] = R["entity"].fillna(R["host"])
rng = np.random.default_rng(11)
B = 2000


def ci(d, cluster="entity"):
    g = d.groupby(cluster)["pq"].agg(["sum", "size"])
    s, n = g["sum"].values, g["size"].values
    idx = rng.integers(0, len(g), (B, len(g)))
    bs = s[idx].sum(1) / n[idx].sum(1)
    return d["pq"].mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), len(g)


md = ["# India scan: entity-clustered 95% bootstrap CIs\n",
      f"Targets {len(H)}; reachable (completed a TLS handshake) {len(R)}; PQ {int(R['pq'].sum())} = "
      f"{R['pq'].mean():.1%} of reachable, {R['pq'].sum() / len(H):.1%} of all targets.\n",
      "PQ status = the browser-like probe (offering X25519MLKEM768, X25519, P-256, P-384) NEGOTIATED X25519MLKEM768, "
      f"i.e. server-side default selection. Of these, {int((R['pq'].astype(bool) & R['pq_x25519']).sum())} also completed the "
      f"PQ-only probe; {int((R['pq'].astype(bool) & ~R['pq_x25519']).sum())} did not (probe inconsistency); hosts that completed the "
      f"PQ-only probe but did not select PQ for a browser-like offer: {int((~R['pq'].astype(bool) & R['pq_x25519']).sum())}.\n",
      "| slice | hosts | entities (clusters) | PQ share | 95% CI (entity bootstrap) |", "|---|---:|---:|---:|---|"]
slices = [("all reachable", R)]
slices += [(f"sector: {k}", d) for k, d in R.groupby("sector")]
slices += [(f"hosting: {k}", d) for k, d in R.groupby("provider_class")]
slices += [(f"category: {k}", d) for k, d in R.groupby("category") if len(d) >= 30]
slices += [(f"role: {k}", d) for k, d in R.groupby("role")]
for name, d in slices:
    m, lo, hi, ne = ci(d)
    md.append(f"| {name} | {len(d)} | {ne} | {m:.1%} | [{lo:.1%}, {hi:.1%}] |")
# provider-clustered CI for hosting classes (operators, not entities, are the deciding unit)
md.append("\nHosting classes with the bootstrap clustered on provider (ASN/provider label) instead:\n")
md.append("| hosting class | hosts | providers | PQ share | 95% CI (provider bootstrap) |\n|---|---:|---:|---:|---|")
R["prov"] = R["provider"].fillna("unknown")
for k, d in R.groupby("provider_class"):
    m, lo, hi, ne = ci(d, "prov")
    md.append(f"| {k} | {len(d)} | {ne} | {m:.1%} | [{lo:.1%}, {hi:.1%}] |")
open(os.path.join(OUT, "india_ci.md"), "w").write("\n".join(md))
print("\n".join(md))
