#!/usr/bin/env python3
"""Does submission maturity, as far as the coded features measure it, explain the NGCC excess? (added in v2.2)

Section 4.3 could not separate AI-assisted scrutiny from submission maturity. scheme_features.csv codes, from the
submission documents alone, whether a candidate's assumption was novel and whether it carries a security proof.
This script standardises the 78-day comparison over those two features: it asks what share of NGCC candidates
would have had a first event if each (novelty x proof) stratum of NGCC had the 78-day risk that the same stratum
had in an earlier cohort, and compares that expected risk with the observed one.

    standardised risk ratio = observed NGCC risk / risk expected at NGCC's feature mix under the earlier cohort's
                              stratum-specific risks

A ratio near 1 would mean the features account for the excess. Strata: assumption_novel (yes / no) x proof
(a full proof claimed: yes / anything else). Intervals: attacker-cluster bootstrap, 5,000 replicates; a replicate
is undefined (and reported) when an NGCC stratum has no counterpart in the resampled comparison cohort.

Limits: both features are single-coder; 58 of the 84 NGCC feature rows are low-confidence; "has a proof" records
that the submission claims one, not that the proof is correct.

Output: analysis/out/maturity_standardised_cohorts.md and .json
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
W, B, SEED = 78, 5000, 5
DEFS = [("all severe", {}), ("strong", {"strong": True}), ("practical breaks only", {"practical": True})]
COMPARE = [("NIST-PQC", "NIST 2017"), ("NIST-ADDSIG", "2023 signatures")]


def expected(ng, ref):
    """Risk expected in NGCC at its own stratum mix under the reference cohort's stratum risks (NaN if unsupported)."""
    w = ng.groupby("stratum").size() / len(ng)
    r = ref.groupby("stratum")["ew"].mean()
    if not set(w.index) <= set(r.index):
        return np.nan
    return float((w * r.reindex(w.index)).sum())


def main():
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    F = pd.read_csv(os.path.join(LED, "scheme_features.csv"), dtype=str, keep_default_na=False)[
        ["scheme_id", "assumption_novel", "has_security_proof", "feature_confidence"]]
    cm = rr.cluster_map()
    md = ["# Cohort comparison standardised for coded submission maturity (v2.2)", "",
          "78-day risk of a first event. *Expected* is the NGCC risk predicted from the earlier cohort's risk in each "
          "(assumption novelty x claimed proof) stratum, at NGCC's own mix of strata. *Standardised ratio* = observed / expected; "
          "*crude ratio* is Table 4's. Attacker-cluster bootstrap 95% intervals (5,000 replicates).", ""]
    res, rng = {}, np.random.default_rng(SEED)
    first = True
    for name, kw in DEFS:
        T = sv.build_table(S, A, **kw).merge(F, on="scheme_id", how="left")
        T = T[T["type"].isin(["KEM", "SIG"]) & T["assumption_novel"].isin(["yes", "no"])].copy()
        T["ew"] = T["event"] & (T["T_days"] <= W)
        T["proof"] = np.where(T["has_security_proof"] == "yes", "proof", "no full proof")
        T["stratum"] = T["assumption_novel"].map({"yes": "novel", "no": "established"}) + ", " + T["proof"]
        T["cl"] = np.where(T["ew"], T["scheme_id"].map(cm).fillna(T["scheme_id"]), T["scheme_id"])
        if first:
            tab = T.groupby(["competition", "stratum"])["ew"].agg(["sum", "size"])
            cell = lambda c, s: (f"{int(tab.loc[(c, s), 'sum'])}/{int(tab.loc[(c, s), 'size'])}" if (c, s) in tab.index else "0/0")
            strata = sorted(T["stratum"].unique())
            md += ["## First events within 78 days by stratum (all severe): events / candidates", "",
                   "| stratum | NIST 2017 | 2023 signatures | NGCC |", "|---|---:|---:|---:|"]
            md += [f"| {s} | {cell('NIST-PQC', s)} | {cell('NIST-ADDSIG', s)} | {cell('NGCC', s)} |" for s in strata]
            lowc = T[(T["competition"] == "NGCC")]["feature_confidence"].value_counts().to_dict()
            md += ["", f"Candidates with coded features: " + ", ".join(f"{k} {v}" for k, v in T["competition"].value_counts().items())
                   + f". NGCC feature confidence: {lowc}.", "",
                   "## Standardised comparison", "",
                   "| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |",
                   "|---|---|---:|---:|---:|---|---:|"]
            res["strata"] = {s: {c: cell(c, s) for c in ("NIST-PQC", "NIST-ADDSIG", "NGCC")} for s in strata}
            first = False
        ng = T[T["competition"] == "NGCC"]
        cls = T["cl"].unique()
        idx = {c: np.where(T["cl"].values == c)[0] for c in cls}
        draws = {c: [] for c, _ in COMPARE}
        for _ in range(B):
            d = T.iloc[np.concatenate([idx[c] for c in rng.choice(cls, len(cls), replace=True)])]
            dn = d[d["competition"] == "NGCC"]
            for c, _ in COMPARE:
                e = expected(dn, d[d["competition"] == c]) if len(dn) else np.nan
                draws[c].append(dn["ew"].mean() / e if e and not np.isnan(e) and e > 0 else np.nan)
        for c, label in COMPARE:
            ref = T[T["competition"] == c]
            obs, exp = float(ng["ew"].mean()), expected(ng, ref)
            x = np.array(draws[c], dtype=float); ok = x[~np.isnan(x)]
            lo, hi = np.percentile(ok, [2.5, 97.5])
            crude = obs / float(ref["ew"].mean())
            md.append(f"| {name} | {label} | {obs:.3f} | {exp:.3f} | {crude:.2f} | {obs / exp:.2f} [{lo:.2f}, {hi:.2f}] | {int(np.isnan(x).sum())} |")
            res[f"{name}|{c}"] = {"observed": round(obs, 4), "expected": round(exp, 4), "crude_ratio": round(crude, 3),
                                  "standardised_ratio": round(obs / exp, 3), "ci95": [round(float(lo), 3), round(float(hi), 3)],
                                  "undefined_draws": int(np.isnan(x).sum())}
    md += ["", "Reading as of v2.2: the expected NGCC risk is at or below the earlier cohorts' own risk, because NGCC submissions "
           "appear to claim proofs more often and rest on novel assumptions no more often.", "",
           "**v2.4 caution.** A blind re-coding of the proof feature for 64 sampled candidates agreed with the feature file on "
           "72% (Cohen's kappa 0.40; analysis/out/proof_recode_check.md), and in that sample the difference between cohorts in "
           "proof claims did not appear. The proof half of the strata above is therefore not reliable. The table below "
           "standardises on assumption novelty alone.", "",
           "## Standardised on assumption novelty alone (added in v2.4)", "",
           "| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |",
           "|---|---|---:|---:|---:|---|---:|"]
    rng2 = np.random.default_rng(SEED + 1)
    for name, kw in DEFS:
        T = sv.build_table(S, A, **kw).merge(F, on="scheme_id", how="left")
        T = T[T["type"].isin(["KEM", "SIG"]) & T["assumption_novel"].isin(["yes", "no"])].copy()
        T["ew"] = T["event"] & (T["T_days"] <= W)
        T["stratum"] = T["assumption_novel"].map({"yes": "novel", "no": "established"})
        T["cl"] = np.where(T["ew"], T["scheme_id"].map(cm).fillna(T["scheme_id"]), T["scheme_id"])
        ng = T[T["competition"] == "NGCC"]
        cls = T["cl"].unique()
        idx = {c: np.where(T["cl"].values == c)[0] for c in cls}
        draws = {c: [] for c, _ in COMPARE}
        for _ in range(B):
            d = T.iloc[np.concatenate([idx[c] for c in rng2.choice(cls, len(cls), replace=True)])]
            dn = d[d["competition"] == "NGCC"]
            for c, _ in COMPARE:
                e = expected(dn, d[d["competition"] == c]) if len(dn) else np.nan
                draws[c].append(dn["ew"].mean() / e if e and not np.isnan(e) and e > 0 else np.nan)
        for c, label in COMPARE:
            ref = T[T["competition"] == c]
            obs, exp = float(ng["ew"].mean()), expected(ng, ref)
            x = np.array(draws[c], dtype=float); ok = x[~np.isnan(x)]
            lo, hi = np.percentile(ok, [2.5, 97.5])
            crude = obs / float(ref["ew"].mean())
            md.append(f"| {name} | {label} | {obs:.3f} | {exp:.3f} | {crude:.2f} | {obs / exp:.2f} [{lo:.2f}, {hi:.2f}] | {int(np.isnan(x).sum())} |")
            res[f"novelty only|{name}|{c}"] = {"observed": round(obs, 4), "expected": round(exp, 4), "crude_ratio": round(crude, 3),
                                               "standardised_ratio": round(obs / exp, 3), "ci95": [round(float(lo), 3), round(float(hi), 3)],
                                               "undefined_draws": int(np.isnan(x).sum())}
    nov = T.groupby("competition")["assumption_novel"].apply(lambda v: f"{int((v == 'yes').sum())}/{len(v)}").to_dict()
    md += ["", "Novel-assumption candidates by process: " + ", ".join(f"{k} {v}" for k, v in nov.items()) + ".", ""]
    # ---- added in v2.6, after the result of pre-registration 07 was seen: the same standardisation on the two
    # blind-coded features of data/ledger/proof_statement/final.csv (full statement, kappa 0.92; own assumption, 0.88)
    fpath = os.path.join(LED, "proof_statement", "final.csv")
    if os.path.exists(fpath):
        P = pd.read_csv(fpath, dtype=str, keep_default_na=False)[["scheme_id", "theorem", "assumption"]]
        P["stratum"] = np.where(P["theorem"] != "full", "no full statement",
                                np.where(P["assumption"] == "standard", "full statement, earlier assumption", "full statement, own assumption"))
        md += ["## Standardised on the blind-coded statement (added in v2.6, not pre-registered)", "",
               "Strata from two blind readings of every specification (`data/ledger/proof_statement/final.csv`): no full-scheme "
               "security statement; a full statement resting on assumptions studied before the submission; a full statement "
               "resting on an assumption of the submission's own (13 candidates whose two readers differ on the assumption are "
               "counted here).", ""]
        rng3 = np.random.default_rng(SEED + 2)
        firstb = True
        rowsb = []
        for name, kw in DEFS:
            T = sv.build_table(S, A, **kw).merge(P[["scheme_id", "stratum"]], on="scheme_id", how="left")
            T = T[T["type"].isin(["KEM", "SIG"]) & T["stratum"].notna()].copy()
            T["ew"] = T["event"] & (T["T_days"] <= W)
            T["cl"] = np.where(T["ew"], T["scheme_id"].map(cm).fillna(T["scheme_id"]), T["scheme_id"])
            if firstb:
                tab = T.groupby(["competition", "stratum"])["ew"].agg(["sum", "size"])
                cell = lambda c, s: (f"{int(tab.loc[(c, s), 'sum'])}/{int(tab.loc[(c, s), 'size'])}" if (c, s) in tab.index else "0/0")
                md += ["| stratum (all severe, first events within 78 days / candidates) | NIST 2017 | 2023 signatures | KpqC | NGCC |", "|---|---:|---:|---:|---:|"]
                md += [f"| {s} | {cell('NIST-PQC', s)} | {cell('NIST-ADDSIG', s)} | {cell('KpqC', s)} | {cell('NGCC', s)} |" for s in sorted(T["stratum"].unique())]
                res["blind strata"] = {s: {c: cell(c, s) for c in ("NIST-PQC", "NIST-ADDSIG", "KpqC", "NGCC")} for s in sorted(T["stratum"].unique())}
                md += ["", "| definition | against | NGCC observed | expected | crude ratio | standardised ratio [95% CI] | undefined draws |",
                       "|---|---|---:|---:|---:|---|---:|"]
                firstb = False
            ng = T[T["competition"] == "NGCC"]
            cls = T["cl"].unique()
            idx = {c: np.where(T["cl"].values == c)[0] for c in cls}
            draws = {c: [] for c, _ in COMPARE}
            for _ in range(B):
                d = T.iloc[np.concatenate([idx[c] for c in rng3.choice(cls, len(cls), replace=True)])]
                dn = d[d["competition"] == "NGCC"]
                for c, _ in COMPARE:
                    e = expected(dn, d[d["competition"] == c]) if len(dn) else np.nan
                    draws[c].append(dn["ew"].mean() / e if e and not np.isnan(e) and e > 0 else np.nan)
            for c, label in COMPARE:
                ref = T[T["competition"] == c]
                obs, exp = float(ng["ew"].mean()), expected(ng, ref)
                x = np.array(draws[c], dtype=float); ok = x[~np.isnan(x)]
                lo, hi = np.percentile(ok, [2.5, 97.5])
                crude = obs / float(ref["ew"].mean())
                md.append(f"| {name} | {label} | {obs:.3f} | {exp:.3f} | {crude:.2f} | {obs / exp:.2f} [{lo:.2f}, {hi:.2f}] | {int(np.isnan(x).sum())} |")
                res[f"blind statement|{name}|{c}"] = {"observed": round(obs, 4), "expected": round(exp, 4), "crude_ratio": round(crude, 3),
                                                      "standardised_ratio": round(obs / exp, 3), "ci95": [round(float(lo), 3), round(float(hi), 3)],
                                                      "undefined_draws": int(np.isnan(x).sum())}
        md.append("")
    with open(os.path.join(OUT, "maturity_standardised_cohorts.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "maturity_standardised_cohorts.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
