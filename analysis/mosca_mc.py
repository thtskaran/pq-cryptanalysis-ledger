#!/usr/bin/env python3
"""Hazard-aware Mosca model: Monte Carlo of harvest-now-decrypt-later (HNDL) exposure.

Classic Mosca: data is exposed if  x + y > z
  x = secrecy lifetime of the data, y = migration time, z = time to a CRQC.
It assumes the replacement algorithm is perfect and the quantum clock is the only clock.

This model adds a second clock. The deployed PQ scheme can itself be broken (classically, or by
AI-assisted cryptanalysis) at a random time Z_c with a CONSTANT late-life hazard estimated from the PQ
Cryptanalysis Ledger (candidates older than two years; main scenario = strong-break definition for
structured lattices, with upper-95% and pooled-family scenarios; analysis/late_life.py), and the sector
only deploys at a random time Y drawn from MEASURED adoption curves. Replacement schemes deployed after a
break are FRESH and draw their break time from the pooled early-life cumulative-hazard curve. A common-mode
parameter rho makes the second PQ family fall together with the first with probability rho.

Data is recorded continuously over a horizon [0, H] years from t=0 (2027-01-01). For each recording
time t the configuration in force is:
   t <  Y : classical only
   t >= Y : the chosen PQ configuration
       classical            exposed iff Z_q < t + x
       pq_only              exposed iff PQ scheme in use at t is broken before t + x
       hybrid_classical_pq  exposed iff Z_q < t + x  AND  PQ broken before t + x
       hybrid_pq_pq         exposed iff both PQ families broken before t + x (no classical leg)
       hybrid_classical_pq_pq  exposed iff Z_q < t + x AND both PQ families broken before t + x
Replacement after a break: when the PQ scheme in use is broken at time b, the sector swaps it out
after R years (R = Y_agile if agile, else Y_not_agile). Data recorded after b + R uses a fresh scheme
with its own independent break time. (One replacement is modelled; chains beyond that are negligible
at the hazards involved.)

Outputs: analysis/out/mosca_mc.csv (long format) and mosca_mc.md (tables for the paper).
Parameters: PARAMS below, overridden by analysis/out/{quantum_fit,survival_fit,migration_fit}.json.
"""
import json, os
import numpy as np
import pandas as pd
from scipy.stats import norm
from scipy.optimize import fsolve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
os.makedirs(OUT, exist_ok=True)
N = 100_000
H = 10.0            # recording horizon (years): data recorded 2027–2037
T_GRID = np.arange(0, H + 1e-9, 0.5)

PARAMS = {
    # Z_q: CRQC arrival, lognormal with P(Z_q<10y)=zq_p10, P(Z_q<20y)=zq_p20.
    # Defaults: Global Risk Institute 2025 expert survey, mid estimate (~1/3 within 10y, ~3/4 within 20y).
    "zq_p10": 0.35, "zq_p20": 0.75,
    # Z_c: break clock of the deployed PQ scheme. Either a constant annual hazard, or a cumulative-hazard
    # table {"ages":[...], "cumhaz":[...]} from survival.py, conditioned on current age `zc_age0`.
    "zc_hazard_per_year": 0.032,   # late-life (age>2y) hazard of structured-lattice candidates, ledger point estimate
    # Late-life (age > 2 y) hazard of a deployed structured-lattice scheme, per year. Set from the ledger by main():
    # 'strong_point'/'strong_upper95' use the strong-break definition (practical or < 2^128), 'all_*' any severe event.
    "zc_scenarios": {"strong_point": None, "strong_upper95": None, "all_point": None, "all_upper95": None, "pooled_all_families": None},
    "zc_cumhaz": None,             # set to a cumulative-hazard table to use the empirical (age-dependent) curve instead
    "zc_age0": 9.0,   # ML-KEM/Kyber has been public since 2017-11
    # AI multipliers (stress tests, not measurements): 1 = no acceleration; 6 = roughly the early-life rate ratio of the 2026
    # cohort to the 2017/2022 cohorts under the broad event definition; 2 = intermediate
    "ai_multiplier": {"none": 1.0, "moderate": 2.0, "measured_early_life": 6.0},
    # Y: years until the sector deploys the PQ config: lognormal(median, sigma). Overridden by migration_fit.json.
    "Y_sector": {"cdn_fronted_web": (0.6, 1.3), "india_private_bank": (1.4, 1.2), "global_bank": (1.7, 1.1),
                 "india_gov_central": (3.0, 1.0), "india_psu_bank": (4.5, 0.8), "india_self_hosted": (6.6, 0.6)},  # overridden by migration_fit.json
    "rho_common_mode": 0.0,   # P(second PQ family falls together with the first); scenarios 0, 0.3, 0.6
    "Y_agile": (1.0, 0.5),
    "Y_not_agile": (4.0, 0.5),
    "x_lifetimes": [2, 5, 10, 25],
}


def lognormal_from_quantiles(p10, p20):
    def f(v):
        mu, sg = v
        return [norm.cdf((np.log(10) - mu) / sg) - p10, norm.cdf((np.log(20) - mu) / sg) - p20]
    mu, sg = fsolve(f, [np.log(13), 0.8])
    return mu, abs(sg)


def load_overrides(P):
    for name in ["quantum_fit", "survival_fit", "migration_fit"]:
        p = os.path.join(OUT, name + ".json")
        if os.path.exists(p):
            P.update(json.load(open(p)))
    return P


def draw_fresh(rng, n, P, mult):
    """Break time (years after deployment) of a FRESH replacement scheme: inverse-CDF on the pooled early-life
    cumulative hazard of a new candidate (fresh_scheme_cumhaz.json, 'strong' or 'all' to match the scenario),
    scaled by the AI multiplier; beyond the table, the late-life constant hazard applies."""
    tab = P.get("fresh_cumhaz")
    if not tab:
        return draw_zc(rng, n, P, mult)
    ages = np.asarray(tab["ages"], float)
    ch = np.asarray(tab["cumhaz"], float) * mult
    E = rng.exponential(1.0, n)
    a = np.interp(E, ch, ages)
    beyond = E > ch[-1]
    a[beyond] = ages[-1] + (E[beyond] - ch[-1]) / max(P["zc_hazard_per_year"] * mult, 1e-4)
    return a


def draw_zc(rng, n, P, mult):
    """Years from t=0 until the scheme in use suffers a severe event, given it has survived to age zc_age0."""
    if P.get("zc_cumhaz") and P.get("use_cumhaz"):
        ages = np.asarray(P["zc_cumhaz"]["ages"], float)
        ch = np.asarray(P["zc_cumhaz"]["cumhaz"], float) * mult
        a0 = P["zc_age0"]
        H0 = np.interp(a0, ages, ch)
        # extrapolate beyond the table with the hazard of its last window
        tail_rate = (ch[-1] - ch[-2]) / (ages[-1] - ages[-2]) if len(ages) > 1 else P["zc_hazard_per_year"] * mult
        tail_rate = max(tail_rate, 1e-4)
        E = rng.exponential(1.0, n)              # need H(a) - H0 = E
        target = H0 + E
        a = np.interp(target, ch, ages)          # inside the table
        beyond = target > ch[-1]
        a[beyond] = ages[-1] + (target[beyond] - ch[-1]) / tail_rate
        return np.maximum(a - a0, 0.0)
    return rng.exponential(1.0 / (P["zc_hazard_per_year"] * mult), n)


def simulate(P, sector, x, config, ai="none", agile=False, seed=1):
    rng = np.random.default_rng(seed)
    mult = P["ai_multiplier"][ai]
    mu, sg = lognormal_from_quantiles(P["zq_p10"], P["zq_p20"])
    Zq = rng.lognormal(mu, sg, N)
    Zc1, Zc1b = draw_zc(rng, N, P, mult), draw_fresh(rng, N, P, mult)   # family 1 and its (fresh) replacement
    Zc2, Zc2b = draw_zc(rng, N, P, mult), draw_fresh(rng, N, P, mult)   # family 2 and its (fresh) replacement
    rho = float(os.environ.get("RHO_COMMON_MODE", P.get("rho_common_mode", 0.0)))
    if rho > 0:  # common-mode: a shared mathematical/technique failure takes both PQ legs at once
        shared = rng.random(N) < rho
        Zc2 = np.where(shared, Zc1, Zc2)
    ym, ys = P["Y_sector"][sector]
    Y = rng.lognormal(np.log(ym), ys, N) if ym > 0 else np.zeros(N)
    rm, rs = P["Y_agile"] if agile else P["Y_not_agile"]
    R = rng.lognormal(np.log(rm), rs, N)

    def pq_broken_by(t, Z, Zb):
        """Is the PQ scheme in use at recording time t broken before t + x?  Z = first scheme's break
        time, Zb = replacement's. The replacement is in use at t if Z + R < t."""
        replaced = Z + R < t
        return np.where(replaced, (Z + R) + Zb < t + x, Z < t + x)

    curve = []
    for t in T_GRID:
        classical_exposed = Zq < t + x
        if config == "classical":
            e = classical_exposed
        else:
            if config == "pq_only":
                e_pq = pq_broken_by(t, Zc1, Zc1b)
            elif config == "hybrid_classical_pq":
                e_pq = classical_exposed & pq_broken_by(t, Zc1, Zc1b)
            elif config == "hybrid_pq_pq":          # two PQ families, no classical leg
                e_pq = pq_broken_by(t, Zc1, Zc1b) & pq_broken_by(t, Zc2, Zc2b)
            elif config == "hybrid_classical_pq_pq":   # classical + two PQ families
                e_pq = classical_exposed & pq_broken_by(t, Zc1, Zc1b) & pq_broken_by(t, Zc2, Zc2b)
            else:
                raise ValueError(config)
            e = np.where(t < Y, classical_exposed, e_pq)
        curve.append(e.mean())
    curve = np.array(curve)
    return curve.mean(), curve


def main():
    P = load_overrides(dict(PARAMS))
    rows, curves = [], {}
    configs = ["classical", "pq_only", "hybrid_classical_pq", "hybrid_pq_pq", "hybrid_classical_pq_pq"]
    zc_name = os.environ.get("ZC_SCENARIO", "strong_point")
    lp = os.path.join(OUT, "late_life_hazard.json")
    if os.path.exists(lp):
        P["zc_scenarios"].update(json.load(open(lp)))
    fp = os.path.join(OUT, "fresh_scheme_cumhaz.json")
    if os.path.exists(fp):
        P["fresh_cumhaz"] = json.load(open(fp))["strong" if zc_name.startswith("strong") else "all"]
    P["zc_hazard_per_year"] = P["zc_scenarios"][zc_name]
    if P["zc_hazard_per_year"] is None:
        raise SystemExit(f"scenario {zc_name} not set; run analysis/late_life.py first")
    P["zc_scenario_name"] = zc_name
    rho_env = float(os.environ.get("RHO_COMMON_MODE", P.get("rho_common_mode", 0.0)))
    for sector in P["Y_sector"]:
        for x in P["x_lifetimes"]:
            for ai in P["ai_multiplier"]:
                for config in configs:
                    for agile in ([False, True] if config != "classical" else [False]):
                        m, c = simulate(P, sector, x, config, ai, agile)
                        rows.append([sector, x, ai, config, agile, m])
                        curves[(sector, x, ai, config, agile)] = c
    df = pd.DataFrame(rows, columns=["sector", "x_years", "ai", "config", "agile", "P_exposed"])
    df["zc_scenario"] = zc_name
    df["rho"] = rho_env
    suffix = f"{zc_name}" + (f"_rho{rho_env}" if rho_env > 0 else "")
    df.to_csv(os.path.join(OUT, f"mosca_mc_{suffix}.csv"), index=False)
    if zc_name == "strong_point" and rho_env == 0:
        df.to_csv(os.path.join(OUT, "mosca_mc.csv"), index=False)
    zc_name = suffix
    pd.DataFrame({"t": T_GRID, **{"|".join(map(str, k)): v for k, v in curves.items()}}).to_csv(
        os.path.join(OUT, "mosca_mc_curves.csv"), index=False)

    def piv(sub):
        return sub.pivot_table(index=["sector", "x_years"], columns="config", values="P_exposed")[configs].round(3)

    with open(os.path.join(OUT, f"mosca_mc_{zc_name}.md"), "w") as f:
        f.write(f"# Hazard-aware Mosca: expected P(exposure) of data recorded 2027–2037 (Z_c scenario: {zc_name} = {P['zc_hazard_per_year']}/yr)\n\n")
        f.write(f"Params: {json.dumps({k: v for k, v in P.items() if k not in ('Y_sector', 'zc_cumhaz')}, default=str)}\n")
        f.write(f"Y_sector (median years, sigma): {P['Y_sector']}\n")
        f.write(f"Z_c: constant late-life hazard {P['zc_hazard_per_year']}/yr for the deployed scheme; fresh replacements use the "
                f"pooled early-life cumulative hazard table ({'yes' if P.get('fresh_cumhaz') else 'no'}); common-mode rho={rho_env}\n\n")
        for ai in P["ai_multiplier"]:
            f.write(f"## AI multiplier = {ai} ({P['ai_multiplier'][ai]}x), not agile\n")
            f.write(piv(df[(df.ai == ai) & (~df.agile)]).to_markdown() + "\n\n")
        f.write("## Value of agility: pq_only, P_exposed not-agile -> agile\n")
        ag = df[df.config == "pq_only"].pivot_table(index=["sector", "x_years", "ai"], columns="agile", values="P_exposed").round(3)
        f.write(ag.to_markdown() + "\n\n")
        f.write("## Value of hybrids relative to pq_only (ratio of P_exposed), ai=none, not agile\n")
        b = df[(df.ai == "none") & (~df.agile)].pivot_table(index=["sector", "x_years"], columns="config", values="P_exposed")
        f.write((b[["hybrid_classical_pq", "hybrid_pq_pq"]].div(b["pq_only"], axis=0)).round(3).to_markdown() + "\n")
    print(open(os.path.join(OUT, f"mosca_mc_{zc_name}.md")).read())


if __name__ == "__main__":
    main()
