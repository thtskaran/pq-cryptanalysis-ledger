#!/usr/bin/env python3
"""Would the largest parameter set have saved a deployer? (pre-registered: notes/breakthrough-search/PREREG_04_*.md)

Reads the two coding passes and the adjudicated codes in data/ledger/top_set/ (coder_a_*.csv, coder_b_*.csv,
final.csv). Primary statistic: among candidates that offered more than one security level, the share whose
highest-security parameter set did not fall below 2^128 when the candidate was strongly broken, counting
"unknown" as not fallen (S_upper), with a one-sided 99% upper limit (exact and attacker-cluster bootstrap).
Output: analysis/out/top_set.md, .json
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import beta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, LED, OUT  # noqa: E402

DIR = os.path.join(LED, "top_set")
B = 20000
SEED = 20261229


def read(prefix):
    files = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not files:
        return None
    return pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in files]).set_index("scheme_id")


def kappa(x, y):
    cats = sorted(set(x) | set(y))
    po = float(np.mean(np.array(x) == np.array(y)))
    pe = sum((np.mean(np.array(x) == c)) * (np.mean(np.array(y) == c)) for c in cats)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def upper(k, n, level=0.99):
    return 1.0 if k == n else float(beta.ppf(level, k + 1, n - k))


def lower(k, n, level=0.99):
    return 0.0 if k == 0 else float(beta.ppf(1 - level, k, n - k + 1))


def boot(flags, clusters, q):
    rng = np.random.default_rng(SEED)
    cl = sorted(set(clusters))
    pos = {c: i for i, c in enumerate(cl)}
    M = np.zeros((len(cl), 2))
    for f, c in zip(flags, clusters):
        M[pos[c], 0] += f
        M[pos[c], 1] += 1
    Sm = M[rng.integers(0, len(cl), size=(B, len(cl)))].sum(1)
    return float(np.percentile(Sm[:, 0] / Sm[:, 1], q))


def share_line(name, d):
    n = len(d)
    if n == 0:
        return f"| {name} | 0 | | | | | |"
    f, s, u = (d["top_eff"] == "falls").sum(), (d["top_eff"] == "survives").sum(), (d["top_eff"] == "unknown").sum()
    return f"| {name} | {n} | {f} | {s} | {u} | {s / n:.2f} | {(s + u) / n:.2f} |"


def main():
    S, a = load()
    A, Bc = read("coder_a"), read("coder_b")
    fpath = os.path.join(DIR, "final.csv")
    final = pd.read_csv(fpath, dtype=str, keep_default_na=False).set_index("scheme_id") if os.path.exists(fpath) else None
    res = {}
    md = ["# Fate of the largest parameter set in strong breaks (pre-registration 04)", ""]
    if A is not None and Bc is not None:
        common = [i for i in A.index if i in Bc.index]
        po, k = kappa(A.loc[common, "top"].tolist(), Bc.loc[common, "top"].tolist())
        pl, kl = kappa(A.loc[common, "levels"].tolist(), Bc.loc[common, "levels"].tolist())
        res["agreement"] = {"units": len(common), "top_raw": po, "top_kappa": k, "levels_raw": pl, "levels_kappa": kl}
        md += [f"Two coding passes, {len(common)} units. Agreement on `top` (falls / survives / unknown): {po:.2f}, Cohen's kappa {k:.2f}. "
               f"Agreement on `levels`: {pl:.2f} (kappa {kl:.2f}).", "",
               pd.crosstab(A.loc[common, "top"].rename("pass A"), Bc.loc[common, "top"].rename("pass B")).to_markdown(), ""]
    D = final if final is not None else A
    source = "adjudicated codes (final.csv)" if final is not None else "pass A only (no adjudication yet)"
    D = D.copy()
    D["top_eff"] = np.where(D["basis_kind"] == "secondary", "unknown", D["top"])
    D["competition"] = S["competition"].reindex(D.index)
    D["group"] = S["group"].reindex(D.index)
    st = a[a["strong"]].sort_values("date", kind="stable")
    first = st.groupby("scheme_id").first()
    D["cluster"] = [first["group"].get(i, "scheme:" + i) for i in D.index]
    D["first_class"] = ["practical break" if first["event_class"].get(i) == "break-practical" else "costed below 2^128" for i in D.index]
    D["ai"] = [first["discoverer"].get(i) != "human" for i in D.index]
    M = D[D["levels"] == "multi"]
    n = len(M)
    notfall = (M["top_eff"] != "falls").astype(int).values
    surv = (M["top_eff"] == "survives").astype(int).values
    su, sl = notfall.mean(), surv.mean()
    r = {"source": source, "units": int(len(D)), "multi": int(n), "falls": int((M["top_eff"] == "falls").sum()),
         "survives": int(surv.sum()), "unknown": int((M["top_eff"] == "unknown").sum()), "S_upper": float(su), "S_lower": float(sl),
         "S_upper_exact99_upper": upper(int(notfall.sum()), n), "S_upper_boot99_upper": boot(notfall, M["cluster"].tolist(), 99),
         "S_lower_exact99_lower": lower(int(surv.sum()), n), "S_lower_boot99_lower": boot(surv, M["cluster"].tolist(), 1),
         "S_upper_exact95": [lower(int(notfall.sum()), n, 0.975), upper(int(notfall.sum()), n, 0.975)],
         "S_lower_exact95": [lower(int(surv.sum()), n, 0.975), upper(int(surv.sum()), n, 0.975)]}
    agree_ok = res.get("agreement", {}).get("top_raw", 1.0) >= 0.80
    if n < 40 or not agree_ok or final is None:
        verdict = "INCONCLUSIVE" + ("" if final is not None else " (one pass only; not the pre-registered procedure)")
    elif max(r["S_upper_exact99_upper"], r["S_upper_boot99_upper"]) < 0.5:
        verdict = "YES (the hedge would usually not have helped)"
    elif min(r["S_lower_exact99_lower"], r["S_lower_boot99_lower"]) > 0.5:
        verdict = "NO (the hedge would usually have helped)"
    else:
        verdict = "INCONCLUSIVE"
    r["verdict"] = verdict
    res["primary"] = r
    md += [f"Codes used: {source}. Units: {len(D)}; with more than one security level: {n}; single level: {int((D['levels'] == 'single').sum())}; "
           f"levels unknown: {int((D['levels'] == 'unknown').sum())}.", "",
           f"Among the {n} multi-level candidates the highest-security set **fell** in {r['falls']}, **survived** (128 bits or more kept) in "
           f"{r['survives']}, and is **unknown** in {r['unknown']}.", "",
           f"- S_upper (not fallen, unknown counted as not fallen): **{su:.2f}**, exact 95% [{r['S_upper_exact95'][0]:.2f}, {r['S_upper_exact95'][1]:.2f}]; "
           f"one-sided 99% upper limit {r['S_upper_exact99_upper']:.2f} (exact), {r['S_upper_boot99_upper']:.2f} (attacker-cluster bootstrap).",
           f"- S_lower (survived outright): **{sl:.2f}**, exact 95% [{r['S_lower_exact95'][0]:.2f}, {r['S_lower_exact95'][1]:.2f}]; "
           f"one-sided 99% lower limit {r['S_lower_exact99_lower']:.2f} (exact), {r['S_lower_boot99_lower']:.2f} (bootstrap).", "",
           f"**Pre-registered verdict: {verdict}** (yes needs the 99% upper limit of S_upper below 0.5; no needs the 99% lower limit of S_lower above 0.5).", "",
           "## Secondary: by process, family, class and credit (multi-level candidates)", "",
           "| group | candidates | falls | survives | unknown | S_lower | S_upper |", "|---|---:|---:|---:|---:|---:|---:|"]
    for comp in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]:
        md.append(share_line(comp, M[M["competition"] == comp]))
    for g in ["lattice-structured", "lattice-unstructured", "code", "multivariate", "symmetric", "isogeny", "hash", "other"]:
        md.append(share_line("family: " + g, M[M["group"] == g]))
    for c in ["practical break", "costed below 2^128"]:
        md.append(share_line("first strong event: " + c, M[M["first_class"] == c]))
    md.append(share_line("first strong event AI-credited", M[M["ai"]]))
    md.append(share_line("first strong event human-credited", M[~M["ai"]]))
    md.append(share_line("conditional = no", M[M["conditional"] == "no"]))
    md.append(share_line("conditional (data, model, spec-only or both)", M[M["conditional"] != "no"]))
    sg = D[D["levels"] == "single"]
    md += ["", f"Single-level submissions: {len(sg)} ({', '.join(sg.index)}); no larger set existed to choose.", ""]
    # complementary population: first severe event not strong
    sev_first = set(a["scheme_id"])
    not_strong = sorted(sev_first - set(a.loc[a["strong"], "scheme_id"]))
    res["complement"] = {"severe_not_strong": len(not_strong)}
    md += [f"Complement: {len(not_strong)} candidates had a severe event inside observation but no strong one (category-drops and theoretical breaks at "
           "or above 2^128, or of unknown cost): there the lowest set keeps what is known, and a larger set was not needed.", ""]
    cost = pd.to_numeric(M.loc[M["top_eff"] == "survives", "top_cost_bits"], errors="coerce").dropna()
    if len(cost):
        md += [f"Post-attack cost of the highest set where it survived and a source states one ({len(cost)} candidates): median 2^{cost.median():.0f}, "
               f"range 2^{cost.min():.0f} to 2^{cost.max():.0f}; within 2^128 to 2^136: {int((cost <= 136).sum())}.", ""]
    with open(os.path.join(OUT, "top_set.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "top_set.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
