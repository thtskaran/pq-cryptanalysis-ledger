#!/usr/bin/env python3
"""Late-life (age > A0 years) hazard of candidates that survived their early life, with exact Poisson CIs and
Jeffreys posteriors; the early-life cumulative hazard used for fresh replacement schemes; and the sensitivity of the
late-life rate to how NIST IR 8413 re-estimates are coded.

Writes analysis/out/late_life_hazard.json and fresh_scheme_cumhaz.json (consumed by mosca_mc.py) and late_life.md.

Revised 2026-12-07 after review: (i) the MLWE/MSIS/MLWR population is now module-structured lattices whose assumption
is LWE/SIS/LWR (the old regex also matched Falcon's NTRU-SIS and the ring schemes, so that row was really "structured
lattices minus HAWK"); (ii) intervals are labelled as two-sided 95% (upper limit = 97.5% quantile); (iii) the
fresh-replacement curve is generated here (pooled Nelson-Aalen over all KEM/SIG candidates) instead of being a file of
unknown provenance; (iv) re-estimate coding sensitivity added."""
import os, sys, json
import numpy as np, pandas as pd
from scipy.stats import chi2, gamma
from lifelines import NelsonAalenFitter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "analysis", "out")
A0 = 2.0
# NIST IR 8413 re-estimate rows (attacks.csv row index): lattice rows coded estimate-drop, others category-drop
REEST_LATTICE = [814, 825, 1046]     # MATZOV dual attack: Kyber, Saber, Dilithium (2022-04-04)
REEST_OTHER = [1017, 952]            # Classic McEliece (IR 8413 4.2.2), SIKE (IR 8413 4.2.4)


def rate(d):
    T, E = d["T_years"].values, d["event"].values.astype(bool)
    exp = np.clip(T - A0, 0, None).sum()
    ev = int((E & (T > A0)).sum())
    lo = chi2.ppf(0.025, 2 * ev) / 2 / exp if ev > 0 else 0.0
    hi = chi2.ppf(0.975, 2 * ev + 2) / 2 / exp
    jm = (ev + 0.5) / exp
    jlo, jhi = gamma.ppf([0.025, 0.975], ev + 0.5, scale=1 / exp)
    return ev, exp, ev / exp, lo, hi, jm, jlo, jhi


def pops(S):
    sl = S["group"] == "lattice-structured"
    mlwe = sl & S["structure"].eq("module") & S["assumption"].str.contains("LWE|SIS|LWR", case=False, na=False) \
        & ~S["assumption"].str.contains("LIP|isomorphism", case=False, na=False)
    return {"all families": S, "structured lattice": S[sl], "module LWE/SIS/LWR (ML-KEM/ML-DSA-like)": S[mlwe],
            "structured-lattice KEMs": S[sl & (S["type"] == "KEM")]}


def fresh_curve(S):
    naf = NelsonAalenFitter().fit(S["T_years"], S["event"])
    ages = np.arange(0, 9.01, 0.25)
    ch = [float(naf.cumulative_hazard_at_times(a).iloc[0]) for a in ages]
    return {"ages": ages.tolist(), "cumhaz": ch}


def main():
    md = [f"# Late-life hazard (age > {A0} y), per scheme-year\n",
          "Exact Poisson two-sided 95% CI (upper limit = 97.5% quantile) and Jeffreys Gamma(e + 1/2, T) posterior.\n",
          "| event set | population | events | scheme-years | rate | exact 95% CI | Jeffreys mean | Jeffreys 95% CrI |",
          "|---|---|---:|---:|---:|---|---:|---|"]
    out, fresh = {}, {}
    for lab, fn in [("strong", "survival_table_strong.csv"), ("all", "survival_table_all.csv"),
                    ("all_harmonised", "survival_table_all_harmonised.csv"), ("strong_harmonised", "survival_table_strong_harmonised.csv")]:
        p = os.path.join(OUT, fn)
        if not os.path.exists(p):
            continue
        S = pd.read_csv(p)
        S = S[S["type"].isin(["KEM", "SIG"])]
        if lab in ("strong", "all"):
            fresh[lab] = fresh_curve(S)
        for pn, d in pops(S).items():
            ev, exp, r, lo, hi, jm, jlo, jhi = rate(d)
            md.append(f"| {lab} | {pn} | {ev} | {exp:.1f} | {r:.3f} | [{lo:.3f}, {hi:.3f}] | {jm:.3f} | [{jlo:.3f}, {jhi:.3f}] |")
            if pn == "structured lattice":
                out[f"{lab}_point"] = round(max(r, 0.0), 4)
                out[f"{lab}_upper95"] = round(hi, 4)
                out[f"{lab}_jeffreys"] = {"shape": ev + 0.5, "exposure": round(exp, 3), "mean": round(jm, 4)}
            if pn == "all families" and lab == "all":
                out["pooled_all_families"] = round(r, 4)
        late = S[(S["event"]) & (S["T_years"] > A0)][["scheme_id", "group", "T_years"]].round(2)
        md.append(f"\nLate events ({lab}): " + "; ".join(f"{a} ({b}, {c} y)" for a, b, c in late.values) + "\n")

    # Re-estimate coding sensitivity (all-severe definition): code the IR 8413 re-estimates consistently across families
    import survival as sv
    Sraw = pd.read_csv(os.path.join(ROOT, "data", "ledger", "schemes.csv"), dtype=str, keep_default_na=False)
    Araw = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"), dtype=str, keep_default_na=False)
    md.append("## Sensitivity: consistent coding of NIST IR 8413 re-estimates (all-severe definition)\n")
    md.append("| coding | population | events | scheme-years | rate | exact 95% CI |\n|---|---|---:|---:|---:|---|")
    for name, rows, cls in [("as coded (lattice re-estimates minor, McEliece/SIKE severe)", [], None),
                            ("all re-estimates severe (lattice MATZOV rows -> category-drop)", REEST_LATTICE, "category-drop"),
                            ("all re-estimates minor (McEliece/SIKE rows -> estimate-drop)", REEST_OTHER, "estimate-drop")]:
        A = Araw.copy()
        for r in rows:
            A.at[r, "event_class"] = cls
            if A.at[r, "scope"] == "variant":
                A.at[r, "scope"] = "some-params"
        T = sv.build_table(Sraw, A)
        T = T[T["type"].isin(["KEM", "SIG"])]
        for pn in ["structured lattice", "all families"]:
            d = pops(T)[pn]
            ev, exp, r_, lo, hi, *_ = rate(d)
            md.append(f"| {name} | {pn} | {ev} | {exp:.1f} | {r_:.3f} | [{lo:.3f}, {hi:.3f}] |")
            out.setdefault("reestimate_sensitivity", {})[f"{name} | {pn}"] = round(r_, 4)
    json.dump(out, open(os.path.join(OUT, "late_life_hazard.json"), "w"), indent=1)
    json.dump(fresh, open(os.path.join(OUT, "fresh_scheme_cumhaz.json"), "w"), indent=1)
    md.append(f"\nExported: {json.dumps({k: v for k, v in out.items() if k != 'reestimate_sensitivity'})}")
    open(os.path.join(OUT, "late_life.md"), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
