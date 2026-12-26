#!/usr/bin/env python3
"""Robustness analyses requested in the paper's limitations section and by the simulated review.

  R1  Bayesian late-life hazard (Jeffreys Gamma(e+1/2, T) posterior) and posterior-predictive Monte Carlo exposure,
      replacing the point / upper-95% scenario pair with one number that integrates the uncertainty.
  R2  "Decryption-relevant" event definition (practical, or post-attack cost below 2^100): KM and late-life rates.
  R3  Competing risks: Aalen-Johansen cumulative incidence of a first severe event with non-security elimination
      as a competing event, against 1 - KM.
  R4  Cluster-robust Cox: sandwich SEs clustered on the attacker group of each scheme's first severe event.
  R5  Time-origin sensitivity (+/-30 days) for every cohort's 78-day rate.
  R6  Monte Carlo under the optimistic and pessimistic quantum-timeline scenarios.

Writes analysis/out/robustness.md and robustness.json.
"""
import os, sys, json, warnings
import numpy as np, pandas as pd
from scipy.stats import gamma, chi2

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survival as sv          # noqa: E402
import mosca_mc as mc          # noqa: E402
from lifelines import KaplanMeierFitter, CoxPHFitter, AalenJohansenFitter  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "analysis", "out")
A0 = 2.0
md, res = [], {}


def load():
    S = pd.read_csv(os.path.join(ROOT, "data", "ledger", "schemes.csv"))
    A = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"))
    return S, A


def kemsig(T):
    return T[T["type"].isin(["KEM", "SIG"])].copy()


def late(d):
    T, E = d["T_years"].values, d["event"].values.astype(bool)
    exp = np.clip(T - A0, 0, None).sum()
    ev = int((E & (T > A0)).sum())
    return ev, exp


# ---------------------------------------------------------------- R1
CONFIGS = ["classical", "pq_only", "hybrid_classical_pq", "hybrid_pq_pq", "hybrid_classical_pq_pq"]


def base_params():
    P = mc.load_overrides(dict(mc.PARAMS))
    P["fresh_cumhaz"] = json.load(open(os.path.join(OUT, "fresh_scheme_cumhaz.json"))).get("strong")
    return P


class SharedLambda:
    """Posterior-predictive break clock: one hazard draw per simulated world, shared by both PQ legs (the uncertainty is
    about the family's rate, so two lattice legs share it). simulate() calls draw_zc twice (Zc1, then Zc2)."""
    def __init__(self, shape, exposure):
        self.shape, self.exposure, self.cache, self.calls = shape, exposure, None, 0

    def reset(self):
        self.cache, self.calls = None, 0

    def __call__(self, rng, n, P_, mult):
        if self.calls % 2 == 0:
            self.cache = rng.gamma(self.shape, 1 / self.exposure, n)
        self.calls += 1
        return rng.exponential(1.0, n) / np.maximum(self.cache * mult, 1e-6)


def run(P, sector, config, x=10, shared=None):
    if shared is not None:
        shared.reset(); mc.draw_zc = shared
    try:
        return mc.simulate(P, sector, x, config)[0]
    finally:
        mc.draw_zc = ORIG_DRAW


ORIG_DRAW = mc.draw_zc


def r1_bayes(S, A):
    md.append("## R1. Posterior-predictive exposure (Jeffreys posterior on the late-life hazard, shared by both PQ legs)\n")
    hz = json.load(open(os.path.join(OUT, "late_life_hazard.json")))
    jl = hz["strong_jeffreys"]
    T = kemsig(sv.build_table(S, A, strong=True))
    sl = T["group"] == "lattice-structured"
    e_k, x_k = late(T[sl & (T["type"] == "KEM")])
    e_a, x_a = late(T)
    posts = {"structured lattice (1 event)": (jl["shape"], jl["exposure"]),
             "structured-lattice KEMs only (0 events)": (e_k + 0.5, x_k),
             "all families pooled": (e_a + 0.5, x_a)}
    md.append("| hazard posterior | shape | scheme-years | mean | sector | " + " | ".join(CONFIGS) + " | P(PQ-only worse than classical) |")
    md.append("|---|---:|---:|---:|---|" + "---:|" * (len(CONFIGS) + 1))
    P = base_params()
    rows = []
    for pname, (sh, ex) in posts.items():
        P["zc_hazard_per_year"] = sh / ex
        for sector in ["cdn_fronted_web", "india_private_bank", "india_psu_bank", "india_gov_state"]:
            v = [run(P, sector, c, shared=SharedLambda(sh, ex)) for c in CONFIGS]
            lam_star = breakeven(P, sector)
            pw = 1 - gamma.cdf(lam_star, sh, scale=1 / ex)
            md.append(f"| {pname} | {sh} | {ex:.1f} | {sh / ex:.3f} | {sector} | " + " | ".join(f"{z:.3f}" for z in v) + f" | {pw:.2f} (break-even {lam_star:.3f}/yr) |")
            rows.append({"posterior": pname, "sector": sector, **dict(zip(CONFIGS, [round(z, 3) for z in v])), "breakeven": round(lam_star, 4), "P_worse": round(pw, 3)})
    res["posterior_mc"] = rows
    md.append("")


def breakeven(P, sector, x=10):
    """Late-life hazard at which PQ-only exposure equals classical-only exposure (bisection, fixed-lambda model)."""
    P = dict(P)
    c = run(P, sector, "classical", x)
    lo, hi = 0.0, 1.0
    for _ in range(18):
        mid = (lo + hi) / 2
        P["zc_hazard_per_year"] = max(mid, 1e-6)
        if run(P, sector, "pq_only", x) > c:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- R2
def r2_decrypt(S, A):
    md.append("## R2. Decryption-relevant event definition (practical, or post-attack cost < 2^100)\n")
    A2 = A.copy()
    bits = pd.to_numeric(A2["sec_after_bits"], errors="coerce")
    sev = A2["event_class"].isin(sv.SEVERE)
    keep = (A2["event_class"] == "break-practical") | (sev & (bits < 100))
    A2.loc[sev & ~keep, "event_class"] = "minor-downgraded"
    T = kemsig(sv.build_table(S, A2))
    km = KaplanMeierFitter().fit(T["T_years"], T["event"])
    md.append(f"Schemes with a first decryption-relevant event: {int(T['event'].sum())} of {len(T)}; "
              f"KM P(event by 1 y) = {1 - km.predict(1.0):.3f}, by 5 y = {1 - km.predict(5.0):.3f}.\n")
    md.append("| population | late events | scheme-years | rate | exact 95% CI | late events (scheme, age) |")
    md.append("|---|---:|---:|---:|---|---|")
    out = {}
    for k, d in {"all families": T, "structured lattice": T[T["group"] == "lattice-structured"]}.items():
        e, x = late(d)
        hi = chi2.ppf(0.975, 2 * e + 2) / 2 / x
        lo = chi2.ppf(0.025, 2 * e) / 2 / x if e else 0.0
        names = "; ".join(f"{s} ({t:.1f} y)" for s, t in d[(d["event"]) & (d["T_years"] > A0)][["scheme_id", "T_years"]].values)
        md.append(f"| {k} | {e} | {x:.1f} | {e / x:.3f} | [{lo:.3f}, {hi:.3f}] | {names} |")
        out[k] = {"events": e, "exposure": round(x, 2), "rate": round(e / x, 4), "upper95": round(hi, 4)}
    res["decryption_relevant"] = out
    by = T.groupby("competition")["event"].agg(["sum", "size"])
    md.append("\nFirst decryption-relevant events by cohort (any time): " + ", ".join(f"{c} {int(r['sum'])}/{int(r['size'])}" for c, r in by.iterrows()) + "\n")


# ---------------------------------------------------------------- R3
def r3_competing(S, A):
    md.append("## R3. Competing risks: Aalen-Johansen cumulative incidence (elimination for non-security reasons competes)\n")
    T = kemsig(sv.build_table(S, A))
    stop = T["final_status"].isin(["eliminated", "withdrawn", "merged"])
    code = np.where(T["event"], 1, np.where(stop, 2, 0))
    aj = AalenJohansenFitter(calculate_variance=True, seed=1).fit(T["T_years"].to_numpy(), code, event_of_interest=1)  # arrays: lifelines breaks ties by jitter and needs matching indexes
    km = KaplanMeierFitter().fit(T["T_years"], T["event"])
    md.append("| age (y) | 1 - KM | Aalen-Johansen CIF | 95% CI |")
    md.append("|---:|---:|---:|---|")
    cif = aj.cumulative_density_
    ci = aj.confidence_interval_cumulative_density_
    out = {}
    for t in [0.5, 1, 2, 5]:
        i = cif.index.searchsorted(t, side="right") - 1
        v = float(cif.iloc[i, 0]); l, h = ci.iloc[i, 0], ci.iloc[i, 1]
        k = 1 - float(km.predict(t))
        md.append(f"| {t} | {k:.3f} | {v:.3f} | [{l:.3f}, {h:.3f}] |")
        out[str(t)] = {"one_minus_km": round(k, 3), "cif": round(v, 3)}
    res["competing_risks"] = out
    md.append(f"\nNon-security departures without a prior event: {int((code == 2).sum())}; events: {int((code == 1).sum())}.\n")
    # worst-case bound for informative censoring: keep every scheme at risk to the cutoff, so events after elimination count
    S2 = S.copy(); S2["final_status"] = "active"
    W_ = kemsig(sv.build_table(S2, A)); Ws = kemsig(sv.build_table(S2, A, strong=True))
    post = int(W_["event"].sum() - T["event"].sum())
    Ts = kemsig(sv.build_table(S, A, strong=True))
    km2 = KaplanMeierFitter().fit(W_["T_years"], W_["event"])
    md.append(f"Worst-case bound (no censoring at departure, events after elimination counted): {post} extra first events "
              f"(all-severe), {int(Ws['event'].sum() - Ts['event'].sum())} under the strong definition; P(event by 1 y) = "
              f"{1 - km2.predict(1.0):.3f}, by 5 y = {1 - km2.predict(5.0):.3f}.\n")
    late_after = Ws[(Ws["event"]) & (Ws["T_years"] > A0) & ~Ws["scheme_id"].isin(Ts[Ts["event"]]["scheme_id"])][["scheme_id", "group", "T_years"]]
    md.append("Strong first events that occur only after departure: " + "; ".join(f"{a} ({b}, {c:.1f} y)" for a, b, c in late_after.values) + "\n")


# ---------------------------------------------------------------- R4
def r4_cluster(S, A):
    md.append("## R4. Cox model with standard errors clustered on the attacker group of the first severe event\n")
    T = kemsig(sv.build_table(S, A))
    tech = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attack_techniques.csv"))
    tech["event_date"] = pd.to_datetime(tech["event_date"], errors="coerce")
    first = tech.sort_values("event_date", kind="stable").groupby("scheme_id").first()["attacker_group"]
    T["cluster"] = np.where(T["event"], T["scheme_id"].map(first).fillna(T["scheme_id"]), T["scheme_id"])
    X = T[["T_years", "event", "group", "type", "competition", "cluster"]].copy()
    X = pd.get_dummies(X, columns=["group", "type", "competition"], drop_first=False)
    drop = [c for c in X.columns if c in ("group_lattice-structured", "type_KEM", "competition_NIST-PQC")]
    X = X.drop(columns=drop)
    for c in X.columns:
        if c != "cluster":
            X[c] = X[c].astype(float)
    naive = CoxPHFitter(penalizer=0.05).fit(X.drop(columns="cluster"), "T_years", "event")
    robust = CoxPHFitter(penalizer=0.05).fit(X, "T_years", "event", cluster_col="cluster")
    s1 = naive.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]]
    s2 = robust.summary[["exp(coef) lower 95%", "exp(coef) upper 95%", "p"]]
    s2.columns = ["robust lower", "robust upper", "robust p"]
    tab = pd.concat([s1, s2], axis=1).round(3)
    n_cl = X.loc[X["event"] == 1, "cluster"].nunique()
    md.append(f"{int(X['event'].sum())} events in {n_cl} attacker clusters (schemes without an event are their own cluster).\n")
    md.append(tab.to_markdown())
    res["cluster_cox"] = tab.reset_index().to_dict(orient="records")
    km = KaplanMeierFitter().fit(T["T_years"], T["event"])
    # cluster bootstrap of KM P(1 y)
    rng = np.random.default_rng(7)
    cl = T["cluster"].unique()
    g = {c: T[T["cluster"] == c] for c in cl}
    bs = []
    for _ in range(1000):
        d = pd.concat([g[c] for c in rng.choice(cl, len(cl), replace=True)])
        bs.append(1 - KaplanMeierFitter().fit(d["T_years"], d["event"]).predict(1.0))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    ci = km.confidence_interval_cumulative_density_
    i = ci.index.searchsorted(1.0, side="right") - 1
    md.append(f"\nPooled P(first severe event within 1 y) = {1 - km.predict(1.0):.3f}; Greenwood 95% CI "
              f"[{ci.iloc[i, 0]:.3f}, {ci.iloc[i, 1]:.3f}]; attacker-cluster bootstrap 95% CI [{lo:.3f}, {hi:.3f}].\n")
    res["km1y_cluster_ci"] = [round(lo, 3), round(hi, 3)]


# ---------------------------------------------------------------- R5
def r5_origin(S, A):
    md.append("## R5. Time-origin sensitivity: 78-day first-severe rates with each cohort's origin moved -30 / 0 / +30 days\n")
    base = dict(sv.PUBLIC_DATE)
    rows = []
    for coh in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]:
        r = [coh]
        for shift in [-30, 0, 30]:
            sv.PUBLIC_DATE = dict(base)
            sv.PUBLIC_DATE[coh] = str((pd.Timestamp(base[coh]) + pd.Timedelta(days=shift)).date())
            T = kemsig(sv.build_table(S, A))
            T = T[T["competition"] == coh]
            T78 = np.minimum(T["T_days"], 78.0)
            ev = int((T["event"] & (T["T_days"] <= 78)).sum())
            r.append(f"{ev / (T78.sum() / 365.25):.2f} ({ev})")
        rows.append(r)
    sv.PUBLIC_DATE = base
    md.append("| cohort | -30 d | as published | +30 d |\n|---|---|---|---|")
    md.extend("| " + " | ".join(r) + " |" for r in rows)
    md.append("\nCells: events per scheme-year in the first 78 days (number of events). Moving the origin later "
              "drops events dated before the new origin to T = 0.5 d, so early events are kept, not lost.\n")
    res["origin_sensitivity"] = rows


# ---------------------------------------------------------------- R6
def r6_quantum():
    md.append("## R6. Quantum-timeline scenarios (GRI optimistic / mid / pessimistic), 10-year secrecy, rho = 0, Jeffreys posterior hazard\n")
    P0 = base_params()
    jl = json.load(open(os.path.join(OUT, "late_life_hazard.json")))["strong_jeffreys"]
    rows = []
    for qn, (p10, p20) in {"slow CRQC (GRI optimistic)": (0.15, 0.50), "GRI-mid": (0.35, 0.75), "fast CRQC (GRI pessimistic)": (0.50, 0.90)}.items():
        P = dict(P0); P["zq_p10"], P["zq_p20"] = p10, p20; P["zc_hazard_per_year"] = jl["mean"]
        for sector in ["cdn_fronted_web", "india_psu_bank", "india_gov_state"]:
            rows.append([qn, sector] + [round(run(P, sector, c, shared=SharedLambda(jl["shape"], jl["exposure"])), 3) for c in CONFIGS])
    R = pd.DataFrame(rows, columns=["quantum", "sector"] + CONFIGS)
    md.append(R.to_markdown(index=False))
    res["quantum_scenarios"] = R.to_dict(orient="records")
    md.append("")


# ---------------------------------------------------------------- R7
def r7_migration_uncertainty():
    """Average over the migration-rate uncertainty: web rate k in {0.6, 1.13, 1.9} (roughly its plausible range from the
    two short series) and slow-sector divisor in {2, 3, 5}, equally weighted, with the Jeffreys posterior hazard."""
    import migration_fit as mf
    md.append("## R7. Exposure averaged over migration-rate uncertainty (k in {0.6, 1.13, 1.9} x slow divisor in {2, 3, 5}), "
              "10-year secrecy, GRI-mid, posterior hazard\n")
    P0 = base_params()
    jl = json.load(open(os.path.join(OUT, "late_life_hazard.json")))["strong_jeffreys"]
    acc = {}
    for k in (0.6, 1.13, 1.9):
        for d in (2, 3, 5):
            P = dict(P0); P["Y_sector"] = mf.sector_Y(mf.sector_levels(k, div_slow=d)); P["zc_hazard_per_year"] = jl["mean"]
            for sector in ["cdn_fronted_web", "india_private_bank", "india_gov_central", "india_psu_bank", "india_self_hosted", "india_gov_state"]:
                for c in CONFIGS:
                    acc.setdefault((sector, c), []).append(run(P, sector, c, shared=SharedLambda(jl["shape"], jl["exposure"])))
    rows = []
    for sector in ["cdn_fronted_web", "india_private_bank", "india_gov_central", "india_psu_bank", "india_self_hosted", "india_gov_state"]:
        rows.append([sector] + [f"{np.mean(acc[(sector, c)]):.3f} ({min(acc[(sector, c)]):.2f}-{max(acc[(sector, c)]):.2f})" for c in CONFIGS])
    R = pd.DataFrame(rows, columns=["sector"] + CONFIGS)
    md.append("Cells: mean over the nine (k, divisor) combinations (min-max across them).\n")
    md.append(R.to_markdown(index=False))
    res["migration_uncertainty"] = R.to_dict(orient="records")
    md.append("")


def main():
    S, A = load()
    for f in (r1_bayes, r2_decrypt, r3_competing, r4_cluster, r5_origin):
        try:
            f(S, A)
        except Exception as e:  # keep going; report the failure
            md.append(f"**{f.__name__} failed:** {e!r}\n")
            import traceback; traceback.print_exc()
    for f in (r6_quantum, r7_migration_uncertainty):
        try:
            f()
        except Exception as e:
            md.append(f"**{f.__name__} failed:** {e!r}\n")
            import traceback; traceback.print_exc()
    try:
        pass
    except Exception as e:
        md.append(f"**r6 failed:** {e!r}\n")
        import traceback; traceback.print_exc()
    open(os.path.join(OUT, "robustness.md"), "w").write("# Robustness analyses\n\n" + "\n".join(md))
    json.dump(res, open(os.path.join(OUT, "robustness.json"), "w"), indent=1, default=str)
    print("\n".join(md))


if __name__ == "__main__":
    main()
