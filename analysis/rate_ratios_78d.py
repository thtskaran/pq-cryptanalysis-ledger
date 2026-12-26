#!/usr/bin/env python3
"""Same-window (first 78 days after public release) cohort comparison with exact CIs.

Reads analysis/out/survival_table{,_strong,_strict,_humanonly}.csv (written by survival.py), administratively
censors every scheme at 78 days (the NGCC follow-up length at the 2026-12-07 cutoff), and reports per cohort:
events, scheme-years, rate, exact Poisson 95% CI; and NGCC-vs-cohort rate ratios with exact conditional
(binomial, Clopper-Pearson) 95% CIs. Also a 78-day-truncated Cox model (group + type + cohort, NIST-PQC baseline).
Output: analysis/out/rate_ratios_78d.md
"""
import os
import numpy as np
import pandas as pd
from scipy.stats import beta, chi2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
W = 78
SETS = [("all severe", "survival_table.csv"), ("harmonised (256-bit caps removed)", "survival_table_all_harmonised.csv"),
        ("strong", "survival_table_strong.csv"), ("practical breaks only", "survival_table_practical.csv"),
        ("strict (human-confirmed)", "survival_table_strict.csv"), ("AI-credited removed", "survival_table_humanonly.csv")]


def pois_ci(e, py):
    lo = chi2.ppf(.025, 2 * e) / 2 / py if e > 0 else 0.0
    return lo, chi2.ppf(.975, 2 * e + 2) / 2 / py


def rr_ci(e1, py1, e2, py2):
    if e1 == 0 or e2 == 0:
        return np.nan, np.nan
    plo, phi = beta.ppf(.025, e1, e2 + 1), beta.ppf(.975, e1 + 1, e2)
    k = py2 / py1
    return plo / (1 - plo) * k, phi / (1 - phi) * k


def cluster_map():
    """Attacker group of each scheme's first severe event (schemes without an event are their own cluster)."""
    T = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attack_techniques.csv"), dtype=str, keep_default_na=False)
    T["d"] = pd.to_datetime(T["event_date"], errors="coerce")
    return T.sort_values("d", kind="stable").groupby("scheme_id")["attacker_group"].first()   # stable: ties on the first day keep ledger order


def risk_and_cluster(S, B=5000, seed=3):
    """78-day cumulative incidence (risk) by cohort and NGCC risk ratios with Katz log CIs, plus attacker-cluster
    bootstrap CIs for both the rate ratio and the risk ratio. No cohort has administrative censoring before day 78,
    so the 78-day risk is identified directly (departures before day 78 without event are rare and counted as no event)."""
    cm = cluster_map()
    S = S.copy()
    S["cl"] = np.where(S["ew"], S["scheme_id"].map(cm).fillna(S["scheme_id"]), S["scheme_id"])
    def stats(d):
        g = d.groupby("competition").agg(n=("scheme_id", "size"), e=("ew", "sum"), py=("Tw", lambda x: x.sum() / 365.25))
        return g
    g = stats(S)
    out = []
    rng = np.random.default_rng(seed)
    cls = S["cl"].unique()
    idx = {c: np.where(S["cl"].values == c)[0] for c in cls}
    bs = {c: [] for c in ["NIST-ADDSIG", "NIST-PQC"]}
    for _ in range(B):
        pick = np.concatenate([idx[c] for c in rng.choice(cls, len(cls), replace=True)])
        gb = stats(S.iloc[pick])
        for c in bs:
            if c in gb.index and "NGCC" in gb.index and gb.loc[c, "e"] > 0:
                rr_rate = (gb.loc["NGCC", "e"] / gb.loc["NGCC", "py"]) / (gb.loc[c, "e"] / gb.loc[c, "py"])
                rr_risk = (gb.loc["NGCC", "e"] / gb.loc["NGCC", "n"]) / (gb.loc[c, "e"] / gb.loc[c, "n"])
                bs[c].append((rr_rate, rr_risk))
    for c in ["NIST-ADDSIG", "NIST-PQC"]:
        a, b = g.loc["NGCC"], g.loc[c]
        r1, r2 = a.e / a.n, b.e / b.n
        rr = r1 / r2
        se = np.sqrt(1 / a.e - 1 / a.n + 1 / b.e - 1 / b.n)
        lo, hi = rr * np.exp(-1.96 * se), rr * np.exp(1.96 * se)
        arr = np.array(bs[c])
        out.append([f"NGCC / {c}", f"{a.e}/{a.n} vs {b.e}/{b.n}", round(rr, 2), f"[{lo:.2f}, {hi:.2f}]",
                    f"[{np.percentile(arr[:, 1], 2.5):.2f}, {np.percentile(arr[:, 1], 97.5):.2f}]",
                    round((a.e / a.py) / (b.e / b.py), 2), f"[{np.percentile(arr[:, 0], 2.5):.2f}, {np.percentile(arr[:, 0], 97.5):.2f}]"])
    return pd.DataFrame(out, columns=["comparison", "events / schemes", "risk ratio", "Katz 95% CI", "attacker-cluster 95% CI",
                                      "rate ratio", "attacker-cluster 95% CI (rate)"])


def main():
    lines = ["# Same-window cohort comparison: first 78 days after public release, exact 95% CIs", "",
             "Source: analysis/rate_ratios_78d.py on analysis/out/survival_table*.csv. Every scheme censored at 78 d.", ""]
    for name, f in SETS:
        S = pd.read_csv(os.path.join(OUT, f))
        S = S[S.type != "HASH"].copy()
        S["Tw"] = np.minimum(S.T_days, W)
        S["ew"] = S.event & (S.T_days <= W)
        g = S.groupby("competition").agg(n=("scheme_id", "size"), events=("ew", "sum"),
                                         scheme_years=("Tw", lambda x: x.sum() / 365.25))
        g["rate"] = g.events / g.scheme_years
        g["ci_lo"], g["ci_hi"] = zip(*[pois_ci(e, p) for e, p in zip(g.events, g.scheme_years)])
        lines += [f"## Event set: {name}", "", g.round(2).to_markdown(), ""]
        a = g.loc["NGCC"]
        rows = []
        for c in ["NIST-ADDSIG", "NIST-PQC", "KpqC"]:
            b = g.loc[c]
            lo, hi = rr_ci(int(a.events), a.scheme_years, int(b.events), b.scheme_years)
            rows.append([f"NGCC / {c}", a.rate / b.rate, lo, hi])
        pre = g.drop("NGCC")
        e2, py2 = int(pre.events.sum()), pre.scheme_years.sum()
        lo, hi = rr_ci(int(a.events), a.scheme_years, e2, py2)
        rows.append(["NGCC / pooled 2017-2023", a.rate / (e2 / py2), lo, hi])
        lines += [pd.DataFrame(rows, columns=["comparison", "rate ratio", "ci_lo", "ci_hi"]).round(2).to_markdown(index=False), ""]
        lines += ["78-day risk (cumulative incidence) ratios, with attacker-cluster bootstrap (5,000 replicates) on both scales:", "",
                  risk_and_cluster(S).to_markdown(index=False), ""]
        last = S[S["ew"]].groupby("competition")["T_days"].max()
        lines += ["Latest first-event day within the window, by cohort: " + ", ".join(f"{k} {v:.0f}" for k, v in last.items()), ""]
        if name == "all severe":
            try:
                from lifelines import CoxPHFitter
                D = S[["Tw", "ew", "group", "type", "competition"]].copy()
                D["ew"] = D["ew"].astype(int)
                X = pd.get_dummies(D[["group", "type", "competition"]], drop_first=False, dtype=float)
                X = X.drop(columns=["group_lattice-structured", "type_KEM", "competition_NIST-PQC"])
                X["Tw"], X["ew"] = D["Tw"] / 365.25, D["ew"]
                cph = CoxPHFitter(penalizer=0.05).fit(X, "Tw", "ew")
                s = cph.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]]
                lines += ["### 78-day-truncated Cox (all severe; reference: structured lattice, KEM, NIST-PQC; ridge 0.05)", "",
                          s[s.index.str.startswith("competition")].round(3).to_markdown(), ""]
            except Exception as ex:  # lifelines missing or fit failure
                lines += [f"(78-day Cox not run: {ex})", ""]
    open(os.path.join(OUT, "rate_ratios_78d.md"), "w").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
